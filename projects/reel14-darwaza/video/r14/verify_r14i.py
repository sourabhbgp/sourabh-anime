#!/usr/bin/env python3
"""Verify r14i against r14h (CUT-R14I-BRIEF.md) and draw the cut strip.

Picture: every new frame maps to one r14h frame (KEEP). In the stream-copied ranges the video packets must be
bit-identical and the decoded frames pixel-identical; from scene 5 on (r14h f1581 = new f1102) that proves everything
after the opening is r14h shifted by 479 frames. Re-encoded frames: mean abs difference to their r14h frame (codec only,
or codec + the push-match zoom on the ramp frames).
Sound: decoded AAC of r14i vs r14h outside [13.0, 38.533] new (before identical clock, after shifted 479 frames).
Strip: reviews/r14/r14i-cuts.png, one row per new cut, every frame from 6 before to 12 after.
Run (from projects/reel14-darwaza): ../../.venv-parler/bin/python video/r14/verify_r14i.py
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
PRJ = HERE.parent.parent
sys.path.insert(0, str(HERE.parent)); sys.path.insert(0, str(HERE))
import shot_splice as S  # noqa: E402
from cut_r14i import KEEP, MASTER, OUT, RAMPS, REMOVED, W, H  # noqa: E402

FPS, SR = 30, 48000
COPIED = [(0, 396), (881, 1235), (1581, 10 ** 9)]
P0, P1 = 13.0, 1102 / FPS + 1.8


def run(cmd):
    return subprocess.run([str(c) for c in cmd], check=True, capture_output=True, text=True).stdout


def old_of_new():
    m = []
    for a, b in KEEP:
        b = b if b is not None else S.info(MASTER)["nf"] or 5059
        m += list(range(a, b))
    return m


def picture():
    mp, np_ = S.vpackets(MASTER), S.vpackets(OUT)
    nf_m, nf_n = len(mp), len(np_)
    om = old_of_new()[:nf_n]
    fails = []
    if nf_n != nf_m - REMOVED:
        fails.append(f"frame count {nf_n}, expected {nf_m - REMOVED}")
    step = int(S.info(MASTER)["tb"].split("/")[1]) // FPS
    mpk = {p[0] // step: p[3:] for p in mp}
    npk = {p[0] // step: p[3:] for p in np_}
    copied_new = [n for n, o in enumerate(om) if any(a <= o < b for a, b in COPIED)]
    pk_bad = [n for n in copied_new if npk.get(n) != mpk.get(om[n])]
    if pk_bad:
        fails.append(f"{len(pk_bad)} stream-copied packets differ: {pk_bad[:20]}")
    # decoded: master frames kept in a dict only when needed (sequential, both streams move forward)
    dm, dn = S.decoder(MASTER, W, H), S.decoder(OUT, W, H)
    f_m, cur = -1, None
    bad, reenc = [], {}
    ramp = {f for r in RAMPS for f in range(r["k0"], r["last"] + 1)}
    for n, o in enumerate(om):
        y = S.read(dn, W, H)
        while f_m < o:
            cur = S.read(dm, W, H); f_m += 1
        if y is None:
            fails.append(f"new file ends early at {n}"); break
        if any(a <= o < b for a, b in COPIED):
            if y != cur:
                bad.append(n)
        else:
            d = float(np.abs(np.frombuffer(y, np.uint8).astype(np.int16) - np.frombuffer(cur, np.uint8)).mean())
            reenc[n] = (o, round(d, 2), o in ramp)
    if S.read(dn, W, H) is not None:
        fails.append("the new file has extra frames")
    dm.kill(); dn.kill()
    if bad:
        fails.append(f"{len(bad)} decoded frames differ in the copied ranges: {bad[:20]}")
    codec = [d for o, d, r in reenc.values() if not r]
    zoomed = [d for o, d, r in reenc.values() if r]
    return dict(frames_master=nf_m, frames_new=nf_n, copied_frames_compared=len(copied_new),
                copied_packets_not_identical=len(pk_bad), copied_decoded_differ=len(bad),
                after_opening_frames=len([n for n in copied_new if om[n] >= 1581]),
                reencoded_frames=len(reenc), reencoded_mean_abs_codec=[round(float(np.mean(codec)), 2), round(float(np.max(codec)), 2)],
                ramp_frames_mean_abs_vs_unzoomed=[round(float(np.mean(zoomed)), 2), round(float(np.max(zoomed)), 2)],
                dur_new=float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", OUT]).strip()),
                fails=fails)


def dec_audio(p):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-map", "0:a", "-f", "f32le", "-ac", "2", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).astype(np.float64)


def audio():
    a, b = dec_audio(MASTER), dec_audio(OUT)
    sh = REMOVED * SR // FPS
    def rel(x, y):
        e = float(np.sqrt(np.mean((x - y) ** 2)))
        return "identical" if e == 0 else round(float(20 * np.log10(e / np.sqrt(np.mean(y ** 2)))), 1)
    pre = rel(b[SR:int((P0 - 1) * SR)], a[SR:int((P0 - 1) * SR)])
    j = int((P1 + 1) * SR); n = min(len(a) - sh, len(b)) - SR
    post = rel(b[j:n], a[j + sh:n + sh])
    return dict(aac_before_vs_r14h_db=pre, aac_after_vs_r14h_shifted_db=post, n_master=len(a), n_new=len(b))


def lufs(p):
    r = subprocess.run(["ffmpeg", "-nostats", "-i", str(p), "-map", "0:a", "-af", "ebur128=peak=true", "-f", "null",
                        "-"], capture_output=True, text=True).stderr
    t = r[r.rfind("Summary:"):]
    return dict(lufs=float(t.split("I:")[1].split("LUFS")[0]), true_peak_dbtp=float(t.split("Peak:")[1].split("dBFS")[0]),
                lra=float(t.split("LRA:")[1].split("LU")[0]))


CUTS = [(500, "R1 shoes: legs standing > step"), (525, "R2 shoes step > S3 03b her tease"),
        (879, "R3 S3 wet close-up > S4 jet"), (909, "R4 jet > airport"), (1078, "R5 chair hold > hand lowers, flare")]


def strip():
    tw, th = 135, 240
    picks = sorted({f for c, _ in CUTS for f in range(c - 6, c + 13)})
    sel = "+".join(f"eq(n\\,{f})" for f in picks)
    frames = {}
    for chunk in [picks[i:i + 60] for i in range(0, len(picks), 60)]:
        sel = "+".join(f"eq(n\\,{f})" for f in chunk)
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(OUT), "-vf", f"select='{sel}',scale={tw}:{th}",
                              "-vsync", "0", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
        for f, x in zip(chunk, np.frombuffer(raw, np.uint8).reshape(-1, th, tw, 3)):
            frames[f] = x
    om = old_of_new()
    gap, lab = 3, 30
    sheet = Image.new("RGB", (19 * (tw + gap), len(CUTS) * (th + lab)), (20, 20, 20))
    d = ImageDraw.Draw(sheet)
    for r, (c, name) in enumerate(CUTS):
        y = r * (th + lab)
        d.text((4, y + 2), f"{name}  (new f{c} = {c / FPS:.2f} s)", fill=(255, 220, 90))
        for i, f in enumerate(range(c - 6, c + 13)):
            x = i * (tw + gap)
            sheet.paste(Image.fromarray(frames[f]), (x, y + lab))
            d.text((x + 3, y + lab + 3), f"{f}<{om[f]}", fill=(255, 90, 90) if f == c else (240, 240, 240))
    dst = PRJ / "reviews/r14/r14i-cuts.png"
    sheet.save(dst)
    return dst


def main():
    v = picture(); print(json.dumps(v, indent=1), flush=True)
    a = audio(); lu = lufs(OUT); lm = lufs(MASTER)
    st = strip()
    snd = json.load(open(PRJ / "sound/r14/reel-r14i.json"))
    push = json.load(open(HERE / "r14i-push.json"))["push"]
    ok = not v["fails"] and snd["pcm_proof"]["max_abs_diff_before_int24"] == 0 \
        and snd["pcm_proof"]["max_abs_diff_after_shifted_int24"] == 0
    rep = HERE / "SPLICE-r14i-cut.md"
    rep.write_text(f"""# Cut r14i: the opening trimmed by {REMOVED} frames: {'PASS' if ok else 'FAIL'}

- master `video/r14/darwaza-r14h.mp4` ({v['frames_master']} frames), new `video/r14/darwaza-r14i.mp4` ({v['frames_new']} frames, {v['dur_new']:.3f} s)
- kept r14h frames: {', '.join(f'[{a}, {b if b else "end"})' for a, b in KEEP)}
- picture, stream-copied ranges (r14h [0, 396), [881, 1235), [1581, end)): {v['copied_frames_compared']} frames, of them
  {v['after_opening_frames']} from scene 5 to the end. Video packets not bit-identical: **{v['copied_packets_not_identical']}**;
  decoded frames that differ: **{v['copied_decoded_differ']}**. Everything after the opening is r14h shifted by {REMOVED} frames.
- re-encoded frames: {v['reencoded_frames']} (shoes, jet, airport, chair GOPs). Codec only, mean / max of per-frame mean abs
  difference to the r14h frame: {v['reencoded_mean_abs_codec']}. Push-match ramp frames (zoomed on purpose):
  {v['ramp_frames_mean_abs_vs_unzoomed']}.
- push match: shoes extra zoom {push['shoes']['extra_zoom_pct']} % over f{push['shoes']['ramp_frames'][0]}-{push['shoes']['ramp_frames'][1]} about
  {push['shoes']['centre_px']} px, residual at the cut: scale {push['shoes']['residual_scale_after']}, shift {push['shoes']['residual_shift_px']} px
  (measured across a drawing change); chair extra zoom {push['chair']['extra_zoom_pct']} % over f{push['chair']['ramp_frames'][0]}-{push['chair']['ramp_frames'][1]}
  about {push['chair']['centre_px']} px, residual scale {push['chair']['residual_scale_after']}, shift {push['chair']['residual_shift_px']} px.
- sound `sound/r14/reel-r14i.wav` (`sound/r14/mix_r14i.py`, `reel-r14i.json`): PCM proof (24-bit ints) before 13.0 s
  max abs diff **{snd['pcm_proof']['max_abs_diff_before_int24']}**, after {snd['copied_new_s'][1]} s vs r14h shifted by {REMOVED} frames
  **{snd['pcm_proof']['max_abs_diff_after_shifted_int24']}**; voice after the opening identical shifted: {snd['pcm_proof']['voice_after_identical_shifted']}.
  Chain reproduces r14h: {snd['chain_old_vs_r14h_db']} dB; seams {snd['seam_db']} dB.
- AAC (256k): decoded r14i vs decoded r14h, before 12 s: {a['aac_before_vs_r14h_db']}; after {P1 + 1:.1f} s (shifted):
  {a['aac_after_vs_r14h_shifted_db']} dB (codec noise; frames re-aligned by the cut).
- loudness: mp4 {lu['lufs']} LUFS, true peak {lu['true_peak_dbtp']} dBTP, LRA {lu['lra']} LU (r14h mp4 {lm['lufs']} / {lm['true_peak_dbtp']})
- strip: `{st.relative_to(PRJ)}` (one row per new cut, 6 frames before to 12 after; label new<r14h frame)
{chr(10).join('- FAIL: ' + x for x in v['fails'])}
""")
    print(rep.read_text())
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
