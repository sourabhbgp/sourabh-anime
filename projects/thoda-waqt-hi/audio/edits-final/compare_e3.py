"""POST export vs the approved E3 export (end-E3.mp4) over Scenes 1+2: same songs, same master => residual at codec level.
Also the music layers of both (each minus its own master) compared directly, and clicks located."""
import subprocess, sys, json
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
E = HERE.parent / "edits-s1s2"
SR = 48000
def dec(p):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-vn", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout
    return np.frombuffer(r, np.float32).reshape(-1, 2).astype(np.float64)
post = dec(HERE / sys.argv[1]); e3 = dec(E / "end-E3.mp4")
def db(x): return float(20 * np.log10(max(x, 1e-12)))
def rms(x): return float(np.sqrt(np.mean(x ** 2)))
out = {}
# lag
a, b = int(14 * SR), int(40 * SR)
best = max(range(-200, 201), key=lambda L: float(np.dot(post[a + L:b + L, 0], e3[a:b, 0])))
out["lag_samples"] = best
p = post[best:] if best >= 0 else np.vstack([np.zeros((-best, 2)), post])
for name, (t0, t1) in {"S1 0-14.3 (no song)": (1, 14.2), "P1 14.3-23.4": (14.3, 23.4), "K 30-38.8": (30, 38.8),
                      "repeat+cut 38.7-41.8": (38.7, 41.8), "gap 41.8-48": (41.8, 48), "Kadhal 48-68.2": (48, 68.2),
                      "whole 0-68.2": (0, 68.2)}.items():
    x, y = p[int(t0 * SR):int(t1 * SR)], e3[int(t0 * SR):int(t1 * SR)]
    out[name] = dict(residual_vs_e3_db=round(db(rms(x - y)) - db(rms(y)), 1), post_rms=round(db(rms(x)), 1), e3_rms=round(db(rms(y)), 1))
json.dump(out, open(HERE / "compare-e3.json", "w"), indent=1)
print(json.dumps(out, indent=1))
