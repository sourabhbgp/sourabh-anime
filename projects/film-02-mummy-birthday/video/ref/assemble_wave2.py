#!/usr/bin/env python3
"""Assemble the WHOLE Scene 1 (0 to 132.2 s, 41 shots + the black S1-25), with sound mix v4. Wave 2.

S1-35 / S1-39 (and any cut) fall back to the animatic segment while their clip is absent: re-run to drop them in.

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
OUT = PROJECT / "render" / "s1-wave2.mp4"
MIX = PROJECT / "media" / "sound" / "s1" / "s1-mix-v4.wav"
ANIMATIC = PROJECT / "render" / "s1-ek-animatic-v2-sound.mp4"   # OLD timeline (134.5 s), source of placeholders
REPORT = Path(__file__).resolve().parent / "assembly-check-wave2.json"

FPS = 24
W, H = 1920, 1080
END_S = 132.2
XF = 12               # dissolve and fade length, frames
PILOT_3840 = PROJECT / "render" / "pilot-s1-38-40.mp4"   # no-wind re-render: S1-38 = first 108 f, S1-40 = next 158 f

# (cut, New start s, file or None, dissolve in, src offset f, src length f or None, placeholder (old start s, len s) or None, fade_up)
# Placeholder cuts use the file when it exists; otherwise the animatic segment at the old timeline position.
def C(cut, start, path, dis=False, off=0, n=None, ph=None, fadeup=False):
    return dict(cut=cut, start_s=start, path=path, dissolve=dis, off=off, n=n, ph=ph, fadeup=fadeup)

CUTS = [
    C("S1-01", 0.0, CUTS_DIR / "S1-01.mp4"),
    C("S1-02", 3.0, CUTS_DIR / "S1-02.mp4"),
    C("S1-03", 6.5, CUTS_DIR / "S1-03.mp4"),
    C("S1-04", 10.5, CUTS_DIR / "S1-04.mp4"),
    C("S1-05", 14.0, CUTS_DIR / "S1-05.mp4"),
    C("S1-06", 16.5, PROJECT / "render" / "pilot-s1-06.mp4"),   # approved pilot, first 4.5 s
    C("S1-08", 21.0, CUTS_DIR / "S1-08.mp4"),
    C("S1-09", 23.0, CUTS_DIR / "S1-09.mp4"),
    C("S1-10", 25.6, CUTS_DIR / "S1-10.mp4"),
    C("S1-11", 31.1, CUTS_DIR / "S1-11.mp4"),
    C("S1-12", 33.6, CUTS_DIR / "S1-12.mp4"),
    C("S1-13", 36.6, CUTS_DIR / "S1-13.mp4"),
    C("S1-14", 40.6, CUTS_DIR / "S1-14.mp4", True),
    C("S1-15", 43.1, CUTS_DIR / "S1-15.mp4", True),
    C("S1-16", 45.6, CUTS_DIR / "S1-16.mp4"),
    C("S1-17", 48.1, CUTS_DIR / "S1-17.mp4"),
    C("S1-18a", 52.6, CUTS_DIR / "S1-18a.mp4"),
    C("S1-18b", 54.6, CUTS_DIR / "S1-18b.mp4"),
    C("S1-19", 56.2, CUTS_DIR / "S1-19.mp4"),
    C("S1-20", 59.4, CUTS_DIR / "S1-20.mp4"),
    C("S1-21", 60.9, CUTS_DIR / "S1-21.mp4", True),
    C("S1-22", 63.9, CUTS_DIR / "S1-22.mp4"),
    C("S1-23-24", 65.9, CUTS_DIR / "S1-23-24.mp4"),
    C("S1-25", 70.5, None),                                      # black, 3.0 s, crickets carry through
    C("S1-26", 73.5, CUTS_DIR / "S1-26.mp4", fadeup=True),       # 12 f fade up from black (not baked in the clip)
    C("S1-27", 77.0, CUTS_DIR / "S1-27.mp4"),
    C("S1-28", 78.5, CUTS_DIR / "S1-28.mp4"),
    C("S1-29", 80.5, CUTS_DIR / "S1-29.mp4"),                    # the approved door
    C("S1-30", 84.0, CUTS_DIR / "S1-30.mp4"),
    C("S1-31", 86.8, CUTS_DIR / "S1-31.mp4"),
    C("S1-32", 89.0, CUTS_DIR / "S1-32.mp4"),
    C("S1-33", 90.5, CUTS_DIR / "S1-33.mp4"),
    C("S1-34", 96.0, CUTS_DIR / "S1-34.mp4"),
    C("S1-35", 99.0, CUTS_DIR / "S1-35.mp4", ph=(101.5, 2.0)),   # still being built
    C("S1-36", 101.0, CUTS_DIR / "S1-36.mp4"),
    C("S1-37", 103.5, CUTS_DIR / "S1-37.mp4"),
    C("S1-38", 107.1, PILOT_3840, n=108),
    C("S1-39", 111.6, CUTS_DIR / "S1-39.mp4", ph=(115.0, 3.0)),  # may still be rebuilt
    C("S1-40", 114.6, PILOT_3840, off=108, n=158),
    C("S1-41", 121.2, CUTS_DIR / "S1-41.mp4"),
    C("S1-42", 123.2, PROJECT / "render" / "pilot-s1-42.mp4"),   # title cut, fade to black baked in
]
BLACK_CUT = "S1-25"


def fr(sec):
    return int(math.floor(sec * FPS + 1e-6))


TOTAL = fr(END_S)
BLACK_ROW = next(i for i, c in enumerate(CUTS) if c["cut"] == BLACK_CUT)


def resolve(c):
    """Source for a cut: (path, off, n, is_placeholder). A missing file with a placeholder uses the animatic."""
    if c["path"] is None:
        return None, 0, None, False
    if c["path"].exists():
        return c["path"], c["off"], c["n"], False
    if c["ph"]:
        old_s, old_len = c["ph"]
        return ANIMATIC, fr(old_s), fr(old_len), True
    sys.exit(f"missing clip with no placeholder: {c['path']}")


def plan():
    rows = []
    for i, c in enumerate(CUTS):
        s = fr(c["start_s"])
        e = fr(CUTS[i + 1]["start_s"]) if i + 1 < len(CUTS) else TOTAL
        path, off, n, ph = resolve(c)
        rows.append({**c, "start_f": s, "frames": e - s, "src": path, "off": off, "n": n, "placeholder": ph})
    return rows


def run(cmd, **kw):
    return subprocess.run(cmd, check=True, capture_output=True, **kw)


def count_frames(path):
    out = run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries",
               "stream=nb_read_packets", "-of", "csv=p=0", str(path)]).stdout.decode().strip()
    return int(out.split(",")[0])


def gray(path, w=160, h=90):
    raw = run(["ffmpeg", "-v", "error", "-i", str(path), "-vf", f"scale={w}:{h}:flags=area,format=gray",
               "-f", "rawvideo", "-"]).stdout
    n = w * h
    return [raw[i:i + n] for i in range(0, len(raw) - n + 1, n)]


def mad(a, b):
    return sum(abs(x - y) for x, y in zip(a, b)) / len(a)


def mean(a):
    return sum(a) / len(a)


def edge_luma(path, first, off=0):
    args = ["-ss", f"{off / FPS:.4f}"] if first else ["-sseof", "-0.2"]
    out = run(["ffmpeg", "-v", "error", *args, "-i", str(path), "-vf",
               "signalstats,metadata=print:key=lavfi.signalstats.YAVG:file=-", "-f", "null", "-"]).stdout.decode()
    vals = [float(l.split("=")[1]) for l in out.splitlines() if "YAVG" in l]
    return (vals[0] if first else vals[-1]) if vals else 255.0


def build():
    rows = plan()
    inputs, parts, notes, labels_of = [], [], [], {}
    for r in rows:
        if r["placeholder"]:
            notes.append(f"{r['cut']}: PLACEHOLDER from the animatic v2 (old {r['ph'][0]} s, {r['frames']} f)")
    k_in = 0
    for i, r in enumerate(rows):
        need = r["frames"]
        nxt = rows[i + 1] if i + 1 < len(rows) else None
        nxt_dissolve = bool(nxt and nxt["dissolve"])
        want = need + (XF if nxt_dissolve else 0)
        if r["src"] is None:                                   # black cut
            parts.append(f"color=c=black:s={W}x{H}:r={FPS}:d={need / FPS:.6f},format=yuv420p,settb=1/{FPS}[c{i}]")
            continue
        inputs += ["-i", str(r["src"])]
        idx = k_in; k_in += 1
        have = (r["n"] if r["n"] else count_frames(r["src"]) - r["off"])
        if r["placeholder"]:
            have = min(have, need)
        use = min(have, want)
        chain = (f"[{idx}:v]fps={FPS},scale={W}:{H}:flags=lanczos,setsar=1,format=yuv420p,"
                 f"trim=start_frame={r['off']}:end_frame={r['off'] + use},setpts=PTS-STARTPTS")
        if have < want:
            chain += f",tpad=stop_mode=clone:stop={want - have}"
        if r["fadeup"]:
            if edge_luma(r["src"], True) > 20:
                chain += f",fade=t=in:start_frame=0:nb_frames={XF}"
                notes.append(f"{r['cut']}: 12 f fade up from black applied here")
        if r["cut"] == "S1-23-24" or r["cut"] == "S1-42":
            tail = edge_luma(r["src"], False)
            notes.append(f"{r['cut']}: last frame luma {tail:.0f} (fade to black is baked in the clip)")
        chain += f",settb=1/{FPS}[c{i}]"
        parts.append(chain)
        if have != need and not r["placeholder"]:
            notes.append(f"{r['cut']}: clip {have} f, plan {need} f ({'trimmed' if have > need else 'last frame held'}, {abs(have - need)} f)")
        if nxt_dissolve:
            notes.append(f"{r['cut']}: last frame held {XF} f under the dissolve into {nxt['cut']}")

    cur, cur_len, k, group = None, 0, 0, []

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
            k += 1
            parts.append(f"{cur}[c{i}]xfade=transition=fade:duration={XF / FPS}:offset={cur_len / FPS:.6f},settb=1/{FPS}[j{k}]")
            cur = f"[j{k}]"
            cur_len += r["frames"]
        else:
            group.append((f"[c{i}]", r["frames"]))
    flush()
    parts.append(f"{cur}trim=end_frame={TOTAL},setpts=PTS-STARTPTS[v]")
    parts.append(f"[{k_in}:a]atrim=0:{END_S},asetpts=PTS-STARTPTS,afade=t=out:st={END_S - 1}:d=1[a]")

    cmd = ["ffmpeg", "-y", "-v", "error", *inputs, "-i", str(MIX), "-filter_complex", ";".join(parts),
           "-map", "[v]", "-map", "[a]", "-r", str(FPS), "-c:v", "libx264", "-profile:v", "high", "-preset", "medium",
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


def check(notes=None):
    rows = plan()
    out = gray(OUT)
    rep = {"frames": len(out), "plan_frames": TOTAL, "cuts": [], "problems": [], "notes": notes or [],
           "placeholders": [r["cut"] for r in rows if r["placeholder"]]}
    if len(out) != TOTAL:
        rep["problems"].append(f"frame count {len(out)} != {TOTAL}")
    black_a, black_b = rows[BLACK_ROW]["start_f"], rows[BLACK_ROW + 1]["start_f"]
    fade_in_end = black_b + XF

    print(f"\n{'cut':9} {'plan s':>7} {'plan f':>6} {'meas f':>6} {'meas s':>7}  diff   kind")
    for r in rows:
        kind = "dissolve 12 f" if r["dissolve"] else ("fade up 12 f" if r["fadeup"] else "hard")
        if r["placeholder"]:
            kind += " PLACEHOLDER"
        if r["src"] is None:
            seg = out[r["start_f"]:r["start_f"] + r["frames"]]
            bad = [r["start_f"] + j for j, f in enumerate(seg) if mean(f) > 1.5]
            if bad:
                rep["problems"].append(f"{r['cut']} not black at frames {bad[:8]}")
            rep["cuts"].append({"cut": r["cut"], "plan_f": r["start_f"], "kind": "black", "black_frames": len(seg) - len(bad)})
            print(f"{r['cut']:9} {r['start_s']:7.1f} {r['start_f']:6d} {'-':>6}  black {len(seg) - len(bad)}/{len(seg)} f")
            continue
        src = gray(r["src"])[r["off"]: (r["off"] + r["n"]) if r["n"] else None]
        probe = XF if (r["dissolve"] or r["fadeup"]) else 0
        best, best_d = None, 1e9
        for d in range(-4, 5):
            f = r["start_f"] + d + probe
            if 0 <= f < len(out) and probe < len(src):
                m = mad(out[f], src[probe])
                if m < best_d:
                    best, best_d = r["start_f"] + d, m
        ok = best == r["start_f"] and best_d < 2.0
        if not ok:
            rep["problems"].append(f"{r['cut']}: plan frame {r['start_f']}, measured {best} (diff {best_d:.2f})")
        rep["cuts"].append({"cut": r["cut"], "plan_s": r["start_s"], "plan_f": r["start_f"], "measured_f": best,
                            "measured_s": round(best / FPS, 3), "match_diff": round(best_d, 2), "kind": kind})
        print(f"{r['cut']:9} {r['start_s']:7.1f} {r['start_f']:6d} {best:6d} {best / FPS:7.3f}  {best_d:5.2f}  "
              f"{kind}{'' if ok else '   <-- CHECK'}")

    luma = [mean(f) for f in out]
    diffs = [mad(out[i], out[i - 1]) for i in range(1, len(out))]
    starts = {r["start_f"] for r in rows}
    # black frames outside S1-25 and the planned fade down (before it) and fade up (after it), and the S1-42 tail
    end_fade_from = TOTAL - 40
    blacks = [i for i, l in enumerate(luma) if l < 4 and not (black_a - XF - 2 <= i < fade_in_end) and i < end_fade_from]
    if blacks:
        rep["problems"].append(f"black frames outside S1-25: {blacks[:10]}")
    rep["end_luma"] = [round(luma[-1], 1), round(luma[-12], 1), round(luma[-30], 1)]

    # frozen stretches of 8 f or more (identical frames), whole film except the black
    run_start, freezes = None, []
    for i, d in enumerate(diffs, start=1):
        frozen = d < 0.002 and not (black_a - 2 <= i < black_b)
        if frozen:
            run_start = run_start if run_start is not None else i - 1
        else:
            if run_start is not None and i - run_start >= 8:
                freezes.append((run_start, i - 1))
            run_start = None
    if run_start is not None and len(out) - run_start >= 8:
        freezes.append((run_start, len(out) - 1))
    rep["frozen"] = [{"from_f": a, "to_f": b, "from_s": round(a / FPS, 2), "len_f": b - a + 1} for a, b in freezes]

    rep["luma_steps"] = []
    for r in rows[1:]:
        f = r["start_f"]
        if r["src"] is None or f + XF >= len(out):
            continue
        a, b = (luma[f - 1], luma[f + XF]) if (r["dissolve"] or r["fadeup"]) else (luma[f - 1], luma[f])
        rep["luma_steps"].append({"cut": r["cut"], "before": round(a, 1), "after": round(b, 1), "step": round(b - a, 1)})
    unplanned = []
    for i in range(1, len(out)):
        if i in starts or black_a - XF - 2 <= i < fade_in_end or i >= end_fade_from:
            continue
        if any(r["dissolve"] and r["start_f"] <= i <= r["start_f"] + XF for r in rows):
            continue
        if abs(luma[i] - luma[i - 1]) > 2.5 or diffs[i - 1] > 12:
            unplanned.append({"f": i, "s": round(i / FPS, 2), "luma_step": round(luma[i] - luma[i - 1], 1),
                              "diff": round(diffs[i - 1], 1)})
    rep["unplanned_jumps"] = unplanned

    REPORT.write_text(json.dumps(rep, indent=1, default=str))
    print(f"\nframes {len(out)} (plan {TOTAL}); end luma {rep['end_luma']}")
    print("frozen stretches (8 f or more):", rep["frozen"] or "none")
    print("jumps away from planned cuts:", unplanned or "none")
    print("problems:", rep["problems"] or "none")
    print("placeholders:", rep["placeholders"] or "none")
    print("report:", REPORT)
    return rep


if __name__ == "__main__":
    n = None
    if "--check" not in sys.argv:
        n = build()
    check(n)
