"""Loud events in a file: python onsets.py file [start] [dur] [hop_ms] -> times where the level jumps, and a coarse envelope."""
import numpy as np, subprocess, sys
p = sys.argv[1]; a = float(sys.argv[2]) if len(sys.argv) > 2 else 0; d = float(sys.argv[3]) if len(sys.argv) > 3 else 30
hop = float(sys.argv[4]) / 1000 if len(sys.argv) > 4 else 0.05
x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", str(a), "-t", str(d), "-i", p, "-ac", "1", "-ar", "48000", "-f", "f32le", "-"], capture_output=True).stdout, np.float32).astype(float)
h = int(hop * 48000); e = 20 * np.log10(np.array([np.sqrt(np.mean(x[i:i + h] ** 2)) for i in range(0, len(x) - h, h)]) + 1e-9)
on = [round(a + i * hop, 2) for i in range(2, len(e)) if e[i] - min(e[i - 2:i]) > 10 and e[i] > e.max() - 30]
print(p.split("/")[-1], f"peak {e.max():.0f} dB; onsets:", on[:40])
print("   env:", " ".join(f"{v:.0f}" for v in e[:: max(1, int(0.1 / hop))]))
