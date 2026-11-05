"""Toddler 'trying to say a word' for Scene 6: real syllables of one small child (CC0 freesound 395198, bvaudio,
"Baby babble.mp3"), re-timed into halting attempts "b.. ba.. bai.. bai". Only cutting, spacing and level (one retry +1.5 st in version 1).
Writes toddler-babble-<v>.wav (48 kHz mono float) + toddler-babble.json (cut list). Run: .venv-voice/bin/python make_babble.py"""
import json, os, subprocess, tempfile, numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); SR = 48000
x, _ = sf.read(f"{HERE}/src/fs-395198.wav"); x = x.mean(1) if x.ndim > 1 else x
def rubber(y, st):
    with tempfile.TemporaryDirectory() as d:
        sf.write(f"{d}/i.wav", y, SR, subtype="FLOAT"); subprocess.run(["rubberband", "-q", "--fine", "-p", str(st), f"{d}/i.wav", f"{d}/o.wav"], check=True, capture_output=True)
        return sf.read(f"{d}/o.wav")[0][:len(y)]
def syl(a, b, g_db=0.0, st=0, fi=0.006, fo=0.035):
    y = x[int(a * SR):int(b * SR)].copy(); ni, no = int(fi * SR), int(fo * SR)
    if st: y = rubber(np.concatenate([np.zeros(2400), y, np.zeros(2400)]), st)[2400:-2400]
    y[:ni] *= np.sin(np.linspace(0, np.pi / 2, ni)) ** 2; y[-no:] *= np.cos(np.linspace(0, np.pi / 2, no)) ** 2
    return y * 10 ** (g_db / 20)
# (source start, source end, place at, gain dB, what). Source times from src/fs-395198.syl.json (per-syllable features + Whisper).
V = {
 # pick: a clipped "b'", a "ba", then "bai" (F1 falls 716->501 Hz, high band +12 dB: an a-to-i glide; Whisper "bAvI"), then the
 # same child's "bai" once more, 1.5 st higher and a touch louder (rubberband R3, pitch and formants): the insistent retry.
 # Gaps about 0.3 / 0.4 / 0.2 s: stop, try again, then two close together. All syllables Whisper heard as "b", not "p".
 "1": [(4.590, 4.680, 0.00, -5, 0, "b' (clipped first try)"), (0.555, 0.730, 0.38, -2, 0, "ba"),
       (29.925, 30.330, 0.98, 0, 0, "bai (a-i glide)"), (29.925, 30.330, 1.58, 0.5, 1.5, "bai! (again, +1.5 st)")],
 # alt: the last try is a different syllable, brighter and higher (375 Hz "baa-vaa", Whisper heard it as "bAva" dry, "pAvA" on tape)
 "2": [(4.590, 4.680, 0.00, -5, 0, "b'"), (29.320, 29.480, 0.40, -2, 0, "ba"),
       (29.925, 30.330, 1.00, 0, 0, "bai"), (32.610, 32.960, 1.64, 0, 0, "baa-vaa! (375 Hz)")],
 # alt: two clipped starts, then the child's own uncut run "ba-ba-bai" (29.32-30.33) and nothing after: one long try
 "3": [(0.555, 0.640, 0.00, -6, 0, "b'"), (25.635, 25.730, 0.36, -4, 0, "b' again"),
       (29.320, 30.330, 0.90, 0, 0, "ba-ba-ba-bai (one natural run, uncut)")],
}
meta = {}
for v, spec in V.items():
    end = max(t + (b - a) for a, b, t, g, st, w in spec) + 0.05; out = np.zeros(int(end * SR))
    for a, b, t, g, st, w in spec:
        y = syl(a, b, g, st); i = int(t * SR); out[i:i + len(y)] += y
    out *= 10 ** (-1 / 20) / np.abs(out).max(); sf.write(f"{HERE}/toddler-babble-{v}.wav", out.astype(np.float32), SR, subtype="FLOAT")
    meta[v] = dict(file=f"toddler-babble-{v}.wav", dur=round(end, 2), cuts=[dict(src=[a, b], at=t, gain_db=g, shift_st=st, what=w) for a, b, t, g, st, w in spec])
json.dump(dict(source="freesound 395198 'Baby babble.mp3' by bvaudio, CC0 (HQ preview)", versions=meta), open(f"{HERE}/toddler-babble.json", "w"), indent=1)
print({v: m["dur"] for v, m in meta.items()})
