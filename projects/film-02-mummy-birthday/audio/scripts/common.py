"""Shared helpers for the Film 02 audio build (numpy timeline, ffmpeg for decode and filters).
All audio inside the build is float32, 48 kHz, stereo, shape (n, 2)."""
import json, os, subprocess, hashlib
import numpy as np

SR = 48000
HERE = os.path.dirname(os.path.abspath(__file__))
AUDIO = os.path.dirname(HERE)                                   # projects/film-02-mummy-birthday/audio
ROOT = os.path.abspath(os.path.join(AUDIO, "../../.."))         # repo root
OLD = os.path.join(ROOT, "projects/everyday-ai-mummy-birthday-hi")
DT = os.path.join(ROOT, "projects/film-01-do-thaliyan/media/sound/s1/src/freesound")
FS = os.path.join(AUDIO, "src/freesound")
MUS = os.path.join(AUDIO, "src/music")
CACHE = os.path.join(AUDIO, "build/cache")
os.makedirs(CACHE, exist_ok=True)


def decode(path, chain="", start=None, dur=None):
    """Decode any file to (n, 2) float32 at 48 kHz, optional trim (seconds) and ffmpeg filter chain.
    Cached by arguments so re-runs are fast."""
    key = hashlib.md5(json.dumps([os.path.abspath(path), os.path.getmtime(path), chain, start, dur]).encode()).hexdigest()
    cp = os.path.join(CACHE, key + ".npy")
    if os.path.exists(cp):
        return np.load(cp)
    pre = "aformat=sample_rates=48000:channel_layouts=stereo"
    trim = ""
    if start is not None or dur is not None:
        s = start or 0.0
        trim = f",atrim=start={s}" + (f":duration={dur}" if dur is not None else "") + ",asetpts=PTS-STARTPTS"
    af = pre + trim + ("," + chain if chain else "")
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-af", af, "-ar", str(SR), "-ac", "2", "-f", "f32le", "-"],
                       capture_output=True, check=True).stdout
    x = np.frombuffer(r, np.float32).reshape(-1, 2).copy()
    np.save(cp, x)
    return x


def filt(x, chain):
    """Run an array through an ffmpeg filter chain (same length out is not guaranteed: caller trims)."""
    r = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", chain,
                        "-ar", str(SR), "-ac", "2", "-f", "f32le", "-"], input=x.astype(np.float32).tobytes(),
                       capture_output=True, check=True).stdout
    return np.frombuffer(r, np.float32).reshape(-1, 2).copy()


def write(path, x, bits=24):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    codec = {16: "pcm_s16le", 24: "pcm_s24le", 32: "pcm_f32le"}[bits]
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", codec, path],
                   input=x.astype(np.float32).tobytes(), check=True)


def db(g):
    return 10 ** (g / 20)


def fades(x, fin=0.0, fout=0.0, curve="qsin"):
    """Apply fade in / out (seconds) in place on a copy."""
    x = x.copy()
    n = len(x)
    for d, rev in ((fin, False), (fout, True)):
        k = min(n, int(d * SR))
        if k <= 0:
            continue
        t = np.linspace(0, 1, k, endpoint=False)
        g = np.sin(t * np.pi / 2) if curve == "qsin" else t
        if rev:
            x[n - k:] *= g[::-1, None]
        else:
            x[:k] *= g[:, None]
    return x


def place(buf, x, t, gain=1.0):
    """Add x into buf at time t (seconds)."""
    i = int(round(t * SR))
    if i < 0:
        x = x[-i:]
        i = 0
    j = min(len(buf), i + len(x))
    if j > i:
        buf[i:j] += x[:j - i] * gain


def make_ir(rt60, seed, length=None, lp=6000, pre=0.008):
    """Synthesized small-room impulse response (decorrelated stereo noise, exponential decay, low-passed)."""
    from scipy.signal import lfilter
    length = length or rt60 * 1.2
    n = int(length * SR)
    rng = np.random.default_rng(seed)
    t = np.arange(n) / SR
    ir = rng.standard_normal((n, 2)) * np.exp(-6.91 * t / rt60)[:, None]
    a = np.exp(-2 * np.pi * lp / SR)
    ir = lfilter([1 - a], [1, -a], ir, axis=0)
    ir = np.concatenate([np.zeros((int(pre * SR), 2)), ir])
    ir /= np.sqrt((ir ** 2).sum(axis=0, keepdims=True))
    return ir.astype(np.float32)


def convolve(x, ir):
    from scipy.signal import fftconvolve
    y = np.stack([fftconvolve(x[:, c], ir[:, c])[:len(x) + len(ir)] for c in range(2)], axis=1)
    return y.astype(np.float32)


def lufs(path_or_x):
    """Integrated loudness and true peak via ffmpeg ebur128."""
    if isinstance(path_or_x, np.ndarray):
        tmp = os.path.join(CACHE, "_lufs.wav"); write(tmp, path_or_x, 32); path = tmp
    else:
        path = path_or_x
    out = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-af", "ebur128=peak=true", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    I = float(out.split("Integrated loudness:")[1].split("I:")[1].split("LUFS")[0])
    TP = float(out.split("True peak:")[1].split("Peak:")[1].split("dBFS")[0])
    return I, TP


def short_term(x, win=3.0, hop=0.5):
    """Short-term loudness series (K-weighted approximation via ffmpeg ebur128 metadata is slow; use a K-filter here)."""
    from scipy.signal import lfilter
    # K-weighting (BS.1770) biquads at 48 kHz
    b1, a1 = [1.53512485958697, -2.69169618940638, 1.19839281085285], [1.0, -1.69065929318241, 0.73248077421585]
    b2, a2 = [1.0, -2.0, 1.0], [1.0, -1.99004745483398, 0.99007225036621]
    y = lfilter(b2, a2, lfilter(b1, a1, x, axis=0), axis=0)
    p = (y ** 2).sum(axis=1)
    w, h = int(win * SR), int(hop * SR)
    c = np.concatenate([[0], np.cumsum(p)])
    ts, vals = [], []
    for i in range(0, max(1, len(p) - w), h):
        m = (c[i + w] - c[i]) / w
        ts.append(i / SR); vals.append(-0.691 + 10 * np.log10(m + 1e-12))
    return np.array(ts), np.array(vals)


def band_rms_db(x, lo=300, hi=4000):
    from scipy.signal import butter, sosfilt
    sos = butter(4, [lo, hi], btype="band", fs=SR, output="sos")
    y = sosfilt(sos, x.mean(axis=1))
    return 10 * np.log10(np.mean(y ** 2) + 1e-12)
