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
An existing output is never overwritten unless --force.
"""
import argparse
import concurrent.futures as cf
import glob
import json
import os
import shutil
import subprocess
import sys
import threading
import time
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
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
TIMEOUT_S = 600
print_lock = threading.Lock()


def log(msg):
    with print_lock:
        print(msg, flush=True)


def resolve(p):
    p = Path(os.path.expanduser(p))
    return p if p.is_absolute() else (REPO / p)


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


def do_job(job, effort, force, retries):
    out = resolve(job["out"])
    if out.exists() and not force:  # skip BEFORE generating: an image made then thrown away is a wasted image
        log(f"[{job['id']}] skip: {out} exists (use --force)")
        return {"id": job["id"], "ok": False, "error": f"{out} exists (use --force)", "skipped": True}
    args = build_args(job)
    for attempt in range(retries + 1):
        log(f"[{job['id']}] start{' (retry)' if attempt else ''}")
        try:
            src, session, secs, err = run_codex(job, args, effort)
        except subprocess.TimeoutExpired:
            src, session, secs, err = None, job.get("resume"), TIMEOUT_S, "timeout"
        if src:
            break
        log(f"[{job['id']}] failed after {secs}s: {err}")
    if not src:
        return {"id": job["id"], "ok": False, "error": err, "session": session}
    out.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, out)
    w, h = image_size(out)
    rl = rate_limit(session) or {}
    rec = {"time": time.strftime("%Y-%m-%dT%H:%M:%S"), "id": job["id"], "ok": True,
           "out": str(out.relative_to(REPO)) if out.is_relative_to(REPO) else str(out),
           "size": f"{w}x{h}", "seconds": secs, "session": session, "source": str(src),
           "prompt": args["prompt"], "refs": args.get("referenced_image_paths", []),
           "resume": job.get("resume"), "edit_last": job.get("edit_last"), **rl}
    with print_lock, open(out.parent / "codex-images.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    log(f"[{job['id']}] done {secs}s {w}x{h} -> {rec['out']} (session {session}, quota {rl.get('used_percent')}%)")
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
    a = ap.parse_args()

    jobs = load_jobs(a)
    # jobs continuing the same chat run in order in one lane; every other job is its own lane
    lanes = {}
    for j in jobs:
        lanes.setdefault(j.get("resume") or f"new:{j['id']}", []).append(j)
    workers = max(1, min(a.max_parallel, len(lanes)))

    if a.dry_run:
        print(f"{len(jobs)} job(s), {len(lanes)} lane(s), {workers} at once")
        for j in jobs:
            print(f"\n[{j['id']}] -> {resolve(j['out'])}{'  (resume ' + j['resume'] + ')' if j.get('resume') else ''}")
            print(instruction(build_args(j)))
        return

    if not shutil.which("codex"):
        sys.exit("codex CLI not found on PATH")
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    log(f"{len(jobs)} job(s), {workers} at once")
    t0 = time.time()

    def run_lane(lane):
        return [do_job(j, a.effort, a.force, a.retries) for j in lane]

    results = []
    with cf.ThreadPoolExecutor(max_workers=workers) as ex:
        for res in ex.map(run_lane, lanes.values()):
            results += res
    ok = [r for r in results if r.get("ok")]
    bad = [r for r in results if not r.get("ok")]
    quota = next((r.get("used_percent") for r in reversed(ok) if r.get("used_percent") is not None), None)
    log(f"\n{len(ok)}/{len(results)} done in {round(time.time() - t0)}s; weekly Codex limit used: {quota}%")
    for r in bad:
        log(f"FAILED [{r['id']}]: {r.get('error')}")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
