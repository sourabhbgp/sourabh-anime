#!/usr/bin/env python3
"""Reel 14 Darwaza r14l (FIX-R14L-S5-FACE-BRIEF.md): splice her re-laid talking mouths into r14k, nothing else.

Shots (r14k frames [a, b), frames rendered by render_r14l.py, renamed to r14k numbering in work/r14l/sp-*):
given on the command line as a,b,dir triples. Method: shot_splice.py's GOP splice, with cut_r14k.py's concat (each
part's frame count pinned in the list: r14k is itself a concat, and shot_splice.py's unpinned concat drifted on it).
Only the GOPs around each shot are re-encoded (x264 as the master); every other packet is stream-copied; the audio is
r14k's, stream-copied. Verify: every frame outside the shots pixel-identical, every packet outside the re-encoded GOP
spans bit-identical, audio packet list identical. Writes video/r14/SPLICE-r14l.md and reviews/r14/r14l-strip.png.

Run (repo root): .venv-parler/bin/python projects/reel14-darwaza/video/r14/splice_r14l.py <out.mp4> a,b,dir [a,b,dir ...]
"""
import hashlib
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import shot_splice as S  # noqa: E402

FPS, W, H = 30, 1080, 1920
MASTER = HERE / "darwaza-r14k.mp4"


def run(cmd):
    return subprocess.run([str(c) for c in cmd], check=True, capture_output=True, text=True).stdout


def nframes(p):
    return int(run(["ffprobe", "-v", "error", "-select_streams", "v", "-count_packets", "-show_entries",
                    "stream=nb_read_packets", "-of", "csv=p=0", p]).strip())


def main():
    out = Path(sys.argv[1])
    shots = []
    for t in sys.argv[2:]:
        a, b, d = t.split(",", 2)
        shots.append((int(a), int(b), Path(d)))
    shots.sort()
    if out.exists():
        raise SystemExit(f"{out} exists: new name per render")
    mi = S.info(MASTER)
    tb = mi["tb"].split("/")[1]
    pk = S.vpackets(MASTER)
    keys, _, closed = S.keyframes(pk)
    nf = len(pk)
    assert closed, "master keyframes not closed-GOP"
    spans = []
    for a, b, d in shots:
        k0 = max(k for k in keys if k <= a)
        k1 = min([k for k in keys if k >= b] + [nf])
        miss = [f for f in range(a, b) if not (d / f"f{f:04d}.png").exists()]
        assert not miss, (d, miss[:5])
        spans.append((k0, k1, a, b, d))
    for (x0, x1, *_), (y0, y1, *_) in zip(spans, spans[1:]):
        assert x1 <= y0, "spans overlap"
    tmp = HERE / "work" / "splice-r14l"
    tmp.mkdir(parents=True, exist_ok=True)
    for f in tmp.glob("*"):
        f.unlink()
    cuts = sorted({k for s in spans for k in s[:2] if 0 < k < nf})
    run(["ffmpeg", "-v", "error", "-y", "-i", MASTER, "-map", "0:v", "-c", "copy", "-f", "segment", "-segment_frames",
         ",".join(map(str, cuts)), "-segment_format", "mp4", "-reset_timestamps", "1", tmp / "seg%d.mp4"])
    bounds = [0] + cuts + [nf]
    segs = {bounds[i]: tmp / f"seg{i}.mp4" for i in range(len(bounds) - 1)}
    # re-encode each span: [a, b) from the new frames, the rest of its GOPs from the decoded master
    dec = S.decoder(MASTER, W, H)
    f = 0
    enc_parts = {}
    for k0, k1, a, b, d in spans:
        p = tmp / f"span{k0}.mp4"
        enc = S.encoder(p, W, H, ["-video_track_timescale", tb])
        while f < k1:
            fr = S.read(dec, W, H)
            if f >= k0:
                enc.stdin.write(S.png(d, f, W, H) if a <= f < b else fr)
            f += 1
        enc.stdin.close(); enc.wait()
        if S.info(p)["extradata"] != mi["extradata"]:
            raise SystemExit(f"span {k0}: SPS/PPS differ from the master's")
        enc_parts[k0] = p
    dec.kill()
    parts, nfr = [], []
    for i in range(len(bounds) - 1):
        s0, s1 = bounds[i], bounds[i + 1]
        p = enc_parts.get(s0, segs[s0])
        n = nframes(p)
        assert n == s1 - s0, (p, n, s1 - s0)
        parts.append(p); nfr.append(n)
    (tmp / "concat.txt").write_text("".join(f"file '{p.resolve()}'\nduration {n / FPS:.6f}\n" for p, n in zip(parts, nfr)))
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-auto_convert", "0", "-i", tmp / "concat.txt",
         "-i", MASTER, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "copy",
         "-video_track_timescale", tb, "-movflags", "+faststart", out])
    verify(out, spans)


def verify(out, spans):
    fails, lines = [], []
    mp, np_ = S.vpackets(MASTER), S.vpackets(out)
    if len(mp) != len(np_):
        fails.append(f"frame count {len(np_)} vs master {len(mp)}")
    step = int(S.info(MASTER)["tb"].split("/")[1]) // FPS
    inspan = lambda i: any(k0 <= i < k1 for k0, k1, *_ in spans)          # noqa: E731
    inshot = lambda i: any(a <= i < b for _, _, a, b, _ in spans)          # noqa: E731
    npk = {p[0]: p for p in np_}
    pk_diff = [p[0] // step for p in mp if not inspan(p[0] // step) and (p[0] not in npk or npk[p[0]][3:] != p[3:])]
    if pk_diff:
        fails.append(f"{len(pk_diff)} packets outside the spans differ: {pk_diff[:20]}")
    dm, dn = S.decoder(MASTER, W, H), S.decoder(out, W, H)
    f, diff, outside, rows = 0, [], [], []
    while True:
        x, y = S.read(dm, W, H), S.read(dn, W, H)
        if x is None or y is None:
            if (x is None) != (y is None):
                fails.append(f"decoded counts differ at {f}")
            break
        if x != y:
            diff.append(f)
            if not inshot(f):
                d = np.abs(np.frombuffer(x, np.uint8).astype(np.int16) - np.frombuffer(y, np.uint8))
                outside.append((f, int(d.max()), round(float(d.mean()), 2)))
        if any(a <= f < b and (f - a) % 6 == 0 for _, _, a, b, _ in spans):
            rows.append((f, np.frombuffer(x, np.uint8).reshape(H, W, 3), np.frombuffer(y, np.uint8).reshape(H, W, 3)))
        f += 1
    reenc_only = [o for o in outside if inspan(o[0])]
    true_out = [o for o in outside if not inspan(o[0])]
    if true_out:
        fails.append(f"{len(true_out)} frames outside the re-encoded spans differ: {true_out[:20]}")
    am, an = (run(["ffmpeg", "-v", "error", "-i", p, "-map", "0:a", "-c", "copy", "-f", "framemd5", "-"]) for p in (MASTER, out))
    a_ok = hashlib.md5(am.encode()).hexdigest() == hashlib.md5(an.encode()).hexdigest()
    if not a_ok:
        fails.append("audio differs")
    # strip: before | after, every 6th frame of each shot, face crop
    tiles = []
    for fr, x, y in rows:
        t = Image.new("RGB", (540, 480))
        t.paste(Image.fromarray(x).resize((270, 480)), (0, 0)); t.paste(Image.fromarray(y).resize((270, 480)), (270, 0))
        tiles.append(t)
    if tiles:
        cols = 8
        sheet = Image.new("RGB", (540 * cols, 480 * ((len(tiles) + cols - 1) // cols)))
        for i, t in enumerate(tiles):
            sheet.paste(t, ((i % cols) * 540, (i // cols) * 480))
        rv = HERE.parent.parent / "reviews/r14"; rv.mkdir(parents=True, exist_ok=True)
        sheet.save(rv / "r14l-strip.png")
    ok = not fails
    rep = [f"# Splice r14l: {'PASS' if ok else 'FAIL'}", "",
           f"- master `video/r14/darwaza-r14k.mp4` ({len(mp)} frames), new `{out.name}` ({len(np_)} frames)",
           "- shots replaced (r14k frames): " + ", ".join(f"[{a}, {b}) in GOP span [{k0}, {k1})" for k0, k1, a, b, _ in spans),
           f"- frames that differ from the master: {len(diff)}; all inside the shots: {len(diff) - len(outside)}",
           f"- frames outside the shots but inside a re-encoded GOP span that differ (codec only, max/mean): {len(reenc_only)}"
           + (f" {reenc_only[:12]}" if reenc_only else ""),
           f"- frames outside the re-encoded spans that differ: **{len(true_out)}**",
           f"- video packets outside the spans not bit-identical: **{len(pk_diff)}**",
           f"- audio packets (framemd5) equal to the master: **{a_ok}**",
           "- strip (before | after, every 6th frame of each shot): `reviews/r14/r14l-strip.png`"]
    rep += [f"- FAIL: {x}" for x in fails]
    (HERE / "SPLICE-r14l.md").write_text("\n".join(rep) + "\n")
    print("\n".join(rep))
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
