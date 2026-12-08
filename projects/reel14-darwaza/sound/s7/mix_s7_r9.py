"""Reel 14 Darwaza, scene 7 "The fall, her side" sound r9 (BUILD-R9-BRIEF.md, 2026-12-05), plan director/PLAN-scene7.md
r3, voice voice/s7/07-mummy-ungli.wav (take s07-b, aged; layout voice/s7/s7-r2.json, its timing fits r3 unchanged).
Scene clock t = 0: the hard cut back to the floor (from scene 6's outside, which cuts dead into silence). 7.933 s
(238 frames) + 1.0 s to black (r9 ends here). Near silence: a very low room (fs-635732, the hook's hall room tone,
hum notched, a different file position than the hook), coming up from nothing over 0.4 s (so the cut lands as
silence), and her line direct on her face (the hall, a little wet). No bell, no thud. The score comes back softly under
her smile in the reel mix (build_score_v6.py).
The clip is split in its gap after "Beta...?" (s7-r2.json phrases_scene) so the smile arrives before the rest.
Run from this folder: ../../../../.venv-voice/bin/python mix_s7_r9.py   Writes scene7-r9.wav, stems/r9/, scene7-r9.json.
"""
import json, os, subprocess
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve, iirnotch, lfilter

SR, FPS = 48000, 30
SPEECH, TARGET_LUFS = -20.0, -14.0
VD = "../../voice/s7/"
J = json.load(open(VD + "s7-r2.json")); C = J["07-mummy-ungli"]; LT = J["layout"]
PIC = 238 / FPS; TAIL = 1.0; END = PIC + TAIL
N = int((END + 0.2) * SR); tt = np.arange(N) / SR
def load(name, start=0.0, dur=None):
    cmd = ["ffmpeg", "-v", "error", "-ss", str(start)] + (["-t", str(dur)] if dur else []) + \
          ["-i", name, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, np.float32).astype(np.float64)
def lp(x, f, o=2): return sosfilt(butter(o, f, "low", fs=SR, output="sos"), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, "high", fs=SR, output="sos"), x)
def db(g): return 10 ** (g / 20)
def rms(x): return np.sqrt(np.mean(x ** 2)) + 1e-12
def fade(x, i=0.005, o=0.02):
    x = x.copy(); a, b = int(i * SR), int(o * SR)
    if a: x[:a] *= np.sin(np.linspace(0, np.pi / 2, a)) ** 2
    if b: x[-b:] *= np.cos(np.linspace(0, np.pi / 2, b)) ** 2
    return x
def drift(n, depth_db, period, seed):
    r = np.random.default_rng(seed); k = int(n / SR / period) + 3
    return db(np.interp(np.arange(n), np.linspace(0, n, k), r.normal(0, depth_db / 2, k)))
def make_ir(rt60, length=1.0, bright=7000, seed=3):
    n = int(length * SR); t = np.arange(n) / SR
    r = np.random.default_rng(seed); ir = r.normal(0, 1, n) * np.exp(-6.91 * t / rt60)
    ir = ir / np.sqrt(np.sum(ir ** 2)); ir = lp(ir, bright, 2); ir[: int(0.006 * SR)] = 0
    return ir
IR = make_ir(0.55, 0.9, 6000, 71)
def put(bus, x, t0):
    i = int(round(t0 * SR)); n = min(len(x), N - i); bus[i:i + n] += x[:n]

# ---- voice: two parts, split in the gap after "Beta...?" ----
x = load(VD + C["file"]); pre = C["handle_pre"]; ph = C["measure_aged"]["phrases_s"]; ps = LT["phrases_scene"]
split = (ph[1][1] + ph[2][0]) / 2                                   # speech time
off1, off2 = ps[0][0] - ph[0][0], ps[2][0] - ph[2][0]               # scene = speech + off
act = x[np.abs(x) > 0.02 * np.abs(x).max()]; x = hp(x, 80) / rms(act) * db(SPEECH + 1.0)
v1 = fade(x[:int((split + pre) * SR)], 0.0, 0.05); v2 = fade(x[int((split + pre) * SR):], 0.05, 0.08)
voice = np.zeros(N)
put(voice, v1 + np.pad(fftconvolve(v1, IR)[:len(v1)], 0) * db(-20), off1 - pre)
put(voice, v2 + fftconvolve(v2, IR)[:len(v2)] * db(-20), split + pre + off2 - pre)
# ---- room: very low, from nothing on the cut ----
r = load("../hook/src/fs-635732_612689.mp3", 70.0, END + 0.5)
r = hp(r, 130)
for f0 in (200, 300):
    b, a = iirnotch(f0, 8, SR); r = lfilter(b, a, r)
r = lp(np.pad(r, (0, max(0, N - len(r))))[:N], 6000)
room = r / rms(r) * db(SPEECH - 33) * drift(N, 1.5, 1.6, 72) * np.clip(tt / 0.4, 0, 1)
endf = np.cos(np.clip((tt - PIC) / TAIL, 0, 1) * np.pi / 2)
stems = {"voice-mummy": np.stack([voice, voice], 1) * endf[:, None], "beds": np.stack([room, room * 0.97], 1) * endf[:, None]}

os.makedirs("stems/r9", exist_ok=True)
def write(path, a, codec="pcm_s24le"):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f64le", "-ar", str(SR), "-ac", "2", "-i", "-",
                    "-c:a", codec, path], input=a.astype(np.float64).tobytes(), check=True)
def limit(pi, po):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", pi, "-af",
                    "aresample=192000,alimiter=limit=0.8035:attack=1:release=150:asc=1:level=0:latency=1,aresample=48000",
                    "-c:a", "pcm_s24le", po], check=True)
def lufs(path):
    r_ = subprocess.run(["ffmpeg", "-nostats", "-i", path, "-af", "ebur128=peak=true", "-f", "null", "-"],
                        capture_output=True, text=True).stderr
    tail = r_[r_.rfind("Summary:"):]
    return float(tail.split("I:")[1].split("LUFS")[0]), float(tail.split("Peak:")[1].split("dBFS")[0])
mix0 = sum(stems.values()); gain = 7.0
for it in range(6):
    write("stems/r9/_pre.wav", (mix0 * db(gain))[: int(END * SR)], "pcm_f32le")
    limit("stems/r9/_pre.wav", "stems/r9/_lim.wav")
    I, P = lufs("stems/r9/_lim.wav")
    print("  master %.2f dB > %.2f LUFS, true peak %.2f dBFS" % (gain, I, P))
    if abs(I - TARGET_LUFS) < 0.2: break
    gain += TARGET_LUFS - I
for k, a_ in stems.items(): write(f"stems/r9/{k}.wav", (a_ * db(gain))[: int(END * SR)], "pcm_f32le")
os.replace("stems/r9/_lim.wav", "scene7-r9.wav"); os.remove("stems/r9/_pre.wav")
T = dict(LT["times"]); T["smile"] = 75 / FPS; T["cu"] = 92 / FPS; T["hold"] = 193 / FPS
meta = dict(version="scene 7 r9 (BUILD-R9-BRIEF.md)", length_s=END, picture_end_s=PIC, tail_s=TAIL, fps=FPS,
            master_db=round(gain, 2), lufs=I, true_peak_dbfs=P, times=T, split_speech_s=round(split, 3),
            lines=[dict(key="s7 beta", text="Beta...?", at=ps[1][0], end=ps[1][1]),
                   dict(key="s7 ungli", text="Abhi toh daanta bhi nahi... ungli kyun hata li?", at=ps[2][0], end=ps[3][1])],
            sources=dict(room="fs-635732 (hook src, file 70 s on)"),
            files=dict(mix="scene7-r9.wav", stems={k: f"stems/r9/{k}.wav" for k in stems}))
json.dump(meta, open("scene7-r9.json", "w"), indent=1)
print(json.dumps(T))
