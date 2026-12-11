#!/usr/bin/env python3
"""Darwaza Telugu dub v1: the posted bed + the Hindi voice stem with every worded line muted (laughs, sobs, breaths
stay) + the Telugu lines, each on its Hindi line's start, level, room, pan and phone treatment, through the posted
chain. Writes audio/dub-te-v1.wav, audio/dub-te-v1.json, audio/te-voice.wav (the Telugu lines alone, before the chain),
audio/kept-voice.wav. Run: .venv-voice/bin/python projects/reel14-darwaza-te/build_dub.py"""
import json, subprocess, sys, tempfile
from pathlib import Path
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfiltfilt, fftconvolve
from scipy.ndimage import maximum_filter1d, minimum_filter1d
ME = Path(__file__).resolve().parent; HI = ME.parent / "reel14-darwaza"
sys.path.insert(0, str(HI / "sound/r14m"))
sys.dont_write_bytecode = True
from chain import chain, rd, T6_R14K, T7_R14K  # noqa: E402
SR = 48000; OUT = sys.argv[1] if len(sys.argv) > 1 else "v1"
T6N, T7N = T6_R14K - 48 / 30, T7_R14K - 0.4 - 48 / 30
L = {d["id"]: d for d in json.load(open(ME / "lines.json"))["lines"]}
# the take of each line and its pieces: (from, to) in the beat wav (cuts in real silence) -> where its first sound lands
P = {
 "01": ("s1-a/01", [(2.27, 9, 0.22)]),
 "02": ("s2-b/02", [(0, 9, 7.20)]),
 "03": ("s3-b/03", [(0, 9, 17.48)]),
 "04": ("s3-a/04", [(0.80, 9, 20.75)]),
 "05": ("s3-b/05", [(0, 9, 22.00)]),
 "06": ("s4-b/06", [(0, 0.83, 30.90), (0.83, 9, 31.76)]),
 "07": ("s4-b/07", [(0, 9, 33.86)]),
 "08": ("s5-c/08", [(0, 0.80, 38.34), (0.80, 9, 39.20)]),
 "09": ("s5-a/09", [(0, 1.37, 41.36), (1.37, 2.70, 42.92), (2.70, 9, 44.34)]),
 "10": ("s5-b/10", [(0.43, 1.61, 46.84), (1.61, 2.76, 47.92), (2.76, 9, 49.05)]),
 "11": ("s1-a/01", [(2.27, 9, 53.07)]),
 "12": ("boy-a/12", [(0, 2.36, 55.66)]),
 "13": ("s1-a/13", [(1.60, 9, 60.52)]),
 "14": ("s8-a/14", [(0, 0.75, 67.89)]),
 "15": ("s8-a/14", [(0.75, 2.35, 68.60)]),
 "16": ("s8-a/14", [(2.35, 9, 70.26)]),
 "17": ("s8-b/17", [(0.78, 9, 72.92)]),
 "18": ("s9-b/18", [(0, 0.67, 76.24), (0.67, 1.80, 76.89), (1.80, 9, 78.04)]),
 "19": ("r19-b/19", [(0, 0.75, 78.81), (0.75, 2.60, 79.84)]),
 "20": ("r19-b/19", [(2.60, 4.10, 81.90), (4.10, 5.33, 83.36), (5.33, 9, 84.50)]),
 "21": ("s9-b/21", [(0.30, 9, 87.06)]),
 "22": ("s10-c/22", [(0, 0.91, 92.34), (0.91, 9, 93.18)]),
 "23": ("s10-c/23", [(1.90, 9, 97.60)]),
 "24": ("s10-c/24", [(0, 0.90, 99.10), (0.90, 9, 100.40)]),
 "25": ("s10-b/25", [(0, 1.0, 102.44), (1.0, 2.35, 103.55), (2.35, 3.36, 104.93), (3.36, 9, 106.01)]),
 "26": ("s10-c/26", [(0.80, 2.15, 108.47), (2.15, 9, 110.12)]),
 "27": ("s10-c/27", [(0, 2.64, 112.20), (2.64, 9, 115.14)]),
 "28": ("r19-b/28", [(0, 1.42, 122.14), (1.42, 2.48, 123.90), (2.48, 9, 124.62)]),
}
OLD_TEMPO = {"28": 1.03}                                        # per line; the rest 0.98: old Mummy's slow-down, kept inside 3 %
OLD_DEF = 0.98                                                 # old Mummy's slow-down, kept inside 3 %
# treatment: g dB (from>to), low-pass Hz (from>to), [(ir, wet dB from>to)], pan (from>to), phone
def T(g=(0, 0), lpf=None, wet=(), pan=(0, 0), phone=False): return dict(g=g, lpf=lpf, wet=wet, pan=pan, phone=phone)
TR = {"01": T(wet=[("hall6", (-19, -19))]), "02": T(wet=[("br", (-19, -19))], pan=(-.08, -.08)), "03": T(wet=[("lane", (-16, -16))]),
 "04": T((0, -1), (11000, 9000), [("lane", (-15, -14))]), "05": T((0, -3.5), (9000, 5000), [("lane", (-12, -10.5))], (0, -.2)),
 "06": T(wet=[("snow", (-22, -22))]), "07": T(phone=True), "08": T(phone=True, pan=(.08, .08)), "09": T(wet=[("office", (-24, -24))]),
 "10": T(wet=[("hall", (-20, -20))]), "11": T(wet=[("hall6", (-19, -19))]), "12": T(wet=[("porch6", (-16, -16))], pan=(.1, .1)),
 "13": T(wet=[("hall", (-15, -15))]), "14": T(wet=[("lane", (-15, -15))]), "15": T(lpf=(8000, 8000), wet=[("lane", (-12, -12))], pan=(-.15, -.15)),
 "16": T(wet=[("lane", (-16, -16))]), "17": T((0, -2.5), (12000, 8000), [("lane", (-14, -12))], (0, .15)), "18": T(wet=[("office", (-20, -20))]),
 "19": T(wet=[("hall", (-20, -20))]), "20": T(phone=True, pan=(.08, .08)), "21": T(wet=[("office", (-22, -22))]), "22": T(wet=[("hall", (-17, -17))]),
 "26": T(wet=[("porch", (-17, -17))])}
for k in ("23", "24", "25", "27", "28"): TR[k] = T(wet=[("out", (-22, -22))])
LATE = {"17", "05"}                                              # pan moves in the last 40 % (17), over the whole line (05)
def db(x): return 10 ** (x / 20)
def lp(x, f, o=2): return sosfiltfilt(butter(o, f, "low", fs=SR, output="sos"), x)
def hp(x, f, o=2): return sosfiltfilt(butter(o, f, "high", fs=SR, output="sos"), x)
def bp(x, a, b, o=4): return sosfiltfilt(butter(o, [a, b], "band", fs=SR, output="sos"), x)
def make_ir(rt60, length, bright, seed, pre=6):
    n = int(length * SR); t = np.arange(n) / SR
    ir = np.random.default_rng(seed).normal(0, 1, n) * np.exp(-6.91 * t / rt60)
    ir /= np.sqrt(np.sum(ir ** 2)); ir = lp(ir, bright); ir[:int(pre / 1000 * SR)] = 0
    return ir
IR = dict(hall=make_ir(.6, 1.0, 6500, 131, 6), porch=make_ir(.35, .6, 6000, 132, 8), lane=make_ir(.9, 1.4, 4200, 133, 24),
          office=make_ir(.5, .8, 7000, 134, 7), hall6=make_ir(.7, 1.2, 6000, 3), porch6=make_ir(.35, .6, 5000, 7),
          br=make_ir(.55, .9, 9000, 3), snow=make_ir(.25, .5, 5000, 5), out=make_ir(.25, .6, 6000, 136, 8))
def env(x, h=240):
    n = len(x) // h; return 20 * np.log10(np.sqrt(np.mean(x[:n * h].reshape(n, h) ** 2, 1)) + 1e-9)
def speech(x, th=36):
    e = env(x); k = np.nonzero(e > e.max() - th)[0]; return k[0] * 240, (k[-1] + 1) * 240
def act_db(x, th=25):                                            # loudness of the sounding part only
    e = env(x); e = e[e > e.max() - th]; return float(10 * np.log10(np.mean(10 ** (e / 10))))
def limit(x, ceil):                                              # 4 ms look-ahead, 80 ms release
    la = int(.004 * SR); g = np.minimum(1, ceil / (maximum_filter1d(np.abs(x), 2 * la + 1) + 1e-12)); g = minimum_filter1d(g, 2 * la + 1)
    r = np.exp(-1 / (.08 * SR)); o = g.copy()
    for i in range(1, len(g)): o[i] = min(g[i], o[i - 1] * r + (1 - r) * g[i])
    return x * o
def beat(p, old, td, tempo=OLD_DEF):
    f = ME / f"voice/beats/{p}.wav"
    if not old: return sf.read(f)[0], 1.0
    o = Path(td) / (p.replace("/", "_") + ".wav")
    subprocess.run([sys.executable, str(HI / "voice/scripts/age_voice.py"), str(f), str(o), "--tempo", str(tempo)], check=True)
    return sf.read(o)[0], len(sf.read(o)[0]) / len(sf.read(f)[0])
if __name__ == "__main__":
    V = rd(HI / "sound/r14n/stems-r14n-voice.wav"); N = len(V); M = rd(HI / "sound/r14n/stems-r14n-music.wav"); SC = rd(ME / "bed/scene-novoice.wav")
    BOY = rd(ME / "bed/boy-hindi.wav")
    keep = V.copy(); ramp = int(.03 * SR)
    mutes = []                                                   # mutes that touch are one: no sliver of Hindi between them
    for a, b in sorted(d["mute"] for d in L.values() if d["mute"]):
        if mutes and a - mutes[-1][1] < .15: mutes[-1][1] = max(b, mutes[-1][1])
        else: mutes.append([a, b])
    for m_ in mutes:
        a, b = (int(x * SR) for x in m_); g = np.zeros(b - a); g[:ramp] = np.linspace(1, 0, ramp); g[-ramp:] = np.linspace(0, 1, ramp)
        if a == 0: g[:ramp] = 0
        keep[a:b] *= g[:, None]
    te = np.zeros((N, 2)); rep = []
    with tempfile.TemporaryDirectory(dir="/private/tmp") as td:
        for i, (src, pcs) in P.items():
            d = L[i]; tr = TR[i]; x, k = beat(src, d["age"] == 68, td, OLD_TEMPO.get(i, OLD_DEF))
            t0 = pcs[0][2]; n = int(5.5 * SR); line = np.zeros(n); spans = []
            for a, b, at in pcs:
                y = x[int(a * k * SR):int(min(b * k, len(x) / SR) * SR)].copy(); f = int(.015 * SR)
                p, q = speech(y); pre = min(p, int(.05 * SR)); y = y[p - pre:min(len(y), q + int(.14 * SR))]
                y[:min(f, max(pre, 48))] *= np.linspace(0, 1, min(f, max(pre, 48))); y[-2 * f:] *= np.linspace(1, 0, 2 * f)
                o = int((at - t0) * SR) + int(.1 * SR) - pre; line[o:o + len(y)] += y; spans.append((at, at + (q - p) / SR))
            line = hp(line, 80)
            end = speech(line)[1] / SR; u = np.clip((np.arange(n) / SR - .1) / max(end - .1, .1), 0, 1)
            def mv(ab): return ab[0] + (ab[1] - ab[0]) * u
            if tr["phone"]:
                line = bp(line, 320, 3300); m = np.abs(line).max(); line = np.tanh(2 * line / m) / np.tanh(2) * m
            if tr["lpf"]:
                lo, hi_ = lp(line, tr["lpf"][1]), lp(line, tr["lpf"][0]); line = hi_ * (1 - u) + lo * u
            dry = line * db(mv(tr["g"])); w = np.zeros(n)
            for ir, g in tr["wet"]: w += fftconvolve(line, IR[ir])[:n] * db(mv(g)) * db(tr["g"][0])
            line = dry + w
            href = (BOY if i == "12" else V)[int(d["start"] * SR):int(d["end"] * SR)]; hm = href.mean(1)
            tgt, pk = act_db(hm), float(np.abs(hm).max()) * db(1.0)
            for _ in range(3):
                line = line * db(tgt - act_db(line)); line = limit(line, pk)
            pu = np.clip((u - .6) / .4, 0, 1) if i == "17" else u
            pan = tr["pan"][0] + (tr["pan"][1] - tr["pan"][0]) * pu; th = (pan + 1) * np.pi / 4
            st = np.stack([line * np.cos(th) * 2 ** .5, line * np.sin(th) * 2 ** .5], 1)
            o = int((t0 - .1) * SR); st = st[max(0, -o):]; o = max(0, o); st = st[:N - o]; te[o:o + len(st)] += st
            rep.append(dict(id=i, take=src, start=round(t0, 2), end=round(spans[-1][1], 2), hindi=[d["start"], d["end"]], room_end=d["room_end"], spans=[[round(a, 2), round(b, 2)] for a, b in spans],
                            te_db=round(act_db(line), 1), hindi_db=round(tgt, 1), peak_te=round(float(20 * np.log10(np.abs(line).max())), 1), peak_hi=round(float(20 * np.log10(np.abs(hm).max())), 1)))
    S = keep + te + M + SC; y = chain(S, 0, N, T6N, T7N)
    (ME / "audio").mkdir(exist_ok=True)
    sf.write(ME / f"audio/dub-te-{OUT}.wav", y.astype(np.float32), SR, subtype="PCM_24")
    sf.write(ME / "audio/te-voice.wav", te.astype(np.float32), SR, subtype="FLOAT"); sf.write(ME / "audio/kept-voice.wav", keep.astype(np.float32), SR, subtype="FLOAT")
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(ME / f"audio/dub-te-{OUT}.wav"), "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    s = r[r.rfind("Summary"):]; I = float(s.split("I:")[1].split("LUFS")[0]); TP = float(s.split("Peak:")[1].split("dBFS")[0])
    json.dump(dict(lufs=I, true_peak=TP, samples=len(y), seconds=len(y) / SR, old_tempo=dict(default=OLD_DEF, **OLD_TEMPO), lines=rep), open(ME / f"audio/dub-te-{OUT}.json", "w"), indent=1)
    print("LUFS", I, "TP", TP, "samples", len(y), N)
    for q in rep:
        prev = "" if q["end"] <= q["room_end"] else "  <-- OVER ROOM"
        print(q["id"], q["take"], f"{q['start']:.2f}-{q['end']:.2f} hi {q['hindi'][0]:.2f}-{q['hindi'][1]:.2f} room {q['room_end']:.2f}{prev} dB {q['te_db']} vs {q['hindi_db']} pk {q['peak_te']} vs {q['peak_hi']} spans {q['spans']}")
