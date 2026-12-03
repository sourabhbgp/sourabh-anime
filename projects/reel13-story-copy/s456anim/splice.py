#!/usr/bin/env python3
"""Splice re-rendered time ranges into a finished part-2 file without re-encoding the rest.
Every range must start and end on a keyframe of the base file (or at its end): the base's untouched stretches are
stream copied, the new ranges (rendered by build.py --from/--to with the same encode settings, no audio) go in between,
and the full part-2 mix (media/half2/HALF2-mix.wav) is laid over the whole.
Usage (repo root): .venv-parler/bin/python projects/reel13-story-copy/s456anim/splice.py BASE NEW  PART:T0:T1 [PART:T0:T1 ...]
  e.g. splice.py s456-step2-v2 s456-step2-v3 v3p-43:10.3:15.4 v3p-end:38.8:48.5"""
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent
OUT = HERE / "out"
MIX = HERE.parent / "media/half2/HALF2-mix.wav"
FPS = 30


def keyframes(f):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-skip_frame", "nokey", "-show_entries",
                        "frame=pts_time", "-of", "csv=p=0", str(f)], capture_output=True, text=True).stdout.split()
    return [round(float(x.strip(",")) * FPS) for x in r if x.strip(",")]


def nframes(f):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-count_packets", "-show_entries",
                        "stream=nb_read_packets", "-of", "csv=p=0", str(f)], capture_output=True, text=True)
    return int(r.stdout.strip())


def main():
    base, new, parts = sys.argv[1], sys.argv[2], sys.argv[3:]
    src = OUT / f"{base}.mp4"
    dst = OUT / f"{new}.mp4"
    assert not dst.exists(), f"{dst} exists: use a new name"
    total = nframes(src)
    kf = set(keyframes(src)) | {total}
    plan, cur = [], 0
    for p in parts:
        name, t0, t1 = p.split(":")
        f0, f1 = round(float(t0) * FPS), round(float(t1) * FPS)
        assert f0 in kf and f1 in kf, f"{p}: {f0}/{f1} not on a keyframe of {base}"
        pf = OUT / f"{name}.mp4"
        assert nframes(pf) == f1 - f0, f"{pf.name}: {nframes(pf)} frames, want {f1 - f0}"
        if f0 > cur:
            plan.append(("base", cur, f0))
        plan.append((pf, f0, f1))
        cur = f1
    if cur < total:
        plan.append(("base", cur, total))
    tmp = OUT / f"_splice-{new}"
    tmp.mkdir(exist_ok=True)
    lst = []
    for i, (what, f0, f1) in enumerate(plan):
        seg = tmp / f"{i:02d}.mp4"
        if what == "base":
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{f0 / FPS:.4f}", "-i", str(src), "-an", "-c:v", "copy",
                            "-frames:v", str(f1 - f0), "-avoid_negative_ts", "make_zero", str(seg)], check=True)
        else:
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(what), "-an", "-c:v", "copy", str(seg)], check=True)
        n = nframes(seg)
        assert n == f1 - f0, f"segment {i} ({what} {f0}-{f1}): {n} frames"
        lst.append(f"file '{seg}'")
        print(i, what if what == "base" else what.name, f0, f1, "ok")
    (tmp / "list.txt").write_text("\n".join(lst) + "\n")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(tmp / "list.txt"),
                    "-i", str(MIX), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                    "-ar", "48000", "-shortest", "-movflags", "+faststart", str(dst)], check=True)
    n = nframes(dst)
    dec = subprocess.run(["ffmpeg", "-v", "error", "-i", str(dst), "-f", "null", "-"], capture_output=True, text=True)
    print(json.dumps(dict(out=str(dst), frames=n, want=total, decode_errors=dec.stderr.strip()[:300])))
    assert n == total and not dec.stderr.strip()
    for f in tmp.iterdir():
        f.unlink()
    tmp.rmdir()


if __name__ == "__main__":
    main()
