#!/usr/bin/env python3
"""Assemble Scene 1 wave 1 (0 to 73.5 s): the night cuts S1-01 to the black S1-25, with the sound mix.

Timeline: director/PRODUCTION-S1.md section 1 (New start column), 24 fps, 1920x1080.
Re-run whenever a clip in render/cuts is replaced:

    python3 video/s1-prod/assemble.py          # build render/s1-wave1.mp4, then check it
    python3 video/s1-prod/assemble.py --check  # only check the existing render

Rules built in:
- Start frame of a cut = floor(New start x 24). Every clip is trimmed, or padded by holding its last frame, to the
  exact frame count up to the next start.
- Hard cuts by default. A cut marked dissolve=True fades in over its own first 12 frames, over the held last frame of
  the cut before it (the clips have no handles), so it still starts on its New start frame.
- The last cut fades to black over its last 12 frames. If the clip already ends on black (baked fade) it is left alone.
- Black runs to 73.5 s. Sound: s1-mix-v3.wav 0 to 73.5 s, 1 s fade out at the end only.
"""
import json
import math
import subprocess
import sys
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[2]
CUTS_DIR = PROJECT / "render" / "cuts"
OUT = PROJECT / "render" / "s1-wave1.mp4"
MIX = PROJECT / "media" / "sound" / "s1" / "s1-mix-v3.wav"
REPORT = Path(__file__).resolve().parent / "assembly-check.json"

FPS = 24
W, H = 1920, 1080
END_S = 73.5          # end of the black S1-25
BLACK_S = 70.5        # plan start of S1-25
XF = 12               # dissolve and fade length, frames

# (cut, New start in seconds, file, dissolve in)
CUTS = [
    ("S1-01", 0.0, CUTS_DIR / "S1-01.mp4", False),
    ("S1-02", 3.0, CUTS_DIR / "S1-02.mp4", False),
    ("S1-03", 6.5, CUTS_DIR / "S1-03.mp4", False),
    ("S1-04", 10.5, CUTS_DIR / "S1-04.mp4", False),
    ("S1-05", 14.0, CUTS_DIR / "S1-05.mp4", False),
    ("S1-06", 16.5, PROJECT / "render" / "pilot-s1-06.mp4", False),   # approved pilot, first 4.5 s
    ("S1-08", 21.0, CUTS_DIR / "S1-08.mp4", False),
    ("S1-09", 23.0, CUTS_DIR / "S1-09.mp4", False),
    ("S1-10", 25.6, CUTS_DIR / "S1-10.mp4", False),
    ("S1-11", 31.1, CUTS_DIR / "S1-11.mp4", False),
    ("S1-12", 33.6, CUTS_DIR / "S1-12.mp4", False),
    ("S1-13", 36.6, CUTS_DIR / "S1-13.mp4", False),
    ("S1-14", 40.6, CUTS_DIR / "S1-14.mp4", True),
    ("S1-15", 43.1, CUTS_DIR / "S1-15.mp4", True),
    ("S1-16", 45.6, CUTS_DIR / "S1-16.mp4", False),
    ("S1-17", 48.1, CUTS_DIR / "S1-17.mp4", False),
    ("S1-18a", 52.6, CUTS_DIR / "S1-18a.mp4", False),
    ("S1-18b", 54.6, CUTS_DIR / "S1-18b.mp4", False),
    ("S1-19", 56.2, CUTS_DIR / "S1-19.mp4", False),
    ("S1-20", 59.4, CUTS_DIR / "S1-20.mp4", False),
    ("S1-21", 60.9, CUTS_DIR / "S1-21.mp4", True),
    ("S1-22", 63.9, CUTS_DIR / "S1-22.mp4", False),
    ("S1-23-24", 65.9, CUTS_DIR / "S1-23-24.mp4", False),
]


def fr(sec):
    return int(math.floor(sec * FPS + 1e-6))


TOTAL = fr(END_S)
BLACK_F = fr(BLACK_S)


def plan():
    rows = []
    for i, (cut, start, path, dis) in enumerate(CUTS):
        s = fr(start)
        e = fr(CUTS[i + 1][1]) if i + 1 < len(CUTS) else BLACK_F
        rows.append({"cut": cut, "start_s": start, "start_f": s, "frames": e - s, "path": path, "dissolve": dis})
    return rows


def run(cmd, **kw):
    return subprocess.run(cmd, check=True, capture_output=True, **kw)


def count_frames(path):
    out = run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries",
               "stream=nb_read_packets", "-of", "csv=p=0", str(path)]).stdout.decode().strip()
    return int(out.split(",")[0])


def gray(path, w=160, h=90):
    """Every frame as a small grey picture (list of bytes)."""
    raw = run(["ffmpeg", "-v", "error", "-i", str(path), "-vf", f"scale={w}:{h}:flags=area,format=gray",
               "-f", "rawvideo", "-"]).stdout
    n = w * h
    return [raw[i:i + n] for i in range(0, len(raw) - n + 1, n)]


def mad(a, b):
    return sum(abs(x - y) for x, y in zip(a, b)) / len(a)


def mean(a):
    return sum(a) / len(a)


def build():
    rows = plan()
    missing = [str(r["path"]) for r in rows if not r["path"].exists()]
    if missing:
        sys.exit("missing clips:\n" + "\n".join(missing))

    inputs, parts, notes = [], [], []
    for i, r in enumerate(rows):
        inputs += ["-i", str(r["path"])]
        have = count_frames(r["path"])
        need = r["frames"]
        nxt_dissolve = i + 1 < len(rows) and rows[i + 1]["dissolve"]
        want = need + (XF if nxt_dissolve else 0)      # held tail under the next cut's dissolve
        chain = f"[{i}:v]fps={FPS},scale={W}:{H}:flags=lanczos,setsar=1,format=yuv420p,trim=end_frame={min(have, want)},setpts=PTS-STARTPTS"
        if have < want:
            chain += f",tpad=stop_mode=clone:stop={want - have}"
        if i == len(rows) - 1:
            tail = gray_tail_luma(r["path"])
            if tail > 20:                               # not already black: fade here
                chain += f",fade=t=out:start_frame={need - XF}:nb_frames={XF}"
                notes.append(f"{r['cut']}: fade to black applied here")
            else:
                notes.append(f"{r['cut']}: fade to black is baked in the clip (last frame luma {tail:.0f})")
        chain += f",settb=1/{FPS}[c{i}]"
        parts.append(chain)
        if have != need:
            what = "trimmed" if have > need else "last frame held"
            notes.append(f"{r['cut']}: clip {have} f, plan {need} f ({what}, {abs(have - need)} f)")
        if nxt_dissolve:
            notes.append(f"{r['cut']}: last frame held {XF} f under the dissolve into {rows[i + 1]['cut']}")

    # join: concat runs of hard cuts, xfade into each dissolve cut
    cur, cur_len, k = None, 0, 0
    group = []

    def flush():
        nonlocal cur, cur_len, k, group
        if not group:
            return
        labels = ([cur] if cur else []) + [g[0] for g in group]
        if len(labels) > 1:
            k += 1
            parts.append("".join(labels) + f"concat=n={len(labels)}:v=1:a=0,settb=1/{FPS}[j{k}]")
            cur = f"[j{k}]"
        else:
            cur = labels[0]
        cur_len += sum(g[1] for g in group)
        group = []

    for i, r in enumerate(rows):
        if r["dissolve"]:
            flush()
            # cur now ends with XF held frames; the dissolve covers exactly those
            k += 1
            off = (cur_len) / FPS
            parts.append(f"{cur}[c{i}]xfade=transition=fade:duration={XF / FPS}:offset={off:.6f},settb=1/{FPS}[j{k}]")
            cur = f"[j{k}]"
            cur_len += r["frames"]
        else:
            group.append((f"[c{i}]", r["frames"]))
    flush()
    black = TOTAL - BLACK_F
    parts.append(f"color=c=black:s={W}x{H}:r={FPS}:d={black / FPS:.6f},format=yuv420p,settb=1/{FPS}[blk]")
    parts.append(f"{cur}[blk]concat=n=2:v=1:a=0,trim=end_frame={TOTAL},setpts=PTS-STARTPTS[v]")
    a_in = len(rows)
    parts.append(f"[{a_in}:a]atrim=0:{END_S},asetpts=PTS-STARTPTS,afade=t=out:st={END_S - 1}:d=1[a]")

    OUT.parent.mkdir(parents=True, exist_ok=True)
    cmd = ["ffmpeg", "-y", "-v", "error", *inputs, "-i", str(MIX), "-filter_complex", ";".join(parts),
           "-map", "[v]", "-map", "[a]", "-r", str(FPS), "-c:v", "libx264", "-profile:v", "high", "-preset", "slow",
           "-crf", "14", "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709",
           "-colorspace", "bt709", "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-movflags", "+faststart",
           "-t", f"{END_S}", str(OUT)]
    res = subprocess.run(cmd, capture_output=True)
    if res.returncode:
        sys.exit(res.stderr.decode()[-3000:])
    for n in notes:
        print("  note:", n)
    print("built", OUT)
    return notes


def gray_tail_luma(path):
    out = run(["ffmpeg", "-v", "error", "-sseof", "-0.2", "-i", str(path), "-vf",
               "signalstats,metadata=print:key=lavfi.signalstats.YAVG:file=-", "-f", "null", "-"]).stdout.decode()
    vals = [float(l.split("=")[1]) for l in out.splitlines() if "YAVG" in l]
    return vals[-1] if vals else 255.0


def check(notes=None):
    rows = plan()
    out = gray(OUT)
    rep = {"frames": len(out), "plan_frames": TOTAL, "cuts": [], "problems": [], "notes": notes or []}
    if len(out) != TOTAL:
        rep["problems"].append(f"frame count {len(out)} != {TOTAL}")

    print(f"\n{'cut':9} {'plan s':>7} {'plan f':>6} {'meas f':>6} {'meas s':>7}  match  kind")
    for r in rows:
        src = gray(r["path"])
        probe = XF if r["dissolve"] else 0          # a dissolve cut is fully itself from its 12th frame
        best, best_d = None, 1e9
        for d in range(-4, 5):
            f = r["start_f"] + d + probe
            if 0 <= f < len(out):
                m = mad(out[f], src[probe])
                if m < best_d:
                    best, best_d = r["start_f"] + d, m
        # for a hard cut also confirm the frame before belongs to the previous shot
        ok = best == r["start_f"] and best_d < 2.0
        if not ok:
            rep["problems"].append(f"{r['cut']}: plan frame {r['start_f']}, measured {best} (diff {best_d:.2f})")
        rep["cuts"].append({"cut": r["cut"], "plan_s": r["start_s"], "plan_f": r["start_f"], "measured_f": best,
                            "measured_s": round(best / FPS, 3), "match_diff": round(best_d, 2),
                            "kind": "dissolve 12 f" if r["dissolve"] else "hard"})
        print(f"{r['cut']:9} {r['start_s']:7.1f} {r['start_f']:6d} {best:6d} {best / FPS:7.3f}  {best_d:5.2f}  "
              f"{'dissolve' if r['dissolve'] else 'hard'}{'' if ok else '   <-- CHECK'}")

    # brightness and motion, frame by frame
    luma = [mean(f) for f in out]
    diffs = [mad(out[i], out[i - 1]) for i in range(1, len(out))]
    starts = {r["start_f"]: r for r in rows}

    # black: allowed only from the fade (BLACK_F - XF) on
    blacks = [i for i, l in enumerate(luma) if l < 4 and i < BLACK_F - XF]
    if blacks:
        rep["problems"].append(f"black frames before the fade: {blacks[:10]}")
    not_black = [i for i in range(BLACK_F, len(out)) if luma[i] > 1.5]
    if not_black:
        rep["problems"].append(f"S1-25 not black at frames {not_black[:10]}")
    rep["black_from_f"] = next((i for i in range(len(luma)) if all(l <= 1.5 for l in luma[i:])), None)

    # frozen stretches (identical frames) outside the black
    run_start, freezes = None, []
    for i, d in enumerate(diffs, start=1):
        if i >= BLACK_F:
            break
        if d < 0.002:
            run_start = run_start if run_start is not None else i - 1
        else:
            if run_start is not None and i - run_start >= 8:
                freezes.append((run_start, i - 1))
            run_start = None
    rep["frozen"] = [{"from_f": a, "to_f": b, "from_s": round(a / FPS, 2), "len_f": b - a + 1} for a, b in freezes]

    # brightness step at every cut, and any large step that is not on a planned cut
    rep["luma_steps"] = []
    for r in rows[1:]:
        f = r["start_f"]
        if r["dissolve"]:
            a, b = luma[f - 1], luma[f + XF]
        else:
            a, b = luma[f - 1], luma[f]
        rep["luma_steps"].append({"cut": r["cut"], "before": round(a, 1), "after": round(b, 1), "step": round(b - a, 1)})
    unplanned = []
    for i in range(1, BLACK_F - XF):
        if i in starts:
            continue
        if any(r["dissolve"] and r["start_f"] <= i <= r["start_f"] + XF for r in rows):
            continue
        if abs(luma[i] - luma[i - 1]) > 2.5 or diffs[i - 1] > 12:
            unplanned.append({"f": i, "s": round(i / FPS, 2), "luma_step": round(luma[i] - luma[i - 1], 1),
                              "diff": round(diffs[i - 1], 1)})
    rep["unplanned_jumps"] = unplanned

    REPORT.write_text(json.dumps(rep, indent=1, default=str))
    print(f"\nframes {len(out)} (plan {TOTAL}); black from frame {rep['black_from_f']} "
          f"({(rep['black_from_f'] or 0) / FPS:.2f} s)")
    print("frozen stretches (8 f or more):", rep["frozen"] or "none")
    print("jumps away from planned cuts:", unplanned or "none")
    print("problems:", rep["problems"] or "none")
    print("report:", REPORT)
    return rep


if __name__ == "__main__":
    n = None
    if "--check" not in sys.argv:
        n = build()
    check(n)
