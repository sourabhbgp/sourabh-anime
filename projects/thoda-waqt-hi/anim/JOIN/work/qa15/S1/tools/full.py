"""full.py f1 f2 ... -> full/fNNNN.png (1080x1920), via select on a short window."""
import sys, subprocess
from pathlib import Path
D = Path(__file__).resolve().parents[1]
F = D.parents[2] / "thoda-waqt-S1-S5.mp4"
(D / "full").mkdir(exist_ok=True)
for a in sys.argv[1:]:
    if ":" in a:
        p = [int(v) for v in a.split(":")]; fr = range(p[0], p[1] + 1, p[2] if len(p) > 2 else 1)
    else: fr = [int(a)]
    for f in fr:
        out = D / "full" / f"f{f:04d}.png"
        if out.exists(): continue
        t0 = max(0, f / 24 - 1.0)
        n = f - round(t0 * 24)
        subprocess.run(["ffmpeg", "-v", "error", "-threads", "2", "-ss", f"{t0:.4f}", "-i", str(F), "-vf", f"select=eq(n\\,{n})",
                        "-frames:v", "1", "-y", str(out)], check=True)
print("ok")
