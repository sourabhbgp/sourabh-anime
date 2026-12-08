"""Shared helpers for the r10 scene mixes (sound/s8|s9|s10/mix_sN_r10.py): the same functions scene 5 r9 defines
inline (load, filters, fades, drift, room IR, stereo Bus, the scene limiter/LUFS loop). Nothing here changes a level rule.
"""
import json, os, subprocess
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve

SR, FPS = 48000, 30
SPEECH, TARGET_LUFS = -20.0, -14.0


def load(name, start=0.0, dur=None):
    cmd = ["ffmpeg", "-v", "error", "-ss", str(start)] + (["-t", str(dur)] if dur else []) + \
          ["-i", name, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, np.float32).astype(np.float64)
def lp(x, f, o=2): return sosfilt(butter(o, f, "low", fs=SR, output="sos"), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, "high", fs=SR, output="sos"), x)
def bp(x, a, b, o=4): return sosfilt(butter(o, [a, b], "band", fs=SR, output="sos"), x)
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
def wet(x, ir, g): return fftconvolve(x, ir)[: len(x)] * db(g)
def tone(freqs, dur, amp=1.0):
    t_ = np.arange(int(dur * SR)) / SR
    return fade(sum(np.sin(2 * np.pi * f * t_) for f in freqs) * amp, 0.01, 0.02)
def phone(x):
    y = bp(x, 320, 3300, 4); pk = np.abs(y).max(); return np.tanh(2.0 * y / pk) * pk
def speech_norm(x, rel=1.0):
    act = x[np.abs(x) > 0.02 * np.abs(x).max()]; return hp(x, 80) / rms(act) * db(SPEECH + rel)
def phone_voice(x):
    """the far side of a call: as scene 5 r9 (320-3300 Hz, light saturation, -1.5 dB)"""
    y = speech_norm(x); y = bp(y, 320, 3300, 4); y = np.tanh(2.0 * y / np.abs(y).max()) / np.tanh(2.0) * np.abs(y).max()
    return y / rms(y[np.abs(y) > 0.02 * np.abs(y).max()]) * db(SPEECH + 1.0 - 1.5)


class Scene:
    def __init__(self, end, pad=0.3):
        self.END = end; self.N = int((end + pad) * SR); self.tt = np.arange(self.N) / SR
    def padn(self, x): return np.pad(x, (0, max(0, self.N - len(x))))[:self.N]
    def win(self, t0, t1, fi, fo):
        up = np.sin(np.clip((self.tt - t0) / max(fi, 1e-3), 0, 1) * np.pi / 2)
        dn = np.cos(np.clip((self.tt - (t1 - max(fo, 0.006))) / max(fo, 0.006), 0, 1) * np.pi / 2)
        return up * dn
    def bus(self): return Bus(self.N)


class Bus:
    def __init__(self, n): self.N = n; self.L = np.zeros(n); self.R = np.zeros(n)
    def put(self, x, t, pan=0.0):
        i = int(round(t * SR))
        if i < 0: x = x[-i:]; i = 0
        x = x[: max(0, self.N - i)]; a = (pan + 1) * np.pi / 4
        self.L[i:i + len(x)] += x * np.cos(a); self.R[i:i + len(x)] += x * np.sin(a)
    def put_st(self, l, r): self.L += l[:self.N]; self.R += r[:self.N]
    def arr(self): return np.stack([self.L, self.R], 1)


def write(path, a, codec="pcm_s24le"):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f64le", "-ar", str(SR), "-ac", "2", "-i", "-",
                    "-c:a", codec, path], input=a.astype(np.float64).tobytes(), check=True)
def limit(pi, po):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", pi, "-af",
                    "aresample=192000,alimiter=limit=0.8035:attack=1:release=150:asc=1:level=0:latency=1,aresample=48000",
                    "-c:a", "pcm_s24le", po], check=True)
def lufs(path):
    r = subprocess.run(["ffmpeg", "-nostats", "-i", path, "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    tail = r[r.rfind("Summary:"):]
    return float(tail.split("I:")[1].split("LUFS")[0]), float(tail.split("Peak:")[1].split("dBFS")[0])


def finish(stems, end, name, meta):
    """scene master to -14 LUFS (as scene 5 r9), stems at the master gain into stems/r10/, <name>.wav + .json"""
    os.makedirs("stems/r10", exist_ok=True)
    mix0 = sum(stems.values()); gain = 7.0
    for _ in range(6):
        write("stems/r10/_pre.wav", (mix0 * db(gain))[: int(end * SR)], "pcm_f32le")
        limit("stems/r10/_pre.wav", "stems/r10/_lim.wav")
        I, P = lufs("stems/r10/_lim.wav")
        print("  master %.2f dB > %.2f LUFS, true peak %.2f dBFS" % (gain, I, P))
        if abs(I - TARGET_LUFS) < 0.2: break
        gain += TARGET_LUFS - I
    for k, a_ in stems.items(): write(f"stems/r10/{k}.wav", (a_ * db(gain))[: int(end * SR)], "pcm_f32le")
    os.replace("stems/r10/_lim.wav", name + ".wav"); os.remove("stems/r10/_pre.wav")
    meta.update(length_s=round(end, 4), fps=FPS, master_db=round(gain, 2), lufs=I, true_peak_dbfs=P,
                files={"mix": name + ".wav", "stems": {k: f"stems/r10/{k}.wav" for k in stems}})
    json.dump(meta, open(name + ".json", "w"), indent=1)
    print(json.dumps({k: v for k, v in meta.items() if k != "files"}))
