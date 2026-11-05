#!/usr/bin/env python3
"""Whole-film level pass (2026-11-05): one wav, film 0 to 111.00, on the final level of Scenes 1 and 2.
Up to 49.90 the file IS audio-s1-test/mix-S1S2C17M8-final.wav, sample for sample (read only). From 49.90 it is this mix through the same final chain as build/s1test_c17.sh:
volume +3.6 dB (C17's logged gain), 4x oversampled limiter at 0.75. The chain runs over the C17 pre-final mix + this mix, so the limiter state and its 48 sample delay carry through the join.
Speech keeps its balance: one gain on both sides. Writes mix-film-{D}-final.wav, check-phone and check-mono, qa-film-{D}-final.json. Run with .venv-voice python from the repo root: final_film.py S4S5v2"""
import json, os, re, subprocess, sys, tempfile
import numpy as np, soundfile as sf
from scipy import signal
SR = 48000; HERE = os.path.dirname(os.path.abspath(__file__)); PROJ = os.path.dirname(HERE); V = sys.argv[1]; D = sys.argv[2]; G = 3.6; CU = json.load(open(f"{HERE}/cues-{V}.json")); S5 = CU["s5"]; END = CU["t1"]; A = -13.4 + G; J = int(round(49.9 * SR)); NT = int(round(END * SR))
pre, _ = sf.read(f"{PROJ}/audio-s1-test/mix-S1S2C17M8.wav", dtype="float64", always_2d=True); fin, _ = sf.read(f"{PROJ}/audio-s1-test/mix-S1S2C17M8-final.wav", dtype="float64", always_2d=True)
new, _ = sf.read(f"{HERE}/mix-{V}.wav", dtype="float64", always_2d=True); src = np.concatenate([pre[:J], new])
with tempfile.TemporaryDirectory() as d:
    sf.write(f"{d}/i.wav", np.pad(src, ((0, SR), (0, 0))), SR, subtype="FLOAT")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{d}/i.wav", "-af", f"volume={G}dB,aresample=192000,alimiter=limit=0.75:attack=1:release=150:asc=1:level=0,aresample=48000", "-c:a", "pcm_f32le", f"{d}/o.wav"], check=True)
    out, _ = sf.read(f"{d}/o.wav", dtype="float64", always_2d=True)
qa = dict(note="Measured only. Nobody has heard this mix.", gain_db=G, chain_vs_final_before_join_dB=round(float(20 * np.log10(np.abs(out[:J] - fin[:J]).max() + 1e-12)), 1))
film = np.concatenate([fin[:J], out[J:NT]]); assert len(film) == NT
qa["S1S2_bit_exact"] = bool(np.array_equal(film[:J], fin[:J]))
p = f"{HERE}/mix-film-{D}-final.wav"; sf.write(p, film, SR, subtype="PCM_24")
chk, _ = sf.read(p, frames=J, dtype="float64", always_2d=True); qa["S1S2_after_write_max_diff_dB"] = round(float(20 * np.log10(np.abs(chk - fin[:J]).max() + 1e-12)), 1)
qa["join_step"] = round(float(np.abs(film[J] - film[J - 1]).max()), 6); qa["join_natural_step_p999"] = round(float(np.percentile(np.abs(np.diff(film[J - SR:J], axis=0)).max(1), 99.9)), 6)
def eb(args):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats"] + args + ["-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    S = [float(s) for s in re.findall(r" S:\s*(-?[\d.]+)", r)]
    return dict(I=float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r)[-1]), tp=float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", r)[-1]), smax=max(S), LRA=float(re.findall(r"LRA:\s+(-?[\d.]+) LU", r)[-1]))
qa["whole"] = eb(["-i", p])
for nm, a, b in [("S1S2", 0, 49.9), ("S4", 49.9, S5), ("S5", S5, END)]: qa[nm] = eb(["-ss", str(a), "-t", str(b - a), "-i", p])
with tempfile.TemporaryDirectory() as d:
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", p, "-c:a", "aac", "-b:a", "192k", f"{d}/a.m4a"], check=True); qa["after_aac"] = eb(["-i", f"{d}/a.m4a"])
PH = "pan=mono|c0=0.5*c0+0.5*c1,highpass=f=500:p=2,lowpass=f=8000:p=2,equalizer=f=6000:t=q:w=1.5:g=4"
def ff(x, ch):
    with tempfile.TemporaryDirectory() as d:
        sf.write(f"{d}/i.wav", x, SR, subtype="FLOAT"); subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{d}/i.wav", "-af", ch, "-c:a", "pcm_f32le", f"{d}/o.wav"], check=True); y, _ = sf.read(f"{d}/o.wav", dtype="float64"); return y
phone = ff(film, PH); mono = film.mean(1)
sf.write(f"{HERE}/check-phone-film-{D}.wav", phone.astype(np.float32), SR, subtype="FLOAT"); sf.write(f"{HERE}/check-mono-film-{D}.wav", mono.astype(np.float32), SR, subtype="FLOAT")
qa["mono_corr"] = round(float(np.corrcoef(film[:, 0], film[:, 1])[0, 1]), 2)
KB1, KA1 = [1.53512485958697, -2.69169618940638, 1.19839281085285], [1, -1.69065929318241, 0.73248077421585]; KB2, KA2 = [1.0, -2.0, 1.0], [1, -1.99004745483398, 0.99007225036621]
def kp(x): return signal.lfilter(KB2, KA2, signal.lfilter(KB1, KA1, x)) ** 2
def lm(x, a, b):
    y = kp(x[int(a * SR):int(b * SR)]); w = int(.4 * SR); return -0.691 + 10 * np.log10(np.convolve(y, np.ones(w) / w, "valid").max() + 1e-30)
def li(x, a, b): return -0.691 + 10 * np.log10(kp(x[int(a * SR):int(b * SR)]).mean() + 1e-30)
QC = dict(click_hard=[60.1, 60.7], click_soft=[59.4, 59.85], word=[86.4, 87.1]); QC.update({k: v for k, v in CU.get("qa", {}).items() if k in QC})
qa["phone_abs_LUFS"] = dict(click_hard=round(lm(phone, *QC["click_hard"]), 1), click_soft=round(lm(phone, *QC["click_soft"]), 1), thud=round(lm(phone, S5 + 7.05, S5 + 7.65), 1), full_click_hard=round(lm(mono, *QC["click_hard"]), 1), full_thud=round(lm(mono, S5 + 7.05, S5 + 7.65), 1),
                          speech_m1_S1=round(li(phone, 5.6, 8.0), 1), beta=round(li(phone, *QC["word"]), 1), club_near_window=round(li(phone, S5 + 1.9, S5 + 3.3), 1), hall_after_impact=round(li(phone, S5 + 10.9, S5 + 12.3), 1), door_hold_after_cut=round(li(phone, S5 + 4.9, S5 + 6.8), 1), scene5_end=round(li(phone, S5 + 9, END), 1))
# does the club read? the phone band with and without it, and its 2 Hz pulse
st = f"{HERE}/stems-{V}"; cl, _ = sf.read(f"{st}/club.wav", dtype="float64", always_2d=True); pr, _ = sf.read(f"{st}/pre-limiter.wav", dtype="float64", always_2d=True)
gg = 10 ** (G / 20); pc = ff(cl * gg, PH); pn = ff((pr - cl) * gg, PH); o = 49.9   # stem time: 0 = film 49.90
for nm, a, b in (("near", S5 + 1.9, S5 + 3.3),): qa[f"club_over_rest_phone_{nm}_dB"] = round(li(pc, a - o, b - o) - li(pn, a - o, b - o), 1)
c_ = signal.correlate(out[int(30 * SR):int(31 * SR), 0], fin[int(30 * SR):int(31 * SR), 0], "full", "fft"); qa["lag_chain_vs_final_samples"] = int(np.argmax(c_)) - (SR - 1)
LT = int(CU.get("lag_t", 76.0) * SR); c2 = signal.correlate(out[LT:LT + SR, 0], src[LT:LT + SR, 0], "full", "fft"); qa["lag_new_part_vs_mix_samples"] = int(np.argmax(c2)) - (SR - 1)
d_ = np.abs(out[:J] - fin[:J]).max(1); qa["worst_diff_at_s"] = round(float(d_.argmax() / SR), 2); qa["diff_last_second_dB"] = round(float(20 * np.log10(d_[-SR:].max() + 1e-12)), 1)
x = pc[int((S5 + 1.1 - o) * SR):int((S5 + 4.2 - o) * SR)]; e = np.abs(signal.hilbert(x)); e = signal.resample_poly(e, 1, 480); e = e - e.mean(); ac = np.correlate(e, e, "full")[len(e) - 1:]; ac /= ac[0]; lags = np.arange(len(ac)) / 100
m = (lags > .4) & (lags < .6); qa["club_pulse_alone"] = dict(lag_s=round(float(lags[m][ac[m].argmax()]), 3), strength=round(float(ac[m].max()), 2))
import torch; from transformers import ASTFeatureExtractor, ASTForAudioClassification
M = "MIT/ast-finetuned-audioset-10-10-0.4593"; fe = ASTFeatureExtractor.from_pretrained(M); md = ASTForAudioClassification.from_pretrained(M).eval()
def ast(x):
    y = signal.resample_poly(x, 1, 3); y = y / (np.sqrt((y ** 2).mean()) + 1e-9) * .05
    with torch.no_grad(): q = torch.sigmoid(md(**fe(y, sampling_rate=16000, return_tensors="pt")).logits[0]).numpy()
    return [(md.config.id2label[i], round(float(q[i]), 2)) for i in np.argsort(q)[::-1][:4]]
qa["ast_phone_N5_02"] = ast(phone[int((S5 + 1.8) * SR):int((S5 + 3.4) * SR)]); qa["club_after_cut_dBFS"] = round(float(20 * np.log10(np.abs(cl[int((S5 + 4.34 - o) * SR):]).max() + 1e-12)), 1); qa["ast_phone_no_club"] = ast(pn[int((S5 + 1.8 - o) * SR):int((S5 + 3.4 - o) * SR)])
json.dump(qa, open(f"{HERE}/qa-film-{D}-final.json", "w"), indent=1)
for k, v in qa.items(): print(k, v)
