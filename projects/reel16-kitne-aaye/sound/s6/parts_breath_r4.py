"""Softer breaths out for the sleeping child, each over the real room and piano of 0.00 to 1.10. bash run.sh parts_breath_r4.py outdir"""
import sys; O = sys.argv[1]; sys.path.insert(0, "../s3")
from lib345 import *
from scipy.signal import resample
os.chdir(f"{HERE}/../s6"); bed = sum(sf.read(f"stems-r4/{k}.wav")[0] for k in ("room", "music"))[:round(1.3 * SR)]
def breath(f, a, r, lo, hi, L=.95, i=.3, o=.55):
    x = load(f, a, a + L * r + .1); x = band(resample(x, int(len(x) / r)), lo, hi)[:round(L * SR)]; e = np.sqrt(np.convolve(x ** 2, np.ones(4800) / 4800, "same")) + 1e-6; x = x * (np.median(e) / e) ** .6
    w = np.ones(len(x)); p, k = round(i * SR), round(o * SR); w[:p] = np.sin(np.linspace(0, np.pi / 2, p)) ** 2; w[-k:] = np.cos(np.linspace(0, np.pi / 2, k)) ** 2; x = x * w; y = band(x, 300, 3800, 4); return x / np.sqrt(np.convolve(y ** 2, np.ones(9600) / 9600, "same").max())
M, B, G = "src/fs-207116.mp3", "takes/beta-neend-1.mp3", "src/fs-735296.mp3"
for k, a in {"m22": (M, 2.2, 1.5, 250, 1700), "m73": (M, 7.3, 1.5, 250, 1700), "m22hi": (M, 2.2, 1.6, 350, 2600), "m73lo": (M, 7.3, 1.35, 250, 1300), "m22lo": (M, 2.2, 1.35, 250, 1300), "b1": (B, 5.2, 1.2, 250, 2000), "g735": (G, 12.4, 1.0, 250, 2400)}.items():
    x = breath(*a); y = np.zeros(len(bed)); i = round(.05 * SR); y[i:i + len(x)] = x; y = pan(room(y * db(V0 - 19), -10), .28)[:len(bed)]; sf.write(f"{O}/{k}.wav", y, SR); sf.write(f"{O}/{k}-in.wav", y + bed, SR)
