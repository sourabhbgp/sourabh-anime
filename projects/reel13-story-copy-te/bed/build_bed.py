#!/usr/bin/env python3
"""Job A step 1: the voice-free bed of the posted "Poora" and its proof.
Posted chain (sound/half2/build_half2.py + media/full/join_full.py): HALF1 + HALF2 stems summed (premasters), 0.15 s
end fade, one limiter (LIM), one linear gain, AAC. Bed = music + fx + amb. Writes bed/{voice,bed}.wav (premaster domain,
129.5 s), bed/bed-full.wav (bed through the posted chain), bed/proof.json.
Run from the repo root: .venv-voice/bin/python projects/reel13-story-copy-te/bed/build_bed.py"""
import json, subprocess, tempfile
from pathlib import Path
import numpy as np, soundfile as sf
ME = Path(__file__).resolve().parent; HI = ME.parents[1] / "reel13-story-copy"; SR = 48000
LIM = "aresample=192000,alimiter=limit=0.8035:attack=1:release=150:asc=1:level=0,aresample=48000"; LAT = 48
rd = lambda p: sf.read(p, always_2d=True)[0]
def db(x): return round(float(20 * np.log10(np.sqrt(np.mean(np.asarray(x) ** 2)) + 1e-12)), 1)
def dec(p, *a):
    with tempfile.TemporaryDirectory() as td:
        subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-vn", *a, "-ar", str(SR), "-c:a", "pcm_f32le", td + "/a.wav"], check=True); return rd(td + "/a.wav")
def chain(x):
    """the posted bus: 0.15 s end fade, 4x limiter (latency compensated as build_half2.py does)"""
    x = x.copy(); b = int(.15 * SR); x[-b:] *= np.cos(np.linspace(0, np.pi / 2, b))[:, None] ** 2
    with tempfile.TemporaryDirectory() as td:
        sf.write(td + "/i.wav", x, SR, subtype="FLOAT")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", td + "/i.wav", "-af", LIM, "-ar", str(SR), "-c:a", "pcm_f32le", td + "/o.wav"], check=True); y = rd(td + "/o.wav")
    y = y[:len(x)]; y = np.pad(y, ((0, len(x) - len(y)), (0, 0)))
    return np.concatenate([y[LAT:], np.zeros((LAT, 2))])
if __name__ == "__main__":
    ST = {k: np.concatenate([rd(HI / f"media/half1/stems/HALF1-{k}.wav"), rd(HI / f"media/half2/stems/HALF2-{k}.wav")]) for k in ("voice", "fx", "amb", "music")}
    pre = np.concatenate([rd(HI / "media/half1/stems/HALF1-premaster.wav"), rd(HI / "media/half2/stems/HALF2-premaster.wav")]); N = len(pre)
    pf = dict(samples=N, seconds=N / SR); s = sum(ST.values())
    pf["4 stems minus premasters (rms dB)"] = db(s - pre)
    y = chain(s); F = rd(HI / "media/full/FULL-mix.wav"); pf["chain(stems) minus FULL-mix.wav"] = dict(residual_db=db(y[:len(F)] - F), level_db=db(F), samples=[len(F), N])
    P = dec(HI / "media/final/poora-final.mp4")[:N]; n = min(len(P), N)
    best = None
    for k in range(-1200, 1201, 1):   # lag of the decoded AAC against the mix, on 10 s
        a = y[2000000 + k:2000000 + k + 96000, 0]; c = float((a * P[2000000:2096000, 0]).sum())
        if best is None or c > best[0]: best = (c, k)
    k = best[1]; a0 = max(0, -k); g = float((y[a0 + k:n + min(0, k) if k < 0 else n] [: n - abs(k)] * P[a0:][: n - abs(k)]).sum() / (y[a0 + k:][: n - abs(k)] ** 2).sum())
    pf["posted"] = dict(lag_samples=k, gain_db=round(20 * np.log10(g), 3), level_db=db(P)); pf["G"] = g
    yy = y * g; m = n - abs(k); pf["gain*chain(stems) minus posted AAC"] = db(yy[a0 + k:][:m] - P[a0:][:m])
    with tempfile.TemporaryDirectory() as td:
        sf.write(td + "/a.wav", yy, SR, subtype="FLOAT"); subprocess.run(["ffmpeg", "-v", "error", "-i", td + "/a.wav", "-c:a", "aac", "-b:a", "256k", td + "/a.m4a"], check=True)
        E = dec(td + "/a.m4a")[:n]; pf["fresh AAC minus posted AAC"] = db(E - P[:n]); pf["fresh AAC minus own source"] = db(E - yy[:n])
    sec = [(round(i / 2, 1), db((yy[a0 + k:][:m] - P[a0:][:m])[int(i / 2 * SR):int((i + 1) / 2 * SR)])) for i in range(int(m / SR * 2))]
    pf["worst half seconds"] = sorted(sec, key=lambda z: -z[1])[:5]
    bed = ST["fx"] + ST["amb"] + ST["music"]
    sf.write(ME / "voice.wav", ST["voice"].astype(np.float32), SR, subtype="FLOAT"); sf.write(ME / "bed.wav", bed.astype(np.float32), SR, subtype="FLOAT")
    for kk in ("fx", "amb"): sf.write(ME / f"{kk}.wav", ST[kk].astype(np.float32), SR, subtype="FLOAT")
    sf.write(ME / "bed-full.wav", (chain(bed) * g).astype(np.float32), SR, subtype="FLOAT")
    json.dump(pf, open(ME / "proof.json", "w"), indent=1); print(json.dumps(pf, indent=1))
