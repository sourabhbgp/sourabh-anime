#!/usr/bin/env python3
"""Shot splice: replace ONE shot of a master MP4 and prove nothing else changed (BUILD-R14-TROLLEY-BRIEF.md, 2026-12-08).

Rule (Sourabh, 2026-12-08): the last approved render is the MASTER. A fix replaces only that shot's frames; every other
frame stays byte-identical; this tool proves it.

  splice:  .venv-parler/bin/python projects/reel14-darwaza/video/shot_splice.py <master.mp4> <a> <b> <frames_dir> <out.mp4>
                [--name NAME] [--fallback]
           frames_dir holds fNNNN.png for every master frame in [a, b) (render them with the build, e.g. r14/render_r14.py)
  verify:  ... shot_splice.py --verify <master.mp4> <a> <b> <out.mp4> [--name NAME]

GOP path (default): the master's keyframes (ffprobe) widen [a, b) to whole GOPs [k0, k1). Only [k0, k1) is re-encoded
(the master's x264 settings, crf 16 preset slow yuv420p; frames of the span outside [a, b) come from the decoded master);
the master's packets outside the span are stream-copied (segment muxer + concat demuxer), audio stream-copied from the
master. If the SPS/PPS differ or the result does not verify, it falls back to decode all, replace, encode once (and says
so). --fallback forces that path.

Verify: decodes master and new frame by frame (every frame outside [a, b) must be pixel-identical; every frame that
differs is listed), compares video packets (outside [k0, k1) bit-identical, by pts) and the audio packets (md5 of the
stream and of every packet with its timestamp). Writes <out dir>/SPLICE-<name>.md and the strip
reviews/<out dir name>/<name>-strip.png (before | after, every 4th frame of [a, b), 240 px). Exit 1 on any failure.
"""
import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
PRJ = HERE.parent
FPS = 30
X264 = ["-c:v", "libx264", "-crf", "16", "-preset", "slow", "-pix_fmt", "yuv420p"]   # build_r13.py main()


def run(cmd, **kw):
    return subprocess.run([str(c) for c in cmd], check=True, capture_output=True, text=True, **kw).stdout


def info(path):
    s = json.loads(run(["ffprobe", "-v", "error", "-show_streams", "-show_data", "-of", "json", path]))["streams"]
    v = next(x for x in s if x["codec_type"] == "video")
    return dict(w=int(v["width"]), h=int(v["height"]), tb=v["time_base"], nf=int(v.get("nb_frames", 0)),
                extradata=v.get("extradata", ""), has_audio=any(x["codec_type"] == "audio" for x in s))


def vpackets(path):
    """video packets in decode order: (pts, dts, key, size, md5)"""
    out = run(["ffmpeg", "-v", "error", "-i", path, "-map", "0:v", "-c", "copy", "-f", "framemd5", "-"])
    pk = []
    for ln in out.splitlines():
        if ln.startswith("#") or not ln.strip():
            continue
        _, dts, pts, dur, size, md5 = [x.strip() for x in ln.split(",")[:6]]
        pk.append((int(pts), int(dts), int(size), md5))
    flags = run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "packet=flags", "-of", "csv=p=0",
                 path]).split()
    return [(p, d, "K" in f, s, m) for (p, d, s, m), f in zip(pk, flags)]


def keyframes(pk):
    order = sorted(p[0] for p in pk)
    disp = {pts: i for i, pts in enumerate(order)}
    keys = sorted(disp[p[0]] for p in pk if p[2])
    closed = all(disp[p[0]] == i for i, p in enumerate(pk) if p[2])       # IDR decoded exactly at its display index
    return keys, disp, closed


def decoder(path, w, h):
    return subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(path), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                            stdout=subprocess.PIPE)


def read(dec, w, h):
    b = dec.stdout.read(w * h * 3)
    return None if len(b) < w * h * 3 else b


def png(frames_dir, f, w, h):
    im = Image.open(Path(frames_dir) / f"f{f:04d}.png").convert("RGB")
    if im.size != (w, h):
        raise SystemExit(f"f{f:04d}.png is {im.size}, master is {(w, h)}")
    return im.tobytes()


def encoder(dst, w, h, extra=()):
    return subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}",
                             "-r", str(FPS), "-i", "-", *extra, *X264, str(dst)], stdin=subprocess.PIPE)


# ---------------- splice ----------------
def splice_gop(master, a, b, frames_dir, out, tmp, mi, pk):
    keys, disp, closed = keyframes(pk)
    nf = len(pk)
    if not closed:
        return None, "master keyframes are not closed-GOP IDRs"
    k0 = max(k for k in keys if k <= a)
    k1 = min([k for k in keys if k >= b] + [nf])
    # the master's packets before / after the span, stream copied
    segs = []
    cuts = [k for k in (k0, k1) if 0 < k < nf]
    if cuts:
        run(["ffmpeg", "-v", "error", "-y", "-i", master, "-map", "0:v", "-c", "copy", "-f", "segment",
             "-segment_frames", ",".join(map(str, cuts)), "-segment_format", "mp4", "-reset_timestamps", "1",
             tmp / "seg%d.mp4"])
        segs = sorted(tmp.glob("seg*.mp4"), key=lambda p: int(p.stem[3:]))
    # the span, re-encoded: [a, b) from frames_dir, the rest of the GOPs from the decoded master
    span = tmp / "span.mp4"
    dec = decoder(master, mi["w"], mi["h"])
    enc = encoder(span, mi["w"], mi["h"], ["-video_track_timescale", mi["tb"].split("/")[1]])
    for f in range(k1):
        fr = read(dec, mi["w"], mi["h"])
        if f >= k0:
            enc.stdin.write(png(frames_dir, f, mi["w"], mi["h"]) if a <= f < b else fr)
    dec.kill(); enc.stdin.close(); enc.wait()
    si = info(span)
    if si["extradata"] != mi["extradata"]:
        return None, "the span's SPS/PPS (avcC) differ from the master's"
    parts = ([segs[0]] if k0 > 0 else []) + [span] + ([segs[-1]] if k1 < nf else [])
    lst = tmp / "concat.txt"
    lst.write_text("".join(f"file '{p.resolve()}'\n" for p in parts))
    aud = ["-i", master, "-map", "1:a", "-c:a", "copy"] if mi["has_audio"] else []
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-auto_convert", "0", "-i", lst, *aud, "-map", "0:v", "-c:v", "copy",
         "-video_track_timescale", mi["tb"].split("/")[1], "-movflags", "+faststart", out])
    return (k0, k1), None


def splice_full(master, a, b, frames_dir, out, mi):
    nf = mi["nf"]
    dec = decoder(master, mi["w"], mi["h"])
    aud = ["-i", str(master), "-map", "0:v", "-map", "1:a", "-c:a", "copy"] if mi["has_audio"] else []
    enc = encoder(out, mi["w"], mi["h"], aud + ["-video_track_timescale", mi["tb"].split("/")[1]])
    f = 0
    while True:
        fr = read(dec, mi["w"], mi["h"])
        if fr is None:
            break
        enc.stdin.write(png(frames_dir, f, mi["w"], mi["h"]) if a <= f < b else fr)
        f += 1
    enc.stdin.close(); enc.wait()
    return (0, nf)


# ---------------- verify ----------------
def apackets(path):
    return [ln for ln in run(["ffmpeg", "-v", "error", "-i", path, "-map", "0:a", "-c", "copy", "-f", "framemd5", "-"])
            .splitlines() if ln and not ln.startswith("#")]


def verify(master, a, b, out, name, path_note=""):
    mi, ni = info(master), info(out)
    mp, np_ = vpackets(master), vpackets(out)
    keys, _, _ = keyframes(mp)
    nf = len(mp)
    k0 = max(k for k in keys if k <= a)
    k1 = min([k for k in keys if k >= b] + [nf])
    fails = []
    if (ni["w"], ni["h"], len(np_)) != (mi["w"], mi["h"], nf):
        fails.append(f"size/frames differ: master {mi['w']}x{mi['h']} {nf} f, new {ni['w']}x{ni['h']} {len(np_)} f")
    # packets: outside the span, identical bytes at the same pts
    step = int(mi["tb"].split("/")[1]) // FPS
    mpk = {p[0]: p for p in mp}
    npk = {p[0]: p for p in np_}
    pk_diff = [p // step for p in sorted(mpk) if not (k0 <= p // step < k1) and
               (p not in npk or npk[p][3:] != mpk[p][3:])]
    if pk_diff:
        fails.append(f"{len(pk_diff)} video packets outside [{k0}, {k1}) differ: {pk_diff[:20]}")
    # pixels, frame by frame
    w, h = mi["w"], mi["h"]
    dm, dn = decoder(master, w, h), decoder(out, w, h)
    diff, out_diff, margin = [], [], {}
    f = 0
    while True:
        x, y = read(dm, w, h), read(dn, w, h)
        if x is None or y is None:
            if (x is None) != (y is None):
                fails.append(f"decoded frame counts differ at {f}")
            break
        if x != y:
            d = np.abs(np.frombuffer(x, np.uint8).astype(np.int16) - np.frombuffer(y, np.uint8))
            diff.append(f)
            if not (a <= f < b):
                out_diff.append(f)
                margin[f] = (int(d.max()), float(d.mean()))
        f += 1
    if out_diff:
        fails.append(f"{len(out_diff)} frames outside [{a}, {b}) differ: {out_diff[:40]}")
    # audio
    if mi["has_audio"]:
        ma, na = apackets(master), apackets(out)
        h_m = hashlib.md5("\n".join(ma).encode()).hexdigest()
        h_n = hashlib.md5("\n".join(na).encode()).hexdigest()
        s_m = run(["ffmpeg", "-v", "error", "-i", master, "-map", "0:a", "-c", "copy", "-f", "md5", "-"]).strip()
        s_n = run(["ffmpeg", "-v", "error", "-i", out, "-map", "0:a", "-c", "copy", "-f", "md5", "-"]).strip()
        audio_ok = h_m == h_n and s_m == s_n
        if not audio_ok:
            fails.append("audio stream differs from the master")
    else:
        s_m = s_n = h_m = h_n = "no audio"
        audio_ok = True
    ok = not fails
    strip_p = strip(master, out, a, b, name, w, h)
    rep = out.parent / f"SPLICE-{name}.md"
    rng = lambda fs: ", ".join(f"{s}-{e}" if s != e else f"{s}" for s, e in runs(fs)) or "none"   # noqa: E731
    rep.write_text(f"""# Splice {name}: {'PASS' if ok else 'FAIL'}

- master `{master}` ({nf} frames), new `{out}`
- replaced frames [{a}, {b}) ({b - a} frames, {a / FPS:.2f}-{b / FPS:.2f} s); re-encoded GOP span [{k0}, {k1}){path_note}
- frames that differ from the master: {len(diff)} ({rng(diff)})
- frames that differ OUTSIDE [{a}, {b}): **{len(out_diff)}** {('(' + rng(out_diff) + '; max/mean abs: ' + json.dumps(dict(list(margin.items())[:20])) + ')') if out_diff else ''}
- video packets outside [{k0}, {k1}) not bit-identical: **{len(pk_diff)}**
- audio: stream md5 master `{s_m}` new `{s_n}`; packet list (pts, size, md5) md5 master `{h_m}` new `{h_n}`: **{'equal' if audio_ok else 'DIFFERENT'}**
- strip (before top, after bottom, every 4th frame of the range, the cut frames either side marked): `{strip_p}`
{chr(10).join('- FAIL: ' + x for x in fails)}
""")
    print(rep.read_text())
    return ok


def runs(fs):
    out = []
    for f in fs:
        if out and f == out[-1][1] + 1:
            out[-1][1] = f
        else:
            out.append([f, f])
    return out


def strip(master, out, a, b, name, w, h):
    st = max(4, -(-(b - a) // 40))          # at most ~40 picks: ffmpeg's select parser fails past ~100 terms (r14c)
    picks = [a - 1] + list(range(a, b, st)) + ([b - 1] if (b - 1 - a) % st else []) + [b]
    nf = min(info(master)["nf"] or 10 ** 9, info(out)["nf"] or 10 ** 9)
    picks = [f for f in picks if 0 <= f < nf]           # r14h: a range that ends at the last frame has no "after" frame
    tw, th = 240, round(240 * h / w)
    rows = []
    for src in (master, out):
        sel = "+".join(f"eq(n\\,{f})" for f in picks)
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(src), "-vf", f"select='{sel}',scale={tw}:{th}",
                              "-vsync", "0", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
        rows.append(np.frombuffer(raw, np.uint8).reshape(-1, th, tw, 3))
    gap = 6
    sheet = Image.new("RGB", (len(picks) * (tw + gap), 2 * (th + 22)), (20, 20, 20))
    d = ImageDraw.Draw(sheet)
    for r, fr in enumerate(rows):
        for i, f in enumerate(picks):
            x, y = i * (tw + gap), r * (th + 22)
            sheet.paste(Image.fromarray(fr[i]), (x, y + 20))
            ctx = not (a <= f < b)
            d.text((x + 4, y + 4), f"{'before' if r == 0 else 'after'} f{f}{' (cut)' if ctx else ''}",
                   fill=(255, 200, 80) if ctx else (230, 230, 230))
    dst = PRJ / "reviews" / out.parent.name / f"{name}-strip.png"
    dst.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(dst)
    return dst


def main():
    args = sys.argv[1:]
    name = args[args.index("--name") + 1] if "--name" in args else None
    pos = [x for i, x in enumerate(args) if not x.startswith("--") and (i == 0 or args[i - 1] != "--name")]
    if "--verify" in args:
        master, a, b, out = Path(pos[0]), int(pos[1]), int(pos[2]), Path(pos[3])
        sys.exit(0 if verify(master, a, b, out, name or out.stem) else 1)
    master, a, b, frames_dir, out = Path(pos[0]), int(pos[1]), int(pos[2]), Path(pos[3]), Path(pos[4])
    name = name or out.stem
    if out.exists():
        raise SystemExit(f"{out} exists: new name per render")
    missing = [f for f in range(a, b) if not (frames_dir / f"f{f:04d}.png").exists()]
    if missing:
        raise SystemExit(f"missing replacement frames: {missing[:10]}")
    mi = info(master)
    tmp = out.parent / "work" / f"splice-{name}"
    shutil.rmtree(tmp, ignore_errors=True); tmp.mkdir(parents=True)
    note = ""
    if "--fallback" not in args:
        span, why = splice_gop(master, a, b, frames_dir, out, tmp, mi, vpackets(master))
        if span and verify(master, a, b, out, name, " (GOP splice: packets outside the span stream-copied)"):
            print(out); return
        why = why or "the GOP splice did not verify"
        print(f"GOP splice failed ({why}): falling back to decode all, replace, encode once", flush=True)
        out.unlink(missing_ok=True)
        note = f" (FALLBACK, full re-encode: {why}; frames outside [a, b) re-encoded, so they will not be identical)"
    splice_full(master, a, b, frames_dir, out, mi)
    ok = verify(master, a, b, out, name, note or " (full re-encode, --fallback)")
    print(out)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
