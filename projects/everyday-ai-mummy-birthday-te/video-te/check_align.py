"""Check each beat file sits at its posted_start in the final dub: best lag (ms) of the beat against the dub minus the bed."""
import json, sys, subprocess
import numpy as np
def load(p, sr=8000):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(r, np.float32)
dub, bed, js = sys.argv[1], sys.argv[2], sys.argv[3]
sys.path.insert(0, "video-te"); import build_te as b
v = load(dub) - load(bed)[:len(load(dub))] if True else None
for bid, spk, w, t in b.load_beats(js):
    x = load(str(w)); i0 = int(t * 8000)
    best = max(range(-800, 801, 8), key=lambda L: float(np.dot(v[max(0, i0 + L):i0 + L + len(x)][:len(x)], x[:len(v[max(0, i0 + L):i0 + L + len(x)])])))
    print(bid, spk, "lag ms", best / 8)
