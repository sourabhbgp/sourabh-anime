"""Fix 2, S3-07 (VISUAL #9 + the +1.0 s hold): the same drawings as work-b/tools/s07.py at the new timing (cut 22.5,
squeak 23.7), but the boy's silhouette crosses RIGHT to LEFT, toward the door at the left that he then pulls shut
(it used to leave to the right while the door closed from the left). Same figure, same twos, same easing (a little
faster as he passes the lens), out of frame 1.5 s after the cut; the plate's door until the squeak, door1 after.
Usage (repo root): .venv-parler/bin/python projects/reel13-story-copy/s3anim/fix2/sil07.py"""
import sys
from pathlib import Path

sys.argv = [sys.argv[0], "import"]
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "work-b/tools"))
import s07 as S  # noqa: E402  (builds the drawings D and the old left-to-right timeline at the new timing)

D = {k: v for k, v in S.D.items() if not k.startswith("07-s")}
X_START, X_END = S.W - 20 - S.FW, -S.FW - 10          # figure's left edge: mostly in frame at the right, gone at the left
TL = []
n = int(round((S.CROSS[1] - S.CROSS[0]) * 15))
for i in range(n + 1):
    t = S.CROSS[0] + i * 2 / 30
    u = i / n
    x = X_START + (X_END - X_START) * (u ** 1.15)
    base = "07-plate" if t < S.SQUEAK - 1e-3 else "07-door1"
    name = f"07-s{i:02d}"
    D[name] = S.with_sil(D[base], x)
    TL.append((name, round(t, 3)))
TL += [t for t in S.TL if not t[0].startswith("07-s")]
seq = S.write_shot("07", D, TL)
print(len(seq), "entries; cut", S.T0, "squeak", S.SQUEAK, "cross", S.CROSS, "blink", S.BLINK)
for e in seq[:3] + seq[-6:]:
    print(e)
