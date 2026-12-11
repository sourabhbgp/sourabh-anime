#!/usr/bin/env python3
"""Frame-exact splice of the changed frames into poora-final and the Telugu mix under it (same idea as
reel14-darwaza/video/shot_splice.py, for many shots at once): every GOP of the master without a changed frame is stream
copied bit for bit; a GOP with changed frames is re-encoded once with the master's own x264 settings, its other frames
coming from the decoded master.   splice.py OUT.mp4"""
import json, shutil, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage
import te
sys.path.insert(0, str(te.ROOT / "projects/reel14-darwaza/video"))
import shot_splice as SS
W, H = te.W, te.H
X264 = ["-c:v", "libx264", "-crf", "14", "-tune", "animation", "-pix_fmt", "yuv420p", "-r", "30"]
NB = W * H * 3 // 2


def yuv_of(rgb_iter, n):
    """rgb frames -> yuv420p frames through one ffmpeg (the builds' own conversion)"""
    import threading
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-i", "-",
                          "-f", "rawvideo", "-pix_fmt", "yuv420p", "-"], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    def feed():
        for a in rgb_iter:
            p.stdin.write(a.tobytes())
        p.stdin.close()
    th = threading.Thread(target=feed); th.start()
    for _ in range(n):
        yield np.frombuffer(p.stdout.read(NB), np.uint8)
    th.join(); p.wait()


def frames(path, a, b, fmt):
    sz = NB if fmt == "yuv420p" else W * H * 3
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(path), "-vf", f"trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS",
                          "-f", "rawvideo", "-pix_fmt", fmt, "-"], stdout=subprocess.PIPE)
    for f in range(a, b):
        yield np.frombuffer(p.stdout.read(sz), np.uint8)
    p.stdout.close(); p.wait()


def main(out):
    out = Path(out)
    assert not out.exists(), f"{out} exists: new name per render"
    master = te.FINAL
    ch = {int(f): p for d in json.load(open(te.VIDEO / "changed.json")).values() for f, p in d.items()}
    pk = SS.vpackets(master)
    keys, disp, closed = SS.keyframes(pk)
    assert closed, "open GOPs"
    nf = len(pk)
    edges = keys + [nf]
    gops = [(a, b) for a, b in zip(edges, edges[1:])]
    hot = [any(a <= f < b for f in ch) for a, b in gops]
    plan = []
    for (a, b), h in zip(gops, hot):
        if plan and plan[-1][2] == h:
            plan[-1][1] = b
        else:
            plan.append([a, b, h])
    tmp = out.parent / "work" / out.stem
    shutil.rmtree(tmp, ignore_errors=True); tmp.mkdir(parents=True)
    cuts = [p[0] for p in plan if p[0] > 0]
    SS.run(["ffmpeg", "-v", "error", "-y", "-i", master, "-map", "0:v", "-c", "copy", "-f", "segment", "-segment_frames",
            ",".join(map(str, cuts)), "-segment_format", "mp4", "-reset_timestamps", "1", tmp / "seg%03d.mp4"])
    segs = sorted(tmp.glob("seg*.mp4"))
    assert len(segs) == len(plan), (len(segs), len(plan))
    mi = SS.info(master)
    parts = []
    for i, (a, b, h) in enumerate(plan):
        if not h:
            parts.append(segs[i]); continue
        fs = [f for f in range(a, b) if f in ch]
        # changed frames: the new yuv inside the mouth only, the master's own yuv elsewhere
        news = iter(yuv_of((np.asarray(Image.open(ch[f])) for f in fs), len(fs)))
        seg = tmp / f"new{i:03d}.mp4"
        enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "yuv420p", "-s", f"{W}x{H}", "-r", "30",
                                "-i", "-", *X264, "-video_track_timescale", mi["tb"].split("/")[1], str(seg)], stdin=subprocess.PIPE)
        rgb = frames(master, a, b, "rgb24")
        for f, y in zip(range(a, b), frames(master, a, b, "yuv420p")):
            r = next(rgb)
            if f in ch:
                n = next(news)
                d = (np.asarray(Image.open(ch[f])).reshape(-1) != r).reshape(H, W, 3).any(2)
                d = ndimage.binary_dilation(d, iterations=2)
                dc = d.reshape(H // 2, 2, W // 2, 2).any((1, 3))
                y = np.where(np.concatenate([d.ravel(), dc.ravel(), dc.ravel()]), n, y)
            enc.stdin.write(y.astype(np.uint8).tobytes())
        enc.stdin.close(); enc.wait()
        assert SS.info(seg)["extradata"] == mi["extradata"], "x264 headers differ from the master's"
        parts.append(seg)
        print("re-encoded", a, b, len(fs), "changed", flush=True)
    lst = tmp / "concat.txt"
    lst.write_text("".join(f"file '{p.resolve()}'\n" for p in parts))
    SS.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-auto_convert", "0", "-i", lst, "-i", te.TE / "audio/dub-te-v1.wav",
            "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-ar", "48000",
            "-video_track_timescale", mi["tb"].split("/")[1], "-movflags", "+faststart", out])
    # ---- proof
    np_ = SS.vpackets(out)
    step = int(mi["tb"].split("/")[1]) // 30
    cold = [(a, b) for a, b, h in plan if not h]
    mp_, nn = {p[0] // step: p[4] for p in pk}, {p[0] // step: p[4] for p in np_}
    pk_bad = [f for a, b in cold for f in range(a, b) if mp_.get(f) != nn.get(f)]
    rep = dict(frames=len(np_), master_frames=nf, changed=len(ch), reencoded=[[a, b] for a, b, h in plan if h], copied=cold,
               packets_differ_in_copied=len(pk_bad))
    worst, pix_bad, inhot = [], [], 0.0
    for f, (x, y) in enumerate(zip(frames(master, 0, nf, "yuv420p"), frames(out, 0, nf, "yuv420p"))):
        if any(a <= f < b for a, b in cold):
            if not np.array_equal(x, y):
                pix_bad.append(f)
        elif f not in ch:
            d = np.abs(x.astype(np.int16) - y)
            inhot = max(inhot, float(d.mean()))
            if d[:W * H].reshape(H, W).reshape(H // 8, 8, W // 8, 8).mean((1, 3)).max() > 8:
                worst.append(f)
    rep.update(copied_frames_not_identical=pix_bad, unchanged_in_reencoded_worst_mean_diff=round(inhot, 3),
               unchanged_in_reencoded_visible=worst)
    json.dump(rep, open(te.TE / f"qa/splice-{out.stem}.json", "w"), indent=1)
    print(json.dumps(rep))
    shutil.rmtree(tmp)


if __name__ == "__main__":
    main(sys.argv[1])
