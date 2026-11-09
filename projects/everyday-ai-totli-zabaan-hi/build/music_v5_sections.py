#!/usr/bin/env python3
"""Music v5 audition clips (2026-11-08): cut each candidate's suggested sections from music/v5/tracks into
render/music-v5/clips/<id>-<role>.m4a. Start and end snap to the quietest 100 ms within +-1.5 s (a phrase breath),
1 s fade in and out, level matched to -18 LUFS per clip so he compares the music, not the volume.
Spec: build/music_v5_sections.json  {id: {"file": ..., "sections": {"build": [start, dur], "explosion": [start, dur]}}}
Run: .venv-parler/bin/python build/music_v5_sections.py"""
import json, os, subprocess, tempfile
import numpy as np, soundfile as sf, pyloudnorm as pyln

P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SPEC = json.load(open(f"{P}/build/music_v5_sections.json"))
OUT = f"{P}/render/music-v5/clips"; os.makedirs(OUT, exist_ok=True)
SR = 48000

def snap(x, t, win=1.5):
    m = x.mean(1); h = SR // 10
    a, b = max(0, int((t - win) * SR)), min(len(m) - h, int((t + win) * SR))
    if b <= a: return t
    e = [np.mean(m[i:i + h] ** 2) for i in range(a, b, SR // 50)]
    return (a + int(np.argmin(e)) * (SR // 50) + h // 2) / SR

done = {}
for cid, s in SPEC.items():
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{P}/music/v5/tracks/{s['file']}", "-ac", "2", "-ar", str(SR), f"{d}/a.wav"], check=True)
        x, _ = sf.read(f"{d}/a.wav")
    for role, (t0, dur) in s["sections"].items():
        a = snap(x, t0); b = snap(x, min(t0 + dur, len(x) / SR - 0.5))
        seg = x[int(a * SR):int(b * SR)].copy(); n = SR
        seg[:n] *= np.linspace(0, 1, n)[:, None]; seg[-n:] *= np.linspace(1, 0, n)[:, None]
        lu = pyln.Meter(SR).integrated_loudness(seg); seg *= 10 ** ((-18 - lu) / 20)
        pk = np.abs(seg).max()
        if pk > 0.89: seg *= 0.89 / pk
        with tempfile.TemporaryDirectory() as d:
            sf.write(f"{d}/c.wav", seg.astype(np.float32), SR, subtype="FLOAT")
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{d}/c.wav", "-c:a", "aac", "-b:a", "192k", f"{OUT}/{cid}-{role}.m4a"], check=True)
        done.setdefault(cid, {})[role] = [round(a, 1), round(b, 1)]
        print(cid, role, round(a, 1), round(b, 1))
json.dump(done, open(f"{OUT}/sections-used.json", "w"), indent=1)
