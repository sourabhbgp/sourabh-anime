#!/usr/bin/env python3
"""Job 1: the voice-free bed of the posted Darwaza (r14p), and its proof.

Stems: projects/reel14-darwaza/sound/r14n/stems-r14n-{voice,music,scene}.wav (pulled from HF). The last stage of the
posted mix is sound/r14m/chain.py (glue compressor with a scene 6 bypass, 4x oversampled limiter).
1. chain(voice + music + scene) vs reel-r14n.wav (the posted mix before AAC), and vs r14p's own decoded AAC.
2. r14p's AAC vs a fresh AAC encode of reel-r14n.wav (r14o and r14p did not change the sound).
3. The lane boy's "Aa rahi hai! Bhaag, bhaag!" (55.70-57.84) is NOT in the voice stem: scene 6's outside half is a
   finished mix (hook v2) inside the SCENE stem. It is taken out here: the hook's own voice-boy stem, at the hook's
   own limiter gain (measured per ms), is subtracted. His wordless giggle before the words stays.
Writes bed/scene-novoice.wav, bed/bed-full.wav (music + scene, through the chain), bed/s6-boy-gain.npy, bed/proof.json
Run from anywhere: .venv-voice/bin/python projects/reel14-darwaza-te/bed/build_bed.py"""
import json, os, subprocess, sys, tempfile
from pathlib import Path
import numpy as np, soundfile as sf
ME = Path(__file__).resolve().parent; HI = ME.parents[1] / "reel14-darwaza"
sys.path.insert(0, str(HI / "sound/r14m"))
from chain import chain, rd, T6_R14K, T7_R14K  # noqa: E402
SR = 48000
T6N, T7N = T6_R14K - 48 / 30, T7_R14K - 0.4 - 48 / 30          # mix_r14n.py T6N / T7N
MP4 = Path.home() / "Desktop/darwaza-r14p.mp4"
def db(x): return round(float(20 * np.log10(np.sqrt(np.mean(np.asarray(x) ** 2)) + 1e-12)), 1)
def dec(p):
    with tempfile.TemporaryDirectory() as td:
        subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-vn", "-ar", str(SR), "-c:a", "pcm_f32le", td + "/a.wav"], check=True)
        return rd(td + "/a.wav")
st = {k: rd(HI / f"sound/r14n/stems-r14n-{k}.wav") for k in ("voice", "music", "scene")}
R = rd(HI / "sound/r14n/reel-r14n.wav"); N = len(R)
proof = {}
y = chain(sum(st.values()), 0, N, T6N, T7N)
P = dec(MP4)[:N]
proof["posted_level_db"] = db(P)
proof["chain(voice+music+scene) minus reel-r14n.wav"] = dict(residual_db=db(y - R), max_abs=float(np.abs(y - R).max()))
proof["chain(voice+music+scene) minus r14p decoded AAC"] = dict(residual_db=db(y - P), note="what is left is AAC coding noise")
with tempfile.TemporaryDirectory() as td:
    for br in ("256k",):
        subprocess.run(["ffmpeg", "-v", "error", "-i", str(HI / "sound/r14n/reel-r14n.wav"), "-c:a", "aac", "-b:a", br, td + "/a.m4a"], check=True)
        E = dec(td + "/a.m4a")[:N]; n = min(len(E), len(P))
        proof["fresh AAC encode of reel-r14n.wav minus r14p AAC"] = dict(bitrate=br, residual_db=db(E[:n] - P[:n]))
        def md5(p): return subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-map", "0:a", "-c", "copy", "-f", "md5", "-"], capture_output=True, text=True).stdout.strip()
        proof["aac packets md5"] = dict(r14p=md5(MP4), fresh=md5(td + "/a.m4a"))
# ---- scene 6: the boy's Hindi words out of the scene stem ----
OFF = 52 + 13 / 30 - 2.0                                         # r14n time = hook v2 time + OFF
hv = rd(HI / "sound/hook/hook-v2.wav"); H = HI / "sound/hook/stems/v2"
pre = sum(rd(H / f"{k}.wav") for k in ("bell", "beds", "fx", "voice"))
boy = rd(H / "voice-boy.wav")
n = min(len(pre), len(hv)); pre, hv, boy = pre[:n], hv[:n], boy[:n]
k = int(0.001 * SR)
num = np.convolve((hv * pre).sum(1), np.ones(k), "same"); den = np.convolve((pre ** 2).sum(1), np.ones(k), "same")
G = np.where(den > 1e-9, num / np.maximum(den, 1e-12), 1.0)
G = np.clip(G, 0, 1.0)
proof["s6 limiter gain model vs hook-v2.wav"] = db((pre * G[:, None] - hv)[int(4.9 * SR):int(9.1 * SR)])
w = np.clip((np.arange(n) / SR - 5.225) / 0.03, 0, 1)             # his giggle before the words stays
a, b = int(5.0 * SR), int(8.2 * SR); o = int(round(OFF * SR))
seg = st["scene"][o + a:o + b]
c = float((seg * hv[a:b]).sum() / (hv[a:b] ** 2).sum())
proof["s6 hook-v2 in scene stem"] = dict(offset_s=round(OFF, 4), gain_db=round(20 * np.log10(c), 2), residual_db=db(seg - c * hv[a:b]))
sc = st["scene"].copy()
sc[o + a:o + b] -= c * (boy * (w * G)[:, None])[a:b]
proof["s6 boy window 55.70-57.84: scene before / after / boy"] = [db(st["scene"][o + int(5.27 * SR):o + int(7.41 * SR)]), db(sc[o + int(5.27 * SR):o + int(7.41 * SR)]), db(c * boy[int(5.27 * SR):int(7.41 * SR)])]
sf.write(ME / "scene-novoice.wav", sc.astype(np.float32), SR, subtype="FLOAT")
ya = chain(st["music"] + sc, 0, N, T6N, T7N)
sf.write(ME / "bed-full.wav", ya.astype(np.float32), SR, subtype="FLOAT")
sf.write(ME / "boy-hindi.wav", np.concatenate([np.zeros((o, 2)), c * boy * (w * G)[:, None]])[:N].astype(np.float32), SR, subtype="FLOAT")
json.dump(proof, open(ME / "proof.json", "w"), indent=1); print(json.dumps(proof, indent=1))
