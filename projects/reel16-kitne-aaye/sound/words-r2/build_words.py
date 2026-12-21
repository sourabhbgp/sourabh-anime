"""Every take, and the old line, through the voice chain and settings the old line has in the film -> cuts/<name>.wav (line only). W6 joins j1, j3, j4 = new "Entrance hi toh hai." + the film's own "Subah baat karta hoon." (papa-exam-5) at the pause.
Then the picks over the real scene sound without the old line -> check/<k>-in-scene.wav (for the read-back only, not a mix). bash ../s6/run.sh build_words.py"""
import sys; sys.path.insert(0, "../s3"); D = __import__("os").path.dirname(__import__("os").path.abspath(__file__))
from lib345 import *
os.chdir(D); os.makedirs("cuts", exist_ok=True); os.makedirs("check", exist_ok=True)
# key: gain, pan, wet, lowpass (as in build_s2v5/s2r3b, s3_r2, s4_r3, s6_r4); s2 sits at -12.0, 0.9 over the rest
CH = {"w2": (-2.0+.9, -.35, -13, 7000), "w3": (-1.5, .12, -18, None), "w4a": (-1.5, .18, -18, None), "w4b": (-2.5, -.1, -19, None), "w4c": (-1, -.1, -18, None), "w6": (-1.0, -.12, -19, None)}
CUT = {"w2-1": (0, 2.80), "w2-2": (.15, 3.00), "w2-3": (0, 2.90), "w3-1": (.15, 4.02), "w3-2": (.13, 4.15), "w3-3": (.03, 4.40), "w4a-1": (.12, 2.30), "w4a-2": (.10, 2.28), "w4a-3": (.10, 2.02), "w4a-4": (.10, 2.02), "w4a-5": (.10, 2.10), "w4a-6": (.02, 1.85),
       "w4b-1": (0, .95), "w4b-2": (0, .74), "w4b-3": (2.47, 3.36), "w4c-1": (.02, 2.28), "w4c-2": (.02, 2.12), "w4c-3": (0, 2.20), "w6-1": (3.50, 6.32), "w6-2": (.36, 3.32), "w6-3": (3.58, 6.33), "w6-4": (3.40, 6.18), "w6-5": (.12, 3.58), "w6-6": (.08, 3.05)}
OLD = {"w2": ("../../voice/s2v5/takes/papa-a1.mp3", 0, 2.24), "w3": ("../s3/takes/beta-agar-1.mp3", .15, 3.45), "w4a": ("../s4/takes/mum-result-4.mp3", .15, 1.55), "w4b": ("../s4/takes/beta-abhi-1.mp3", .02, 1.45), "w4c": ("../s4/takes/beta-tension-2.mp3", 0, 2.25), "w6": ("../s6/takes/papa-exam-5.mp3", 3.62, 6.36)}
EX = "../s6/takes/papa-exam-5.mp3"; lv = lambda x: pl.Meter(SR, block_size=.2).integrated_loudness(x)
def join(n, a, b):                          # first half brought to the level the film's first half has against its second
    x, o = load(f"takes/{n}.mp3", a, b), load(EX, 3.62, 4.93); x = fade(x, .005, .04) * db(np.clip(lv(o) - lv(x), -4, 4)); y = load(EX, 5.25, 6.36); return np.concatenate([x, np.zeros(max(0, round((1.63 - (b - a)) * SR))), fade(y, .02, .04)])
J = {"w6-j1": ("w6-1", 3.50, 4.84), "w6-j3": ("w6-3", 3.58, 4.92), "w6-j4": ("w6-4", 3.40, 4.70)}
def chain_(k, x, t=.1, length=None):
    g, p, wet, lp = CH[k]; f = f"{D}/check/_tmp.wav"; sf.write(f, x, SR, subtype="FLOAT"); s = Scene("x", length or len(x)/SR + .5, 0); s.line("l", f, [(0, len(x)/SR, t)], g, p, wet, lp); os.remove(f); return s.lines["l"]
src = {**{f"old-{k}": load(*v) for k, v in OLD.items()}, **{n: load(f"takes/{n}.mp3", *c) for n, c in CUT.items() if os.path.exists(f"takes/{n}.mp3")}, **{n: join(*j) for n, j in J.items()}}
key = lambda n: n[4:] if n.startswith("old-") else n.split("-")[0]
for n, x in src.items():
    y = chain_(key(n), x); sf.write(f"cuts/{n}.wav", np.clip(y, -1, 1), SR, subtype="PCM_24")
PICK = {"w2": "w2-2", "w3": "w3-1", "w4a": "w4a-4", "w4b": "w4b-3", "w4c": "w4c-1", "w6": "w6-j3"}
S2, S3, S4, S6 = "../s2r3b/stems/", "../s3/stems-r2/", "../s4/stems-r3/", "../s6/stems-r4/"; rd = lambda f: sf.read(f, always_2d=True)[0]
BED = {"w2": (S2, ["effects", "room", "music-with-tail"], [(.9, 1.10)]), "w3": (S3, ["effects", "room"], [(4.0, 4.25)]), "w4a": (S4, ["effects", "room", "music"], [(7.6, 7.96)]), "w4b": (S4, ["effects", "room", "music"], [(9.8, 10.15)]), "w4c": (S4, ["effects", "room", "music"], [(11.2, 11.50)]), "w6": (S6, ["effects", "room", "music"], [(6.5, 6.82)])}
ALT = [("w4c", "w4c-3"), ("w4c", "old-w4c"), ("w6", "old-w6")]
for k, n in [*PICK.items(), *ALT]:
    d, st, [(a, t)] = BED[k]; v = chain_(k, src[n], t - a, len(src[n])/SR + 1.4); b = 0
    for q in st:
        z = rd(d + q + ".wav") if os.path.exists(d + q + ".wav") else None
        if z is None: print("no stem", d, q); continue
        z = z[round(a*SR):round(a*SR)+len(v)]; b = b + np.vstack([z, np.zeros((len(v)-len(z), 2))])
    m = limit(v + b); sf.write(f"check/{n if (k, n) in ALT else k}-in-scene.wav", m, SR, subtype="PCM_24"); print(k, n, "in scene %.1f LUFS, voice over the rest %.1f dB" % (I(m), I(v) - I(b + 1e-9)))
