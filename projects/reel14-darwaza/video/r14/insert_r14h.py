"""Reel 14 Darwaza r14h (BUILD-R14H-FINAL-BRIEF.md 1c): INSERT scene 8's new shoe beat (render_r14h_s8.py, 234 frames)
in place of the old beat [2578, 2677) (99 frames) of the master darwaza-r14h-c.mp4: +135 frames (+4.5 s).

Picture: 2578 and 2677 are closed-GOP IDRs of the master, so its packets [0, 2578) and [2677, end) are stream-copied;
only the 234 new frames are encoded (x264 as build_r13 / shot_splice, SPS/PPS must equal the master's). Sound:
sound/r14/reel-r14h.wav (mix_r14h.py, the 4.5 s gap), AAC 256k 48 kHz as build_r13.py.
Verify: new packets f < 2578 = master f, f >= 2812 = master f - 135 (bit-identical, by pts); decoded frames the same;
the 234 new frames vs their PNGs (codec only). Writes SPLICE-r14h-s8-insert.md + reviews/r14/r14h-s8-insert-strip.png.
Run (repo root): .venv-parler/bin/python projects/reel14-darwaza/video/r14/insert_r14h.py <frames_dir> <out.mp4>
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
PRJ = HERE.parent.parent
sys.path.insert(0, str(HERE.parent))
import shot_splice as S  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402

FPS = 30
MASTER = HERE / "darwaza-r14h-c.mp4"
WAV = PRJ / "sound/r14/reel-r14h.wav"
A, B, NB = 2578, 2677, 234
D = NB - (B - A)                                       # +135
frames_dir, OUT = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
TMP = HERE / "work" / "insert-r14h"


def run(cmd):
    return subprocess.run([str(c) for c in cmd], check=True, capture_output=True, text=True).stdout


def build():
    if OUT.exists():
        raise SystemExit(f"{OUT} exists: new name per render")
    TMP.mkdir(parents=True, exist_ok=True)
    for f in TMP.glob("*"):
        f.unlink()
    mi = S.info(MASTER)
    pk = S.vpackets(MASTER)
    keys, _, closed = S.keyframes(pk)
    assert closed and A in keys and B in keys, "insert edges must be closed-GOP keyframes"
    run(["ffmpeg", "-v", "error", "-y", "-i", MASTER, "-map", "0:v", "-c", "copy", "-f", "segment", "-segment_frames",
         f"{A},{B}", "-segment_format", "mp4", "-reset_timestamps", "1", TMP / "seg%d.mp4"])
    span = TMP / "beat.mp4"
    enc = S.encoder(span, mi["w"], mi["h"], ["-video_track_timescale", mi["tb"].split("/")[1]])
    for f in range(A, A + NB):
        enc.stdin.write(S.png(frames_dir, f, mi["w"], mi["h"]))
    enc.stdin.close(); enc.wait()
    if S.info(span)["extradata"] != mi["extradata"]:
        raise SystemExit("the beat's SPS/PPS (avcC) differ from the master's")
    (TMP / "concat.txt").write_text("".join(f"file '{p.resolve()}'\n" for p in (TMP / "seg0.mp4", span, TMP / "seg2.mp4")))
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-auto_convert", "0", "-i", TMP / "concat.txt",
         "-i", WAV, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-ar", "48000",
         "-video_track_timescale", mi["tb"].split("/")[1], "-movflags", "+faststart", OUT])


def verify():
    mi = S.info(MASTER)
    mp, np_ = S.vpackets(MASTER), S.vpackets(OUT)
    fails = []
    if len(np_) != len(mp) + D:
        fails.append(f"frame count {len(np_)}, expected {len(mp) + D}")
    step = int(mi["tb"].split("/")[1]) // FPS
    mpk = {p[0] // step: p[3:] for p in mp}
    npk = {p[0] // step: p[3:] for p in np_}
    outside = [f for f in range(len(np_)) if f < A or f >= A + NB]
    pk_bad = [f for f in outside if npk.get(f) != mpk.get(f if f < A else f - D)]
    if pk_bad:
        fails.append(f"{len(pk_bad)} video packets outside the beat not bit-identical: {pk_bad[:20]}")
    w, h = mi["w"], mi["h"]
    dm, dn = S.decoder(MASTER, w, h), S.decoder(OUT, w, h)
    bad, codec, f = [], [], 0
    while True:
        y = S.read(dn, w, h)
        if y is None:
            break
        if A <= f < A + NB:
            ref = np.frombuffer(S.png(frames_dir, f, w, h), np.uint8).astype(np.int16)
            codec.append(float(np.abs(np.frombuffer(y, np.uint8).astype(np.int16) - ref).mean()))
            if f == A + NB - 1:
                for _ in range(B - A):                    # skip the master's old beat
                    S.read(dm, w, h)
        else:
            x = S.read(dm, w, h)
            if x != y:
                bad.append(f)
        f += 1
    if bad:
        fails.append(f"{len(bad)} decoded frames outside the beat differ: {bad[:20]}")
    dur = float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", OUT]).strip())
    r = subprocess.run(["ffmpeg", "-nostats", "-i", str(OUT), "-map", "0:a", "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    tl = r[r.rfind("Summary:"):]
    lufs = float(tl.split("I:")[1].split("LUFS")[0]); tp = float(tl.split("Peak:")[1].split("dBFS")[0])
    lra = float(tl.split("LRA:")[1].split("LU")[0])
    return dict(frames_master=len(mp), frames_new=len(np_), packets_outside_not_identical=len(pk_bad),
                decoded_outside_compared=f - NB, decoded_outside_differ=len(bad),
                beat_codec_mean_abs=dict(mean=round(float(np.mean(codec)), 3), max=round(float(np.max(codec)), 3)),
                dur_new=dur, lufs=lufs, true_peak_dbtp=tp, lra=lra, fails=fails)


def strip():
    picks = [A - 2, A - 1] + list(range(A, A + NB, 9)) + [A + NB - 1, A + NB, A + NB + 1]
    tw, th = 180, 320
    sel = "+".join(f"eq(n\\,{f})" for f in picks)
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(OUT), "-vf", f"select='{sel}',scale={tw}:{th}", "-vsync", "0",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(-1, th, tw, 3)
    sheet = Image.new("RGB", (len(picks) * (tw + 4), th + 22), (20, 20, 20)); d = ImageDraw.Draw(sheet)
    for i, f in enumerate(picks):
        sheet.paste(Image.fromarray(fr[i]), (i * (tw + 4), 20))
        new = A <= f < A + NB
        d.text((i * (tw + 4) + 3, 4), f"f{f} {'j' + str(f - A) if new else '(old)'}", fill=(230, 230, 230) if new else (255, 200, 80))
    dst = PRJ / "reviews/r14/r14h-s8-insert-strip.png"
    sheet.save(dst)
    return dst


if __name__ == "__main__":
    build()
    v = verify()
    st = strip()
    ok = not v["fails"]
    md = [f"# Insert r14h-s8 (scene 8 shoe beat): {'PASS' if ok else 'FAIL'}", "",
          f"- master `{MASTER.relative_to(PRJ)}` ({v['frames_master']} frames), new `{OUT.relative_to(PRJ)}` "
          f"({v['frames_new']} frames, {v['dur_new']:.3f} s)",
          f"- old beat [{A}, {B}) (99 f) replaced by the new beat [{A}, {A + NB}) (234 f, render_r14h_s8.py): +{D} frames, "
          f"everything after shifted +{D / FPS:.1f} s; packets [0, {A}) and [{B}, end) stream-copied",
          f"- video packets outside the beat not bit-identical (new f vs master f or f - {D}): **{v['packets_outside_not_identical']}**",
          f"- decoded frames outside the beat compared {v['decoded_outside_compared']}, differing: **{v['decoded_outside_differ']}**",
          f"- the beat vs its PNGs (x264 crf 16): mean abs {v['beat_codec_mean_abs']['mean']}, worst frame {v['beat_codec_mean_abs']['max']}",
          f"- sound: `sound/r14/reel-r14h.wav` (mix_r14h.py, reel-r14h.json) AAC 256k; mp4 {v['lufs']} LUFS, true peak "
          f"{v['true_peak_dbtp']} dBTP, LRA {v['lra']} LU",
          f"- strip: `reviews/r14/{st.name}`"] + [f"- FAIL: {x}" for x in v["fails"]]
    (HERE / "SPLICE-r14h-s8-insert.md").write_text("\n".join(md) + "\n")
    json.dump(v, open(HERE / "work" / "insert-r14h.json", "w"), indent=1)
    print("\n".join(md))
    sys.exit(0 if ok else 1)
