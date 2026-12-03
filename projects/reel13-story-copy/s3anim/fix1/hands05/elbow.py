"""Fix 1: the hands drawings of 05 had a hard horizontal seam across Maa's elbow at y 1424 (the old hands zone ended at
y 1430 while her raised arm's elbow continued lower; the plate's elbow showed under it). Re-paste the elbow band from
each drawing's own Codex source (diff matte, registered, colour matched), originals kept in fix1/hands05/orig-elbow/."""
import shutil
import sys
from pathlib import Path
sys.path.insert(0, "projects/reel13-story-copy/s1anim/tools-b")
import comp  # noqa: E402
from PIL import Image  # noqa: E402
import numpy as np  # noqa: E402
D = Path("projects/reel13-story-copy/s3anim/shots/05")
F = Path("projects/reel13-story-copy/s3anim/fix1/hands05")
O = Path("projects/reel13-story-copy/s3anim/work-b/out05")
ZONE = [[540, 1400, 790, 1565]]
SRC = {"05-mid12": O / "grip2.png", "05-grip2": O / "grip2.png", "05-drop": O / "drop.png", "05-slide": F / "r-slide.png"}
(F / "orig-elbow").mkdir(exist_ok=True)
for name, src in SRC.items():
    p = D / f"{name}.png"
    if not (F / "orig-elbow" / p.name).exists():
        shutil.copy2(p, F / "orig-elbow" / p.name)
    base = F / "orig-elbow" / p.name
    comp.patch(str(base), str(src), ZONE, str(F / f"pe-{name}.png"), thr=14, grow=5)
    B = np.asarray(Image.open(base).convert("RGB"), np.float32)
    q = np.asarray(Image.open(F / f"pe-{name}.png").convert("RGBA"), np.float32)
    a = q[..., 3:4] / 255
    Image.fromarray(np.uint8(np.clip(B * (1 - a) + q[..., :3] * a + 0.5, 0, 255))).save(p)
print("ok")
