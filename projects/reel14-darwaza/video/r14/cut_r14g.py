#!/usr/bin/env python3
"""Reel 14 Darwaza r14g (BUILD-R14G-CUT-BRIEF.md): CUT shot s10-6 (S10-06a-n / S10-06-i1..i3 / S10-06b-n / S10-06c-n:
Mummy from behind in the open door, arms out to the empty lane). His note 2026-12-09 00:01: "this shot is not needed".

Picture: master r14f frames [3720, 3777) (124.00-125.90 s, 57 frames) removed. Both edges are IDR keyframes of the master
(closed GOPs), so nothing is re-encoded: the master's packets [0, 3720) and [3777, 4981) are stream-copied and joined.
Sound: the same 57 frames (91200 samples) leave reel-r14f.wav. The audio join sits AJ s after the picture cut (inside
the open-air bed, after the bolt and the first of the door swing, before the next chime strike on either side) with
one XF equal-power crossfade; outside [J, J + XF) the samples are the master's, shifted by the cut after it (proved).
AAC 256k 48 kHz as build_r13.py.

Run (from projects/reel14-darwaza): ../../.venv-voice/bin/python video/r14/cut_r14g.py --sound   (the WAV + PCM proof)
                                    ../../.venv-parler/bin/python video/r14/cut_r14g.py           (picture, mux, verify)
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
PRJ = HERE.parent.parent
SOUND_ONLY = "--sound" in sys.argv          # stage 1 in .venv-voice (soundfile); stage 2 in .venv-parler (PIL)
if SOUND_ONLY:
    import soundfile as sf
else:
    sys.path.insert(0, str(HERE.parent))
    import shot_splice as S  # noqa: E402
    from PIL import Image, ImageDraw

FPS, SR = 30, 48000
MASTER = HERE / "darwaza-r14f.mp4"
WAV_M = PRJ / "sound/r14/reel-r14f.wav"
OUT = HERE / "darwaza-r14g.mp4"
WAV_N = PRJ / "sound/r14/reel-r14g.wav"
A, B = 3720, 3777                       # cut frames [A, B): shot s10-6
L = (B - A) * SR // FPS                 # 91200 samples
XF = int(0.060 * SR)                    # one 60 ms equal-power crossfade (beds + bell tails + score)
SEARCH = (124.05, 124.14)               # audio join centre: after the bolt (123.78) and the swing onset (124.02),
                                        # before the dong 124.185; its partner 125.95-126.04 is before the ding 126.155
TMP = HERE / "work" / "cut-r14g"


def run(cmd):
    return subprocess.run([str(c) for c in cmd], check=True, capture_output=True, text=True).stdout


def spec(x, i):
    w = x[i - 1024:i + 1024].mean(1) * np.hanning(2048)
    return np.log10(np.abs(np.fft.rfft(w)) + 1e-7)


def sound():
    m, sr = sf.read(WAV_M, dtype="float64", always_2d=True)
    assert sr == SR
    best = None
    for c in np.arange(int(SEARCH[0] * SR), int(SEARCH[1] * SR), 48):
        d = float(np.mean((spec(m, c) - spec(m, c + L)) ** 2))
        if best is None or d < best[0]:
            best = (d, c)
    j = best[1] - XF // 2                                     # the crossfade [j, j + XF) on the new clock
    t = (np.arange(XF) + 0.5) / XF
    g_out, g_in = np.cos(t * np.pi / 2)[:, None], np.sin(t * np.pi / 2)[:, None]
    new = np.concatenate([m[:j], m[j:j + XF] * g_out + m[j + L:j + L + XF] * g_in, m[j + L + XF:]])
    sf.write(WAV_N, new, SR, subtype="PCM_24")
    # proof on the 24-bit integers
    mi = sf.read(WAV_M, dtype="int32")[0].astype(np.int64)
    ni = sf.read(WAV_N, dtype="int32")[0].astype(np.int64)
    pre = int(np.abs(mi[:j] - ni[:j]).max())
    post = int(np.abs(mi[j + L + XF:] - ni[j + XF:]).max())
    voice = sf.read(PRJ / "sound/r14/stems-r14f-voice.wav", always_2d=True)[0]
    def peak_db(x):
        return round(float(20 * np.log10(np.abs(x).max() + 1e-12)), 1)
    return dict(join_centre_master_s=round(best[1] / SR, 4), xf_new_s=[round(j / SR, 4), round((j + XF) / SR, 4)],
                removed_master_s=[round((j + XF // 2) / SR, 4), round((j + XF // 2 + L) / SR, 4)],
                audio_vs_picture_cut_ms=round((j + XF // 2 - A * SR // FPS) / SR * 1000, 1), spectral_dist=round(best[0], 4),
                max_abs_diff_int24_before=pre, max_abs_diff_int24_after_shifted=post,
                n_master=len(mi), n_new=len(ni), removed_samples=len(mi) - len(ni),
                voice_peak_dbfs_in_removed_span=peak_db(voice[j:j + L + XF]),
                voice_peak_dbfs_at_xf=peak_db(voice[j:j + XF]))


def picture():
    TMP.mkdir(parents=True, exist_ok=True)
    for f in TMP.glob("*"):
        f.unlink()
    pk = S.vpackets(MASTER)
    keys, _, closed = S.keyframes(pk)
    assert closed and A in keys and B in keys, "cut edges must be closed-GOP keyframes"
    run(["ffmpeg", "-v", "error", "-y", "-i", MASTER, "-map", "0:v", "-c", "copy", "-f", "segment", "-segment_frames",
         f"{A},{B}", "-segment_format", "mp4", "-reset_timestamps", "1", TMP / "seg%d.mp4"])
    (TMP / "concat.txt").write_text(f"file '{(TMP / 'seg0.mp4').resolve()}'\nfile '{(TMP / 'seg2.mp4').resolve()}'\n")
    tb = S.info(MASTER)["tb"].split("/")[1]
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-auto_convert", "0", "-i", TMP / "concat.txt",
         "-i", WAV_N, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-ar", "48000",
         "-video_track_timescale", tb, "-movflags", "+faststart", OUT])


def verify():
    mi, ni = S.info(MASTER), S.info(OUT)
    mp, np_ = S.vpackets(MASTER), S.vpackets(OUT)
    fails = []
    nf, nn = len(mp), len(np_)
    if nn != nf - (B - A):
        fails.append(f"frame count {nn}, expected {nf - (B - A)}")
    step = int(mi["tb"].split("/")[1]) // FPS
    mpk = {p[0] // step: p[3:] for p in mp}
    npk = {p[0] // step: p[3:] for p in np_}
    pk_bad = [f for f in range(nn) if npk.get(f) != mpk.get(f if f < A else f + (B - A))]
    if pk_bad:
        fails.append(f"{len(pk_bad)} video packets not bit-identical to the master's: {pk_bad[:20]}")
    w, h = mi["w"], mi["h"]
    dm, dn = S.decoder(MASTER, w, h), S.decoder(OUT, w, h)
    bad, f_m, f_n = [], 0, 0
    while True:
        x = S.read(dm, w, h)
        if x is None:
            break
        if A <= f_m < B:
            f_m += 1
            continue
        y = S.read(dn, w, h)
        if y is None or x != y:
            bad.append(f_n)
        f_m += 1; f_n += 1
    if S.read(dn, w, h) is not None:
        fails.append("the new file has extra frames")
    if bad:
        fails.append(f"{len(bad)} decoded frames differ from master (+ cut): {bad[:20]}")
    return dict(frames_master=nf, frames_new=nn, packets_not_identical=len(pk_bad), decoded_frames_compared=f_n,
                decoded_frames_differ=len(bad), dur_new=float(run(["ffprobe", "-v", "error", "-show_entries",
                "format=duration", "-of", "csv=p=0", OUT]).strip()), fails=fails)


def aac_check(js):
    """the mp4's AAC against the master mp4's AAC, decoded, outside the join (codec noise only: frames re-aligned)."""
    def dec(p):
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-map", "0:a", "-f", "f32le", "-ac", "2", "-"],
                             capture_output=True, check=True).stdout
        return np.frombuffer(raw, np.float32).reshape(-1, 2).astype(np.float64)
    dec_wav = dec
    a, b = dec(MASTER), dec(OUT)
    j0 = int(js["xf_new_s"][0] * SR); j1 = int(js["xf_new_s"][1] * SR)
    def rel(x, y):
        e = float(np.sqrt(np.mean((x - y) ** 2)))
        return "identical" if e == 0 else round(float(20 * np.log10(e / np.sqrt(np.mean(y ** 2)))), 1)
    pre = rel(b[SR:j0 - SR], a[SR:j0 - SR])
    n = min(len(a) - (j1 + L), len(b) - j1) - SR
    post = rel(b[j1 + SR:j1 + n], a[j1 + L + SR:j1 + L + n])
    # the master mp4's own AAC against its WAV, for scale
    wm = dec_wav(WAV_M)
    own = rel(a[SR:j0 - SR], wm[SR:j0 - SR])
    return dict(aac_before_vs_master_db=pre, aac_after_vs_master_shifted_db=post, master_aac_vs_its_wav_db=own)


def lufs(p):
    r = subprocess.run(["ffmpeg", "-nostats", "-i", str(p), "-map", "0:a", "-af", "ebur128=peak=true", "-f", "null",
                        "-"], capture_output=True, text=True).stderr
    t = r[r.rfind("Summary:"):]
    return dict(lufs=float(t.split("I:")[1].split("LUFS")[0]), true_peak_dbtp=float(t.split("Peak:")[1].split("dBFS")[0]),
                lra=float(t.split("LRA:")[1].split("LU")[0]))


def strip(js):
    tw, th = 240, 427
    def grab(src, frames):
        sel = "+".join(f"eq(n\\,{f})" for f in frames)
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(src), "-vf", f"select='{sel}',scale={tw}:{th}",
                              "-vsync", "0", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
        return np.frombuffer(raw, np.uint8).reshape(-1, th, tw, 3)
    top = sorted(set([3700, 3710, 3716, 3719] + list(range(A, B, 8)) + [B - 1, B, B + 4, B + 12]))
    bot = [3700, 3710, 3716, 3719, 3720, 3724, 3732]
    rows = [(grab(MASTER, top), top, "r14f"), (grab(OUT, bot), bot, "r14g")]
    gap = 6
    sheet = Image.new("RGB", (len(top) * (tw + gap), 2 * (th + 22)), (20, 20, 20))
    d = ImageDraw.Draw(sheet)
    for r, (fr, picks, tag) in enumerate(rows):
        for i, f in enumerate(picks):
            x, y = i * (tw + gap), r * (th + 22)
            sheet.paste(Image.fromarray(fr[i]), (x, y + 20))
            cut = r == 0 and A <= f < B
            lab = f"{tag} f{f}" + (" CUT" if cut else "") + (f" (=r14f f{f + B - A})" if r == 1 and f >= A else "")
            d.text((x + 4, y + 4), lab, fill=(255, 90, 90) if cut else (255, 200, 80) if f in (A - 1, A, B) else (230, 230, 230))
    dst = PRJ / "reviews/r14/r14g-cut-strip.png"
    sheet.save(dst)
    return dst


def main():
    SJ = PRJ / "sound/r14/reel-r14g-sound.json"
    if SOUND_ONLY:
        js = sound(); json.dump(js, open(SJ, "w"), indent=1); print(json.dumps(js, indent=1)); return
    if OUT.exists():
        raise SystemExit(f"{OUT} exists: new name per render")
    js = json.load(open(SJ))
    picture()
    v = verify(); print(json.dumps(v, indent=1), flush=True)
    ac = aac_check(js); lu = lufs(OUT); lw = lufs(WAV_N); lm = lufs(MASTER)
    st = strip(js)
    ok = not v["fails"] and js["max_abs_diff_int24_before"] == 0 and js["max_abs_diff_int24_after_shifted"] == 0 \
        and js["removed_samples"] == L
    rep = HERE / "SPLICE-r14g-cut.md"
    rep.write_text(f"""# Cut r14g: shot s10-6 removed: {'PASS' if ok else 'FAIL'}

- master `{MASTER.relative_to(PRJ)}` ({v['frames_master']} frames), new `{OUT.relative_to(PRJ)}` ({v['frames_new']} frames, {v['dur_new']:.3f} s)
- shot cut: s10-6 (S10-06a-n, in-betweens S10-06-i1..i3, S10-06b-n, S10-06c-n: Mummy from behind in the open door,
  arms out to the empty lane), master frames [{A}, {B}) = {B - A} frames, {A / FPS:.2f}-{B / FPS:.2f} s (2:04.00-2:05.90).
  Join: s10-4 (f{A - 1}, her rising from the chair toward the door) hard cut to s10-7 (r14f f{B}, Beta in the doorway).
- picture: both edges are closed-GOP IDRs in the master, so NO re-encode: packets [0, {A}) and [{B}, {v['frames_master']}) stream-copied.
  Video packets not bit-identical to master (+ cut): **{v['packets_not_identical']}**; decoded frames compared
  {v['decoded_frames_compared']}, differing: **{v['decoded_frames_differ']}** (new f < {A} = master f; new f >= {A} = master f + {B - A}).
- sound `{WAV_N.relative_to(PRJ)}`: {L} samples removed (= {B - A} frames). Audio join centre at master {js['join_centre_master_s']} s
  ({js['audio_vs_picture_cut_ms']} ms after the picture cut: keeps the bolt 123.78 and the first of the door swing, in the
  open-air bed on both sides, between chime strikes), one {XF * 1000 // SR} ms equal-power crossfade at new
  {js['xf_new_s'][0]}-{js['xf_new_s'][1]} s. PCM proof (24-bit ints): before the crossfade max abs diff
  **{js['max_abs_diff_int24_before']}**, after it vs master shifted by {L} samples **{js['max_abs_diff_int24_after_shifted']}**.
  Dialogue: voice stem peak in the removed span + crossfade {js['voice_peak_dbfs_in_removed_span']} dBFS (the reverb tail of
  "Aa gaya! Mera Beta aa gaya!", which ends 123.9; no word in the span).
- AAC (256k, as build_r13.py): decoded new vs decoded master outside the join (dB rel.), before: {ac['aac_before_vs_master_db']}, after
  (shifted): {ac['aac_after_vs_master_shifted_db']} (codec noise; the master's own AAC vs its WAV: {ac['master_aac_vs_its_wav_db']} dB).
- loudness: mp4 {lu['lufs']} LUFS, true peak {lu['true_peak_dbtp']} dBTP, LRA {lu['lra']} LU (wav {lw['lufs']} LUFS / {lw['true_peak_dbtp']} dBTP;
  r14f mp4 {lm['lufs']} LUFS / {lm['true_peak_dbtp']} dBTP)
- strip: `{st.relative_to(PRJ)}` (top r14f around and through the cut, the cut frames in red; bottom r14g across the join)
{chr(10).join('- FAIL: ' + x for x in v['fails'])}
""")
    json.dump(dict(cut_frames=[A, B], sound=js, picture=v, aac=ac, loudness=lu), open(PRJ / "sound/r14/reel-r14g.json", "w"),
              indent=1)
    print(rep.read_text())
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
