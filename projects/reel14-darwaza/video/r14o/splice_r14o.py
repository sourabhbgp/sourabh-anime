#!/usr/bin/env python3
"""Reel 14 Darwaza r14o splice (R14O-FIX-BRIEF.md; a copy of r14n's splice tool, splice_r14m.py plus pure deletions: a,b,DEL): splice fix-package clips into a master, one pass per call.

Each replacement: master frames [a, b) become the n frames of a clip (n = b - a in place; n != b - a = a length change).
Route (splice_r14l.py, which verifies on this concat): the master's closed-GOP keyframes widen each [a, b) to [k0, k1);
only those spans are re-encoded (x264 as the master: shot_splice.X264, SPS/PPS checked equal); every other video packet
is stream-copied (segment muxer + concat demuxer with each part's frame count pinned). Clips are decoded to rgb24
(bgr0 clips exactly; yuv420p clips through ffmpeg's default path, as the master frames) and encoded once.
Audio: in place = the master's audio stream-copied; a length change needs --wav (the cut mix), encoded AAC 256k 48 kHz.
Verify: every master frame outside the spans equals its frame in the result (shifted by the length change after it),
pixel for pixel; every video packet outside the spans bit-identical (size + md5, pts shifted); audio packets identical
(in place). Frames inside a span but outside [a, b): codec-only diff listed. Exit 1 on any failure.

Run (from projects/reel14-darwaza): ../../.venv-parler/bin/python video/r14o/splice_r14o.py <master> <out> <name>
       a,b,clip [a,b,clip ...] [--wav mix.wav]
"""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import shot_splice as S  # noqa: E402

FPS, W, H = 30, 1080, 1920
FB = W * H * 3


def run(cmd):
    return subprocess.run([str(c) for c in cmd], check=True, capture_output=True, text=True).stdout


def nframes(p):
    return int(run(["ffprobe", "-v", "error", "-select_streams", "v", "-count_packets", "-show_entries",
                    "stream=nb_read_packets", "-of", "csv=p=0", p]).strip())


def main():
    args = sys.argv[1:]
    wav = None
    if "--wav" in args:
        i = args.index("--wav"); wav = Path(args[i + 1]); del args[i:i + 2]
    master, out, name = Path(args[0]), Path(args[1]), args[2]
    reps = []
    for t in args[3:]:
        a, b, c = t.split(",", 2)
        reps.append((int(a), int(b), None if c == "DEL" else Path(c)))
    reps.sort()
    if out.exists():
        raise SystemExit(f"{out} exists: new name per render")
    mi = S.info(master)
    tb = mi["tb"].split("/")[1]
    pk = S.vpackets(master)
    keys, _, closed = S.keyframes(pk)
    nf = len(pk)
    assert closed, "master keyframes not closed-GOP"
    # spans; merge reps whose GOP spans touch or overlap
    spans = []
    for a, b, c in reps:
        n = 0 if c is None else nframes(c)
        k0 = max(k for k in keys if k <= a)
        k1 = min([k for k in keys if k >= b] + [nf])
        if spans and k0 < spans[-1]["k1"]:
            assert a >= spans[-1]["reps"][-1][1], "replacements overlap"
            spans[-1]["k1"] = max(spans[-1]["k1"], k1); spans[-1]["reps"].append((a, b, c, n))
        else:
            spans.append(dict(k0=k0, k1=k1, reps=[(a, b, c, n)]))
    delta_total = sum(n - (b - a) for s in spans for a, b, c, n in s["reps"])
    if delta_total and wav is None:
        raise SystemExit("a length change needs --wav")
    tmp = HERE / "work" / f"splice-{name}"
    tmp.mkdir(parents=True, exist_ok=True)
    for f in tmp.glob("*"):
        f.unlink()
    cuts = sorted({k for s in spans for k in (s["k0"], s["k1"]) if 0 < k < nf})
    run(["ffmpeg", "-v", "error", "-y", "-i", master, "-map", "0:v", "-c", "copy", "-f", "segment", "-segment_frames",
         ",".join(map(str, cuts)), "-segment_format", "mp4", "-reset_timestamps", "1", tmp / "seg%d.mp4"])
    bounds = [0] + cuts + [nf]
    segs = {bounds[i]: tmp / f"seg{i}.mp4" for i in range(len(bounds) - 1)}
    dec = S.decoder(master, W, H)
    f = 0
    enc_parts = {}
    for s in spans:
        p = tmp / f"span{s['k0']}.mp4"
        enc = S.encoder(p, W, H, ["-video_track_timescale", tb])
        written = 0
        rep_at = {a: (b, c, n) for a, b, c, n in s["reps"]}
        skip_to = -1
        while f < s["k1"]:
            fr = S.read(dec, W, H)
            if f >= s["k0"]:
                if f in rep_at:
                    b, c, n = rep_at[f]
                    cd = S.decoder(c, W, H) if c is not None else None
                    got = 0
                    while cd is not None:
                        x = S.read(cd, W, H)
                        if x is None:
                            break
                        enc.stdin.write(x); got += 1
                    if cd is not None:
                        cd.wait()
                    assert got == n, (c, got, n)
                    written += n
                    skip_to = b
                if f >= skip_to and not any(a <= f < b for a, b, _, _ in s["reps"]):
                    enc.stdin.write(fr); written += 1
            f += 1
        enc.stdin.close(); enc.wait()
        assert written > 0, "a span with no frames left: not handled"
        if S.info(p)["extradata"] != mi["extradata"]:
            raise SystemExit(f"span {s['k0']}: SPS/PPS differ from the master's")
        assert nframes(p) == written, (p, written)
        s["file"], s["n_out"] = p, written
        enc_parts[s["k0"]] = s
    dec.kill()
    parts, nfr = [], []
    for i in range(len(bounds) - 1):
        s0, s1 = bounds[i], bounds[i + 1]
        if s0 in enc_parts:
            p, n = enc_parts[s0]["file"], enc_parts[s0]["n_out"]
        else:
            p = segs[s0]; n = nframes(p)
            assert n == s1 - s0, (p, n, s1 - s0)
        parts.append(p); nfr.append(n)
    (tmp / "concat.txt").write_text("".join(f"file '{p.resolve()}'\nduration {n / FPS:.6f}\n" for p, n in zip(parts, nfr)))
    if delta_total:
        aud = ["-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-ar", "48000"]
    else:
        aud = ["-i", master, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "copy"]
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-auto_convert", "0", "-i", tmp / "concat.txt",
         *aud, "-video_track_timescale", tb, "-movflags", "+faststart", out])
    ok = verify(master, out, name, spans, delta_total, tb)
    for x in tmp.glob("*"):
        x.unlink()
    tmp.rmdir()
    sys.exit(0 if ok else 1)


def verify(master, out, name, spans, delta_total, tb):
    fails = []
    mp, np_ = S.vpackets(master), S.vpackets(out)
    if len(np_) != len(mp) + delta_total:
        fails.append(f"frame count {len(np_)} vs master {len(mp)} + {delta_total}")
    step = int(tb) // FPS

    def shift(i):                       # master frame i (outside spans) -> out frame
        return i + sum(s["n_out"] - (s["k1"] - s["k0"]) for s in spans if s["k1"] <= i)
    inspan = lambda i: any(s["k0"] <= i < s["k1"] for s in spans)                        # noqa: E731
    inrep = lambda i: any(a <= i < b for s in spans for a, b, _, _ in s["reps"])         # noqa: E731
    npk = {p[0]: p for p in np_}
    pk_diff = []
    for p in mp:
        i = p[0] // step
        if inspan(i):
            continue
        q = npk.get(p[0] + (shift(i) - i) * step)
        if q is None or q[3:] != p[3:] or q[2] != p[2]:
            pk_diff.append(i)
    if pk_diff:
        fails.append(f"{len(pk_diff)} packets outside the spans differ: {pk_diff[:20]}")
    # decode both; out frames inside a span are kept only as thumbnails (every 6th) or for the codec-only check
    dm, dn = S.decoder(master, W, H), S.decoder(out, W, H)
    nm = len(mp)
    tw, th = 135, 240
    thumb = lambda b_: Image.frombuffer("RGB", (W, H), b_).resize((tw, th))                  # noqa: E731
    span_out = {s["k0"]: (shift(s["k0"]), shift(s["k0"]) + s["n_out"]) for s in spans}
    pairs = {}                          # out index -> master index for frames of a span outside its replacements
    for s in spans:
        o0, o1 = span_out[s["k0"]]
        for i in range(s["k0"], s["reps"][0][0]):
            pairs[o0 + i - s["k0"]] = i
        for i in range(s["reps"][-1][1], s["k1"]):
            pairs[o1 - (s["k1"] - i)] = i
    want_m = set(pairs.values())
    in_out_span = lambda o: any(o0 <= o < o1 for o0, o1 in span_out.values())                # noqa: E731
    keep_m, keep_o, befores, afters = {}, {}, [], []
    o_idx, outside_diff, codec_only = 0, [], []

    def take_out(y, o):
        if in_out_span(o):
            o0 = next(a for a, b in span_out.values() if a <= o < b)
            if (o - o0) % 6 == 0:
                afters.append(thumb(y))
            if o in pairs:
                keep_o[o] = y
    for i in range(nm):
        x = S.read(dm, W, H)
        if inspan(i):
            if any(a <= i < b and (i - a) % 6 == 0 for s in spans for a, b, _, _ in s["reps"]):
                befores.append(thumb(x))
            if i in want_m:
                keep_m[i] = x
            continue
        j = shift(i)
        y = None
        while o_idx <= j:
            y = S.read(dn, W, H)
            if o_idx != j:
                take_out(y, o_idx)
            o_idx += 1
        if x != y:
            d = np.abs(np.frombuffer(x, np.uint8).astype(np.int16) - np.frombuffer(y, np.uint8))
            outside_diff.append((i, int(d.max()), round(float(d.mean()), 2)))
    while True:
        y = S.read(dn, W, H)
        if y is None:
            break
        take_out(y, o_idx)
        o_idx += 1
    dm.kill(); dn.kill()
    if o_idx != nm + delta_total:
        fails.append(f"decoded out frames {o_idx} vs {nm + delta_total}")
    if outside_diff:
        fails.append(f"{len(outside_diff)} frames outside the spans differ: {outside_diff[:20]}")
    for o, i in sorted(pairs.items(), key=lambda t: t[1]):
        if o in keep_o and i in keep_m:
            d = np.abs(np.frombuffer(keep_m[i], np.uint8).astype(np.int16) - np.frombuffer(keep_o[o], np.uint8))
            codec_only.append((i, int(d.max()), round(float(d.mean()), 2)))
    a_ok = None
    if not delta_total:
        am, an = (run(["ffmpeg", "-v", "error", "-i", p, "-map", "0:a", "-c", "copy", "-f", "framemd5", "-"])
                  for p in (master, out))
        a_ok = hashlib.md5(am.encode()).hexdigest() == hashlib.md5(an.encode()).hexdigest()
        if not a_ok:
            fails.append("audio differs")
    # strip: before (master, every 6th frame of each replaced range) over after (out, every 6th frame of its span)
    rv = HERE.parent.parent / "reviews/r14o"; rv.mkdir(parents=True, exist_ok=True)
    cols = max(len(befores), len(afters), 1)
    sheet = Image.new("RGB", (tw * min(cols, 40), th * 2 * ((cols + 39) // 40)), (20, 20, 20))
    for r, lst in enumerate((befores, afters)):
        for k, im in enumerate(lst):
            sheet.paste(im, ((k % 40) * tw, ((k // 40) * 2 + r) * th))
    sheet.save(rv / f"{name}-strip.png")
    ok = not fails
    rep = [f"## {name}: {'PASS' if ok else 'FAIL'}", "",
           f"- master `{master.name}` ({len(mp)} frames) > `{out.name}` ({len(np_)} frames, change {delta_total:+d})",
           "- replaced (master frames): " + "; ".join(
               (f"[{a}, {b}) by `{c.name}` ({n} f)" if c is not None else f"[{a}, {b}) DELETED") for s in spans for a, b, c, n in s["reps"]),
           "- re-encoded GOP spans (master frames): " + ", ".join(f"[{s['k0']}, {s['k1']}) > {s['n_out']} f" for s in spans),
           f"- master frames outside the spans that differ from their (shifted) frame: **{len(outside_diff)}**",
           f"- video packets outside the spans not bit-identical (pts shifted by the length change): **{len(pk_diff)}**",
           f"- frames inside a span but outside the replacement (codec only, max/mean): {len(codec_only)}"
           + (f" {codec_only[:8]}" if codec_only else ""),
           f"- audio packets equal to the master: **{a_ok}**" if a_ok is not None else "- audio: re-encoded from the cut mix (--wav)",
           f"- strip: `reviews/r14o/{name}-strip.png` (top row: master, every 6th frame of each replaced range; "
           "bottom row: the result, every 6th frame of each span)"]
    rep += [f"- FAIL: {x}" for x in fails]
    log = HERE / "SPLICE-r14o.md"
    with open(log, "a") as fh:
        fh.write("\n".join(rep) + "\n\n")
    print("\n".join(rep))
    return ok


if __name__ == "__main__":
    main()
