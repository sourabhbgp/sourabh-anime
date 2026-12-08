"""Reel 14 Darwaza r14f sound (BUILD-R14F-S9LINE-BRIEF.md): Beta 45's scene 9 line "Mummy, office mein hoon. Kaisi
ho?" (take r14v4-s09b-a, approved 2026-12-09 00:14) in place of "Mummy, two minute hain bas." (r13-s09b2-b).

The voice: sound/r14/s9-line/work-v4/r14v4-s09b-a/stems/voice-s9.wav is the r13 voice pass (voices_r13.py) with the
new take, same office perspective (+1.5 dB, office room -20, PERSPECTIVE.md), placed to end at the old end 96.58 (r12).
Its difference from r13's voice-s9.wav is moved onto the flight clock (+ iI - iT samples, mix_flight_r13.py) at the
r13 master gain and the flight gain, and added to the flight voice stem. No music dip: s9 beta is a close line (the mix
dips the score only under lines that move away), so music and scene are untouched.
The mix: r13's glue (weighted as mix_flight_r13.py) + limiter re-run on a window with pre-roll; the result replaces
reel-r13-flight.wav only inside [new start - 0.3, old end + 0.3] with 20 ms linear blends at both edges (inside the
window). Outside: the r13 samples copied as they are (proved below: max abs diff 0 on the 24-bit ints).
Run (from projects/reel14-darwaza): ../../.venv-voice/bin/python sound/r14/mix_r14f.py
"""
import json, subprocess
from pathlib import Path
import numpy as np, soundfile as sf

SR, FPS = 48000, 30
R13 = Path("sound/r13"); D = Path("sound/r14"); L = D / "s9-line"
def rd(p): return sf.read(p, always_2d=True)[0]
def db(g): return 10 ** (g / 20)
def i_(t): return int(round(t * SR))

# the flight clock (mix_flight_r13.py)
C, INS, TRIM = 1235, 170, 48
iI, iT = i_((C + INS) / FPS), i_((C + TRIM) / FPS)
SHIFT = iI - iT
g13 = json.load(open(R13 / "reel-r13.json"))["gain_vs_r12_db"]
gfl = json.load(open(R13 / "reel-r13-flight.json"))["gain_db"]
pick = json.load(open(L / "s9-line-v4.json"))["picks"]["pick1"]
old = json.load(open(L / "s9-line-v4.json"))["old"]

s9o = rd(R13 / "stems/voice-s9.wav"); s9n = rd(L / "work-v4/r14v4-s09b-a/stems/voice-s9.wav")
delta12 = (s9n - s9o) * db(g13) * db(gfl)
voice, scene, music = (rd(R13 / f"stems-flight/{k}.wav") for k in ("voice", "scene", "music"))
N = len(voice)
nz = np.nonzero(np.abs(delta12).max(1) > 0)[0]
k0, k1 = nz[0], nz[-1] + 1
voice_new = voice.copy(); voice_new[k0 + SHIFT:k1 + SHIFT] += delta12[k0:k1]

# window on the flight clock
W0 = pick["start_flight"] - 0.3; W1 = old["end_flight"] + 0.3
A0, A1 = W0 - 6.0, W1 + 3.0                                     # processing span (glue/limiter pre-roll)
a0, a1 = i_(A0), i_(A1)

# glue weight (mix_flight_r13.py)
DS = (INS - TRIM) / FPS
J11 = json.load(open("sound/r11/reel-r11.json")); SH = 16 / 30
T_S6, T_S7 = J11["offsets_r11"]["s6"] - SH + DS, J11["offsets_r11"]["s7"] - SH + DS
tN = np.arange(a0, a1) / SR
_w = np.clip((tN - 5.45) / 0.5, 0, 1)
_w = (_w * (1 - np.clip((tN - (T_S6 - 0.08)) / 0.06, 0, 1) * np.clip((T_S7 + 0.012 - tN) / 0.006, 0, 1)))[:, None]


def chain(S, tag):
    tmp = D / f"_w{tag}"; tmp.mkdir(exist_ok=True)
    x = S[a0:a1]
    sf.write(tmp / "pre.wav", x, SR, subtype="FLOAT")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(tmp / "pre.wav"), "-af",
                    "acompressor=threshold=%f:ratio=2:attack=10:release=100:knee=2:makeup=1:detection=peak" % db(-9.0),
                    "-c:a", "pcm_f32le", str(tmp / "glue.wav")], check=True)
    gl = rd(tmp / "glue.wav"); gl = np.pad(gl, ((0, max(0, len(x) - len(gl))), (0, 0)))[:len(x)]
    sf.write(tmp / "glue2.wav", (1 - _w) * x + _w * gl, SR, subtype="FLOAT")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(tmp / "glue2.wav"), "-af",
                    "aresample=192000,alimiter=limit=0.8035:attack=1:release=150:asc=1:level=0:latency=1,aresample=48000",
                    "-c:a", "pcm_s24le", str(tmp / "lim.wav")], check=True)
    y = rd(tmp / "lim.wav")[:len(x)]
    for f in tmp.iterdir(): f.unlink()
    tmp.rmdir()
    return y


ref = rd(R13 / "reel-r13-flight.wav")
y_old = chain(scene + music + voice, "o")
y_new = chain(scene + music + voice_new, "n")
w0, w1 = i_(W0) - a0, i_(W1) - a0
seg = slice(w0, w1)
def rdb(x): return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12)
chain_check = rdb(y_old[seg] - ref[a0:a1][seg]) - rdb(ref[a0:a1][seg])

out = ref.copy()
n = w1 - w0; fx = i_(0.02)
bl = np.ones(n); bl[:fx] = np.linspace(0, 1, fx); bl[-fx:] = np.linspace(1, 0, fx)
out[a0 + w0:a0 + w1] = ref[a0 + w0:a0 + w1] * (1 - bl[:, None]) + y_new[seg] * bl[:, None]
sf.write(D / "reel-r14f.wav", out, SR, subtype="PCM_24")
sf.write(D / "stems-r14f-voice.wav", voice_new.astype(np.float32), SR, subtype="FLOAT")

# proofs
A = sf.read(R13 / "reel-r13-flight.wav", dtype="int32")[0]; B = sf.read(D / "reel-r14f.wav", dtype="int32")[0]
mask = np.ones(len(A), bool); mask[i_(W0):i_(W1)] = False
diff_out = int(np.abs(A[mask].astype(np.int64) - B[mask]).max())
dd = np.nonzero(np.abs(A.astype(np.int64) - B).max(1) > 0)[0]

# level match: the old line and the new line in the voice stems (same chain), active level (gated 10 ms RMS)
def active_db(x, rel=-30):
    x = x.mean(1); h = 480; n_ = len(x) // h
    e = np.array([np.mean(x[i * h:(i + 1) * h] ** 2) for i in range(n_)]) + 1e-20
    ed = 10 * np.log10(e); keep = ed > ed.max() + rel
    return 10 * np.log10(np.mean(e[keep]))
lo = active_db(voice[i_(old["start_flight"]):i_(old["end_flight"])])
ln = active_db(voice_new[i_(pick["start_flight"]):i_(pick["end_flight"])])


def lufs(path, ss=None, t=None):
    cmd = ["ffmpeg", "-nostats"] + (["-ss", str(ss), "-t", str(t)] if ss is not None else []) + \
          ["-i", str(path), "-af", "ebur128=peak=true", "-f", "null", "-"]
    r = subprocess.run(cmd, capture_output=True, text=True).stderr
    tl = r[r.rfind("Summary:"):]
    return float(tl.split("I:")[1].split("LUFS")[0]), float(tl.split("Peak:")[1].split("dBFS")[0])


I, TP = lufs(D / "reel-r14f.wav")
log = dict(take=pick["take"], line="Mummy, office mein hoon. Kaisi ho?", replaces="Mummy, two minute hain bas.",
           new_flight=[pick["start_flight"], pick["end_flight"]], old_flight=[old["start_flight"], old["end_flight"]],
           window_flight=[round(W0, 3), round(W1, 3)], shift_samples=SHIFT, gains_db=dict(r13=g13, flight=gfl),
           chain_old_vs_r13_db=round(float(chain_check), 1),
           pcm_proof=dict(max_abs_diff_outside_window_int24=diff_out,
                          first_diff_s=round(dd[0] / SR, 4) if len(dd) else None,
                          last_diff_s=round(dd[-1] / SR, 4) if len(dd) else None),
           level=dict(old_active_db=round(lo, 2), new_active_db=round(ln, 2), diff_db=round(ln - lo, 2)),
           music_dip="none (close line; the mix dips only under moved-away lines)",
           lufs=I, true_peak_dbtp=TP, length_s=round(len(out) / SR, 4))
json.dump(log, open(D / "reel-r14f.json", "w"), indent=1)
print(json.dumps(log, indent=1))
