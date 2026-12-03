#!/usr/bin/env python3
"""Generate images with Codex's built-in image_gen (ChatGPT plan, no browser, no API key).

Runs exactly as many Codex calls as there are jobs, at most --max-parallel at once
(default 6: 12 at once used 3.9 GB RAM and left the 16 GB Mac at the edge).
Jobs that continue the same Codex chat (same "resume" id) run one after another.

One job, straight from the command line:
  python3 scripts/codex_image.py --prompt "Mummy pours tea" --ref brand/characters/mummy-saree-sheet.png \
      --aspect 9:16 --out projects/x/art/s1-01.png

Many jobs from a JSON file:
  python3 scripts/codex_image.py --jobs projects/x/art/jobs-s1.json [--max-parallel 6] [--dry-run]

  {"defaults": {"aspect": "9:16", "refs": ["brand/characters/mummy-saree-sheet.png"]},
   "jobs": [
     {"id": "s1-01", "prompt": "...", "out": "projects/x/art/s1-01.png"},
     {"id": "s1-02", "prompt": "...", "refs": ["projects/x/art/s1-01.png"], "out": "projects/x/art/s1-02.png"},
     {"id": "s1-01b", "resume": "<session id from the log>", "edit_last": 1,
      "prompt": "Keep everything identical, only ...", "out": "projects/x/art/s1-01b.png"}
   ]}

Job fields: id, prompt, out (required); refs (list, absolute or repo-relative), aspect (9:16, 16:9, 1:1, 2:3, 3:2,
or "none" to leave it to the prompt), resume (Codex session id to continue that chat), edit_last (how many earlier
images of that chat the model sees, for edits), transparent (bool).

What the built-in tool can and cannot do (tested 2026-11-08):
  - output is about 1.6 MP whatever the prompt asks: 9:16 = 941x1672, 16:9 = 1672x941, 1:1 = 1254x1254; no 4K
  - no size, quality, seed, mask or model controls; one model; edits are no faster than new images (~50 s each)
  - every call uses the weekly Codex limit of the ChatGPT plan; each log line records used_percent after the call

Every finished job is appended to codex-images.jsonl next to its output (prompt, refs, session id, seconds, quota).
An existing output is never overwritten unless --force. Every output is written atomically (.<name>.tmp.png in the
same folder, then renamed), so a watcher never reads half a picture.

Studio boards (studio/CONTRACT.md): --board BOARD (or "board" in the job file, top level or in defaults)
  - before starting EACH job, reads BOARD/studio/hold.json; while held, no new job starts (running ones finish),
    the log says "held: N jobs not started" with their ids, and the exit code is 3
  - a job whose out is BOARD/frames/<id>.png also gets the note BOARD/frames/<id>.json (written before the png:
    {"by": "codex_image", "note": <job "note">, "source": "Codex image_gen"}), and BOARD/studio/agents/codex_image.json
    says what is being drawn
  - a frame listed in BOARD/studio/rejects.json may be overwritten without --force (that is the redraw)
  - the gate (characters and places first): a job whose slot belongs to a scene whose refs are not all approved
    (BOARD/studio/status.json "gates") does not start; the log says "gated: N jobs not started (S1 waits for: ...)"
    and the exit code is 4. Ref slots are never gated. A reject redraw in a closed scene is gated too. If konte.json
    has refs but status.json has no gates, every scene job is refused (start Studio once). --force ignores the gate.
  python3 scripts/codex_image.py --board projects/x/board --jobs projects/x/board/jobs-fix.json

Exit codes: 0 all done; 3 held (checked first); 1 a job failed or was refused (exists without --force); 4 jobs were
refused by the gate and nothing failed.

--fake (tests only): no Codex call, no quota; each job writes a generated placeholder picture with its id on it
(after CODEX_IMAGE_FAKE_SECS seconds, default 0.5).
"""
import argparse
import concurrent.futures as cf
import glob
import json
import os
import re
import shutil
import subprocess
import sys
import threading
import time
from pathlib import Path

REPO = Path("/Users/sourabh/Desktop/sourabh-anime-reel13")
CODEX_HOME = Path(os.environ.get("CODEX_HOME", Path.home() / ".codex"))
WORK_DIR = Path.home() / ".cache" / "codex-image" / "cwd"  # empty folder: Codex loads no repo instructions
ASPECTS = {
    "9:16": "Portrait 9:16 vertical frame.",
    "16:9": "Landscape 16:9 widescreen frame.",
    "1:1": "Square 1:1 frame.",
    "2:3": "Portrait 2:3 frame.",
    "3:2": "Landscape 3:2 frame.",
    "none": "",
}
TIMEOUT_S = 1500
EXIT_HELD = 3
EXIT_GATED = 4
FAKE_SIZES = {"9:16": (360, 640), "16:9": (640, 360), "1:1": (480, 480), "2:3": (400, 600), "3:2": (600, 400),
              "none": (360, 640)}
print_lock = threading.Lock()


def log(msg):
    with print_lock:
        print(msg, flush=True)


def resolve(p):
    p = Path(os.path.expanduser(p))
    return p if p.is_absolute() else (REPO / p)


def now_local():
    return time.strftime("%Y-%m-%dT%H:%M:%S") + time.strftime("%z")[:3] + ":" + time.strftime("%z")[3:]


def write_atomic(path, data):
    """Write to .<name>.tmp<ext> in the same folder, then rename: a reader never sees half a file."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.parent / f".{path.stem}.tmp{path.suffix}"
    if isinstance(data, Path):
        shutil.copy2(data, tmp)
    else:
        tmp.write_bytes(data if isinstance(data, bytes) else data.encode("utf-8"))
    os.replace(tmp, path)


class Board:
    """A Studio board (studio/CONTRACT.md): hold.json, rejects.json, frames/ notes, our agents/ status file."""

    def __init__(self, path):
        self.dir = resolve(path).resolve()
        if not (self.dir / "konte.json").is_file():
            sys.exit(f"--board: no konte.json in {path}")
        self.sdir = self.dir / "studio"
        self.frames = self.dir / "frames"
        self.lock = threading.Lock()
        self.konte = json.loads((self.dir / "konte.json").read_text(encoding="utf-8"))
        # frame id -> the cut it is first named in (refs cuts first: a picture shared by a ref and a scene is the ref)
        cuts = sorted(self.konte.get("cuts", []), key=lambda c: 0 if c.get("refs") is True else 1)
        self.slots, self.refs = {}, set()
        for c in cuts:
            for p in c.get("panels", []):
                img = p.get("img")
                if isinstance(img, str) and img.endswith(".png"):
                    fid = Path(img).stem
                    self.slots.setdefault(fid, (c, (self.dir / img).resolve()))
                    if c.get("refs") is True:
                        self.refs.add(fid)

    def gate(self, out):
        """None when the job may start; else (scene, why) for a slot in a scene whose refs are not all approved.
        Fails closed: konte.json has refs but status.json has no gates -> ('?', 'start Studio once ...')."""
        fid = Path(out).stem
        slot = self.slots.get(fid)
        if not self.refs or not slot or slot[1] != Path(out).resolve() or fid in self.refs:
            return None
        try:
            st = json.loads((self.sdir / "status.json").read_text(encoding="utf-8"))
        except (OSError, ValueError):
            st = {}
        gates = st.get("gates")
        scene = (st.get("frames") or {}).get(fid, {}).get("scene")
        if not scene:  # a cut Studio has not read yet: the scene key from the cut id (S1-03 -> S1), else its name
            cut = slot[0]
            m = re.match(r"^(S\d+)", str(cut.get("id", "")), re.I)
            scene = m.group(1).upper() if m else cut.get("scene")
        if not isinstance(gates, dict) or scene not in gates:
            return ("?", "start Studio once: konte.json has refs but studio/status.json has no gates for it")
        g = gates[scene]
        if g.get("open"):
            return None
        names = [((st.get("refs") or {}).get(r) or {}).get("name") or r for r in g.get("waits", [])]
        return (scene, f"{scene} waits for: {', '.join(names)}")

    def hold(self):
        """(held, note). No file or an unreadable one = not held."""
        try:
            h = json.loads((self.sdir / "hold.json").read_text(encoding="utf-8"))
            return h.get("hold") is True, str(h.get("note") or "")
        except (OSError, ValueError):
            return False, ""

    def rejects(self):
        """frame id -> reject entry (only rejects that were sent)."""
        try:
            data = json.loads((self.sdir / "rejects.json").read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return {}
        return {r["frame"]: r for r in data.get("rejects", []) if r.get("frame")}

    def slot(self, out):
        """The frame id when out is BOARD/frames/<id>.png, else None."""
        out = Path(out).resolve()
        return out.stem if out.parent == self.frames and out.suffix == ".png" else None

    def is_reject(self, out, rejects=None):
        fid = self.slot(out)
        if not fid:
            return None
        r = (self.rejects() if rejects is None else rejects).get(fid)
        return r if r and (self.dir / r.get("file", f"frames/{fid}.png")).resolve() == Path(out).resolve() else None

    def note(self, out, job):
        fid = self.slot(out)
        if fid:
            note = {"by": "codex_image", "note": job.get("note", ""), "source": "Codex image_gen"}
            write_atomic(self.frames / f"{fid}.json", json.dumps(note, ensure_ascii=False) + "\n")

    def status(self, doing):
        with self.lock:
            write_atomic(self.sdir / "agents" / "codex_image.json",
                         json.dumps({"agent": "codex_image", "doing": doing, "at": now_local()}) + "\n")


def build_args(job):
    aspect = job.get("aspect", "9:16")
    if aspect not in ASPECTS:
        raise ValueError(f"{job['id']}: aspect must be one of {', '.join(ASPECTS)}")
    prompt = (ASPECTS[aspect] + " " + job["prompt"].strip()).strip()
    args = {"prompt": prompt}
    refs = [str(resolve(r)) for r in job.get("refs", [])]
    if refs:
        args["referenced_image_paths"] = refs
    if job.get("edit_last"):
        args["num_last_images_to_include"] = int(job["edit_last"])
    if job.get("transparent"):
        args["transparent_background"] = True
    return args


def instruction(args):
    return (
        "Call your built-in image_gen tool exactly once with exactly these arguments (JSON):\n"
        + json.dumps(args, ensure_ascii=False)
        + "\nUse the prompt word for word: do not rewrite, shorten or add to it. Run no shell commands and read no "
        "files. When the image is saved, reply with only its full file path."
    )


def rate_limit(session_id):
    files = glob.glob(str(CODEX_HOME / "sessions" / "*" / "*" / "*" / f"rollout-*{session_id}.jsonl"))
    last = None
    for f in files:
        for line in open(f, encoding="utf-8"):
            if '"rate_limits"' in line:
                try:
                    d = json.loads(line)
                except json.JSONDecodeError:
                    continue
                rl = find_key(d, "rate_limits")
                if rl:
                    last = rl
    if not last:
        return None
    prim = last.get("primary") or {}
    return {"used_percent": prim.get("used_percent"), "resets_at": prim.get("resets_at"),
            "plan": last.get("plan_type")}


def find_key(obj, key):
    if isinstance(obj, dict):
        if key in obj and isinstance(obj[key], dict):
            return obj[key]
        for v in obj.values():
            r = find_key(v, key)
            if r:
                return r
    elif isinstance(obj, list):
        for v in obj:
            r = find_key(v, key)
            if r:
                return r
    return None


def fake_png(job):
    """A placeholder picture with the job id on it (tests: no Codex call). Each one differs (time in the pixels)."""
    import random
    import zlib
    w, h = FAKE_SIZES.get(job.get("aspect", "9:16"), (360, 640))
    seed = sum(ord(c) * 31 ** i for i, c in enumerate(job["id"])) + int(time.time() * 1000)
    rnd = random.Random(seed)
    base = (rnd.randrange(40, 160), rnd.randrange(40, 160), rnd.randrange(40, 160))
    try:
        from PIL import Image, ImageDraw, ImageFont
        img = Image.new("RGB", (w, h), base)
        d = ImageDraw.Draw(img)
        d.ellipse([w * 0.45, h * 0.15, w * 0.95, h * 0.15 + w * 0.5], fill=tuple(min(255, c + 70) for c in base))
        try:
            font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", max(18, w // 7))
            small = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", max(12, w // 16))
        except OSError:
            font = small = ImageFont.load_default()
        d.text((w / 2, h / 2), job["id"], fill="white", anchor="mm", font=font)
        d.text((w / 2, h / 2 + w // 6), "fake " + time.strftime("%H:%M:%S"), fill="white", anchor="mm", font=small)
        for _ in range(400):  # a little noise, so two fakes of one id are never the same file
            x, y = rnd.randrange(w), rnd.randrange(h)
            d.point((x, y), fill=(rnd.randrange(256), rnd.randrange(256), rnd.randrange(256)))
        import io
        buf = io.BytesIO()
        img.save(buf, "PNG")
        return buf.getvalue()
    except ImportError:  # plain PNG by hand: a flat colour with noise rows
        raw = b"".join(b"\x00" + bytes(min(255, c + rnd.randrange(12)) for _ in range(w) for c in base) for _ in range(h))
        chunk = lambda t, d: (len(d).to_bytes(4, "big") + t + d + zlib.crc32(t + d).to_bytes(4, "big"))
        ihdr = w.to_bytes(4, "big") + h.to_bytes(4, "big") + bytes([8, 2, 0, 0, 0])
        return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IDAT", zlib.compress(raw, 6)) + chunk(b"IEND", b"")


def run_fake(job):
    t0 = time.time()
    time.sleep(float(os.environ.get("CODEX_IMAGE_FAKE_SECS", "0.5")))
    src = WORK_DIR.parent / "fake" / f"{job['id']}-{int(time.time() * 1000)}.png"
    src.parent.mkdir(parents=True, exist_ok=True)
    src.write_bytes(fake_png(job))
    return src, "fake", round(time.time() - t0, 1), ""


def run_codex(job, args, effort):
    cmd = ["codex", "exec"]
    if job.get("resume"):
        cmd += ["resume", job["resume"]]
    cmd += ["--skip-git-repo-check", "-c", f'model_reasoning_effort="{effort}"', "--json"]
    if not job.get("resume"):
        cmd += ["-s", "read-only"]
    cmd.append(instruction(args))
    t0 = time.time()
    proc = subprocess.run(cmd, cwd=WORK_DIR, stdin=subprocess.DEVNULL, capture_output=True, text=True,
                          timeout=TIMEOUT_S)
    session, reply, error = job.get("resume"), "", ""
    for line in proc.stdout.splitlines():
        try:
            ev = json.loads(line)
        except json.JSONDecodeError:
            continue
        if ev.get("type") == "thread.started":
            session = ev.get("thread_id", session)
        item = ev.get("item") or {}
        if item.get("type") == "agent_message":
            reply = item.get("text", "")
        if ev.get("type") in ("error", "turn.failed"):
            error = json.dumps(ev)[:400]
    src = None
    cand = reply.strip().strip("`").strip()
    if cand.endswith(".png") and Path(cand).is_file() and Path(cand).stat().st_mtime >= t0 - 5:
        src = Path(cand)
    elif session:  # fall back to the newest image of this session made after the call started
        pngs = [p for p in (CODEX_HOME / "generated_images" / session).glob("*.png") if p.stat().st_mtime >= t0 - 5]
        if pngs:
            src = max(pngs, key=lambda p: p.stat().st_mtime)
    if not src and not error:
        error = (proc.stderr.strip().splitlines() or ["no image returned"])[-1][:400]
    return src, session, round(time.time() - t0), error


def do_job(job, effort, force, retries, board=None, fake=False, progress=None):
    out = resolve(job["out"])
    args = build_args(job)
    redraw = None
    if board:
        held, note = board.hold()
        if held:  # Hold: no new job starts; the caller lists the jobs not started
            return {"id": job["id"], "ok": False, "held": True, "error": f"held: {note}" if note else "held"}
        gated = board.gate(out)  # after Hold: the gate (characters and places approved first)
        if gated and not force:
            return {"id": job["id"], "ok": False, "gated": True, "why": gated[1], "error": f"gated: {gated[1]}"}
        if gated:
            log(f"[{job['id']}] gate ignored (--force): {gated[1]}")
        redraw = board.is_reject(out)
        if progress:
            board.status(f"drawing {board.slot(out) or job['id']} ({progress()})")
    if out.exists() and not force and not redraw:  # check before the call: a filled slot costs no quota
        return {"id": job["id"], "ok": False, "error": f"{out} exists (use --force)"}
    for attempt in range(retries + 1):
        log(f"[{job['id']}] start{' (retry)' if attempt else ''}")
        try:
            src, session, secs, err = run_fake(job) if fake else run_codex(job, args, effort)
        except subprocess.TimeoutExpired:
            src, session, secs, err = None, job.get("resume"), TIMEOUT_S, "timeout"
        if src:
            break
        log(f"[{job['id']}] failed after {secs}s: {err}")
    if not src:
        return {"id": job["id"], "ok": False, "error": err, "session": session}
    out.parent.mkdir(parents=True, exist_ok=True)
    if out.exists() and not force and not redraw:
        return {"id": job["id"], "ok": False, "error": f"{out} exists (use --force)", "session": session,
                "source": str(src)}
    if board:
        board.note(out, job)  # the note goes BEFORE the picture: Studio reads it with the png
    write_atomic(out, Path(src))
    w, h = image_size(out)
    rl = {} if fake else (rate_limit(session) or {})
    rec = {"time": time.strftime("%Y-%m-%dT%H:%M:%S"), "id": job["id"], "ok": True,
           "out": str(out.relative_to(REPO)) if out.is_relative_to(REPO) else str(out),
           "size": f"{w}x{h}", "seconds": secs, "session": session, "source": str(src),
           "prompt": args["prompt"], "refs": args.get("referenced_image_paths", []),
           "resume": job.get("resume"), "edit_last": job.get("edit_last"), **rl}
    if fake:
        rec["fake"] = True
    if redraw:
        rec["redraw_of"] = {"version": redraw.get("version"), "round": redraw.get("round"), "reason": redraw.get("reason")}
    with print_lock, open(out.parent / "codex-images.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    log(f"[{job['id']}] done {secs}s {w}x{h} -> {rec['out']}{' (redraw of a reject)' if redraw else ''} "
        f"(session {session}, quota {rl.get('used_percent')}%)")
    return rec


def image_size(p):
    try:
        r = subprocess.run(["sips", "-g", "pixelWidth", "-g", "pixelHeight", str(p)], capture_output=True, text=True)
        vals = [l.split(":")[1].strip() for l in r.stdout.splitlines() if "pixel" in l]
        return int(vals[0]), int(vals[1])
    except Exception:
        return 0, 0


def load_jobs(a):
    if a.jobs:
        spec = json.load(open(resolve(a.jobs), encoding="utf-8"))
        defaults = spec.get("defaults", {})
        jobs = [{**defaults, **j} for j in spec["jobs"]]
        a.board = a.board or spec.get("board") or defaults.get("board")
    else:
        if not (a.prompt and a.out):
            sys.exit("give --jobs FILE, or --prompt and --out")
        jobs = [{"id": a.id or Path(a.out).stem, "prompt": a.prompt, "out": a.out, "refs": a.ref or [],
                 "aspect": a.aspect, "resume": a.resume, "edit_last": a.edit_last,
                 "transparent": a.transparent}]
    seen = set()
    for j in jobs:
        for k in ("id", "prompt", "out"):
            if not j.get(k):
                sys.exit(f"job {j} is missing '{k}'")
        if j["id"] in seen:
            sys.exit(f"duplicate job id {j['id']}")
        seen.add(j["id"])
        for r in j.get("refs", []):
            if not resolve(r).is_file():
                sys.exit(f"[{j['id']}] reference not found: {r}")
        build_args(j)  # validates aspect
    return jobs


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--jobs", help="JSON job file")
    ap.add_argument("--prompt")
    ap.add_argument("--out")
    ap.add_argument("--id")
    ap.add_argument("--ref", action="append", help="reference image (repeatable)")
    ap.add_argument("--aspect", default="9:16", choices=list(ASPECTS))
    ap.add_argument("--resume", help="Codex session id to continue (same chat)")
    ap.add_argument("--edit-last", type=int, help="earlier images of the chat the model sees (edits)")
    ap.add_argument("--transparent", action="store_true")
    ap.add_argument("--max-parallel", type=int, default=6, help="ceiling on calls at once (default 6)")
    ap.add_argument("--effort", default="low", help="Codex reasoning effort for the wrapper (default low)")
    ap.add_argument("--retries", type=int, default=1)
    ap.add_argument("--force", action="store_true", help="overwrite existing outputs")
    ap.add_argument("--dry-run", action="store_true", help="show what would run, call nothing")
    ap.add_argument("--board", help="Studio board folder: read Hold before each job, notes, redraws (studio/CONTRACT.md)")
    ap.add_argument("--fake", action="store_true", help="tests only: write a placeholder picture, never call Codex")
    a = ap.parse_args()

    jobs = load_jobs(a)
    board = Board(a.board) if a.board else None
    # jobs continuing the same chat run in order in one lane; every other job is its own lane
    lanes = {}
    for j in jobs:
        lanes.setdefault(j.get("resume") or f"new:{j['id']}", []).append(j)
    workers = max(1, min(a.max_parallel, len(lanes)))

    if a.dry_run:
        print(f"{len(jobs)} job(s), {len(lanes)} lane(s), {workers} at once{' (fake: no Codex call)' if a.fake else ''}")
        if board:
            held, note = board.hold()
            print(f"board {board.dir}")
            print(f"hold check before each job: {board.sdir / 'hold.json'} -> "
                  f"{'HELD (' + note + '): no job would start, exit 3' if held else 'not held'}")
            rejects = board.rejects()
        for j in jobs:
            out = resolve(j["out"])
            print(f"\n[{j['id']}] -> {out}{'  (resume ' + j['resume'] + ')' if j.get('resume') else ''}")
            if board:
                fid = board.slot(out)
                r = board.is_reject(out, rejects)
                if not fid:
                    print("  slot: none (out is not in BOARD/frames/): no note, no agent status")
                else:
                    state = ("in rejects.json (round %s, v%s): redraw allowed without --force" % (r.get("round"), r.get("version"))
                             if r else "exists: needs --force" if out.exists() and not a.force else
                             "exists: --force overwrites" if out.exists() else "empty slot")
                    print(f"  slot: {fid} (frames/{fid}.png + note frames/{fid}.json), {state}")
                g = board.gate(out)
                print("  gate: " + ("open" if not g else f"CLOSED ({g[1]})" + (": --force ignores it" if a.force else ": would not start, exit 4")))
            print(instruction(build_args(j)))
        return

    if not a.fake and not shutil.which("codex"):
        sys.exit("codex CLI not found on PATH")
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    log(f"{len(jobs)} job(s), {workers} at once")
    t0 = time.time()

    started = [0]
    count_lock = threading.Lock()

    def progress():
        with count_lock:
            started[0] += 1
            return f"{started[0]} of {len(jobs)}"

    def run_lane(lane):
        return [do_job(j, a.effort, a.force, a.retries, board, a.fake, progress) for j in lane]

    results = []
    with cf.ThreadPoolExecutor(max_workers=workers) as ex:
        for res in ex.map(run_lane, lanes.values()):
            results += res
    ok = [r for r in results if r.get("ok")]
    held = [r for r in results if r.get("held")]
    gated = [r for r in results if r.get("gated")]
    bad = [r for r in results if not r.get("ok") and not r.get("held") and not r.get("gated")]
    quota = next((r.get("used_percent") for r in reversed(ok) if r.get("used_percent") is not None), None)
    log(f"\n{len(ok)}/{len(results)} done in {round(time.time() - t0)}s; weekly Codex limit used: {quota}%")
    for r in bad:
        log(f"FAILED [{r['id']}]: {r.get('error')}")
    if board:
        board.status(f"held: {len(held)} {'job' if len(held) == 1 else 'jobs'} not started" if held else f"finished {len(ok)} of {len(jobs)}"
                     + (f", {len(bad)} failed" if bad else "") + (f", gated: {len(gated)} not started" if gated else ""))
    by_why = {}
    for r in gated:
        by_why.setdefault(r["why"], []).append(r["id"])
    for why, ids in by_why.items():
        log(f"gated: {len(ids)} {'job' if len(ids) == 1 else 'jobs'} not started ({why}): {' '.join(ids)}")
    if held:
        log(f"held: {len(held)} {'job' if len(held) == 1 else 'jobs'} not started: {' '.join(r['id'] for r in held)}")
        sys.exit(EXIT_HELD)
    sys.exit(1 if bad else EXIT_GATED if gated else 0)


if __name__ == "__main__":
    main()
