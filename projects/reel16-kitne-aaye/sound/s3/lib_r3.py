"""Round 3 of scenes 4 and 5 (scene 3 stays s3-r2): lib345 with new file names (s*-r3.wav, stems-r3/). Older files are never written."""
from lib345 import *
import lib345
from scipy.signal import butter, sosfiltfilt, lfilter
from scipy.ndimage import gaussian_filter1d
class Scene3(Scene):
    def write(s):
        os.makedirs("stems-r3", exist_ok=True); V, F, B = sum(s.lines.values()), sum(s.fx.values()), sum(s.beds.values()); parts = {"voice": V, "effects": F, "room": B}
        if s.mus is not None: parts["music"] = s.mus
        def out(n, x):
            y = limit(x)[:s.NE]; k = 96
            if s.name == "s5": y[-k:] *= np.linspace(1, 0, k)[:, None]
            sf.write(n, np.round(np.clip(y, -1, 1 - 2 ** -23) * 2 ** 23) / 2 ** 23, SR, subtype="PCM_24"); print(n, "len %.2f LUFS %.1f peak before limiter %.1f" % (len(y) / SR, I(y), 20 * np.log10(np.abs(x[:s.NE]).max())))
        nm = V + F + B; out(f"{s.name}-r3.wav", nm + (s.mus if s.mus is not None else 0)); out(f"{s.name}-r3-nomusic.wav", nm)
        for n, x in {**parts, **{"line-" + k: v for k, v in s.lines.items()}, **{"fx-" + k: v for k, v in s.fx.items()}, **{"bed-" + k: v for k, v in s.beds.items()}}.items(): sf.write(f"stems-r3/{n}.wav", x[:s.NE].astype("float32"), SR, subtype="FLOAT")
def kcurve(x, sec):
    y = pl.Meter(SR); z = x.copy()
    for f in y._filters.values(): z = lfilter(f.b, f.a, z, axis=0) * f.passband_gain
    p = (z ** 2).sum(1); n = len(p) // 480; return -.691 + 10 * np.log10(gaussian_filter1d(p[:n * 480].reshape(n, 480).mean(1), sec * 40, mode="nearest") + 1e-10)
def piano(a, d):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{a:.4f}", "-t", f"{d:.4f}", "-i", f"{HERE}/../music/src/schubert-d959-andantino-pitman.flac", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return sosfiltfilt(butter(2, 90, "high", fs=SR, output="sos"), np.frombuffer(r, np.float32).reshape(-1, 2).astype(float), axis=0)
# ---- one piece of music for scenes 4 AND 5, in scene 4 seconds (scene 5 zero = 17.5): file 49.87 at 5.80 to 63.54 at 19.47, then, under the snap, on from 78.41
T0, VS, LEAVE, GO, Z5 = 5.80, -12.9, 63.54, 78.41, 17.5
DRAWN = [(0, -18), (7.1, -18), (7.45, -21), (13.3, -21), (13.9, -20), (16.0, -20), (18.8, -28), (20.8, -28), (23.6, -23), (60, -23)]
def long_music(end=Z5 + 16.9 + 4):
    n = round(end * SR); f0 = 49.87 - .012; x = .20; tj = T0 + LEAVE - 49.87 - .03                                   # the crossfade (0.20 s) is over 0.03 s before the note
    A = piano(f0, tj - T0 + .012 + .02); A[:480] *= np.linspace(0, 1, 480)[:, None]; C = piano(GO - .03 - x, end - tj + x + .05); y = np.zeros((n, 2)); i = round((T0 - .012) * SR); j = round((tj - x) * SR); q = round(x * SR); w = np.linspace(0, np.pi / 2, q)[:, None]
    A = A[:j + q - i].copy(); A[-q:] *= np.cos(w); C = C[:n - j].copy(); C[:q] *= np.sin(w); y[i:i + len(A)] += A; y[j:j + len(C)] += C
    tt = np.arange(n // 480) / 100; on = tt > 5.9; ts, vs = zip(*DRAWN); want = np.interp(tt, ts, vs); want = np.where(tt > 14, gaussian_filter1d(want, 30), want); z = y.copy()
    for k in range(5):
        e = VS + want - kcurve(z, 1.0)[:len(tt)]; e = np.interp(tt, tt[on], e[on]); z = z * db(np.interp(np.arange(n) / SR, tt, gaussian_filter1d(e, 30, mode="nearest") * (1 if k == 0 else .8)))[:, None]
    return z
