#!/usr/bin/env python3
"""Scene by scene against the posted reel's own stems (video-v9b/mix: voice-full-b.wav, music-full.wav, foley-full.wav):
music and room/foley loudness relative to each mix's dialogue level, under speech and in the gaps. -> build/COMPARE.md"""
import json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from scipy.signal import lfilter

def kpow(x):
    b1, a1 = [1.53512485958697, -2.69169618940638, 1.19839281085285], [1.0, -1.69065929318241, 0.73248077421585]
    b2, a2 = [1.0, -2.0, 1.0], [1.0, -1.99004745483398, 0.99007225036621]
    y = lfilter(b2, a2, lfilter(b1, a1, x, axis=0), axis=0)
    return (y ** 2).sum(axis=1)

def loud(p, mask):
    return -0.691 + 10 * np.log10(p[mask].mean() + 1e-12) if mask.sum() > SR * 0.3 else float("nan")

def analyse(V, Mu, Ro, lines, scenes, total):
    pv, pm, pr = kpow(V), kpow(Mu), kpow(Ro)
    t = np.arange(len(pv)) / SR
    sp = np.zeros(len(pv), bool)
    for a, b in lines: sp[(t >= a) & (t < b)] = True
    vref = loud(pv, sp)
    out = {}
    for k, (a, b) in scenes.items():
        w = (t >= a) & (t < b)
        out[k] = dict(music_speech=loud(pm, w & sp) - vref, music_gap=loud(pm, w & ~sp) - vref,
                      room_gap=loud(pr, w & ~sp) - vref, room_speech=loud(pr, w & sp) - vref,
                      music_on=float(((pm[w] > 10 ** (-60 / 10)).mean()) * 100))
    return vref, out

P = os.path.join(OLD, "video-v9b/")
pv = decode(P + "voice/voice-full-b.wav"); pm = decode(P + "mix/music-full.wav"); pf = decode(P + "mix/foley-full.wav")
n = min(len(pv), len(pm), len(pf)); pv, pm, pf = pv[:n], pm[:n], pf[:n]
asm = json.load(open(P + "voice/assembly-b.json"))
plines = [(x["t"], x["t"] + x["dur"]) for x in asm if x["beat"]]
PS = {"S1": (0, 19.17), "S3": (33.41, 42.28), "S4": (42.28, 54.28), "S5": (54.28, 75.34), "S6": (75.34, 89.34),
      "S7": (89.34, 106.2), "S8": (106.2, 115.06)}
pref, pres = analyse(pv, pm, pf, plines, PS, n / SR)

TL = json.load(open(os.path.join(AUDIO, "timeline.json")))
V = decode(os.path.join(AUDIO, "stems/voice.wav")); MU = decode(os.path.join(AUDIO, "stems/music.wav")); R = decode(os.path.join(AUDIO, "stems/room-foley.wav"))
lines = [(l["in"], l["out"]) for l in TL["lines"] if not l["id"].startswith("LA") and l["in"] >= 13.9]
sc = TL["scenes"]; names = list(sc)
OS = {s: (sc[s], sc[names[i + 1]] if i + 1 < len(names) else TL["total"]) for i, s in enumerate(names) if s != "HOOK"}
V[:int(13.9 * SR)] = 0; MU[:int(13.9 * SR)] = 0; R[:int(13.9 * SR)] = 0
oref, ores = analyse(V, MU, R, lines, OS, TL["total"])

rows = ["# Film audio vs the posted reel, scene by scene (dB relative to each mix's own dialogue level)\n",
        "| scene | music under speech: posted / ours | music in gaps: posted / ours | room+foley in gaps: posted / ours | music on (% of scene): posted / ours |",
        "|---|---|---|---|---|"]
f = lambda v: "n/a" if v != v else f"{v:+.1f}"
for s in OS:
    o = ores[s]; p = pres.get(s)
    if p:
        rows.append(f"| {s} | {f(p['music_speech'])} / {f(o['music_speech'])} | {f(p['music_gap'])} / {f(o['music_gap'])} | {f(p['room_gap'])} / {f(o['room_gap'])} | {p['music_on']:.0f} / {o['music_on']:.0f} |")
    else:
        rows.append(f"| {s} | (new) / {f(o['music_speech'])} | (new) / {f(o['music_gap'])} | (new) / {f(o['room_gap'])} | (new) / {o['music_on']:.0f} |")
open(os.path.join(AUDIO, "build/COMPARE.md"), "w").write("\n".join(rows) + "\n")
print("\n".join(rows))
