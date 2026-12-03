"""Fix 1 (Sourabh's note): S3-06a with Maa's LEFT hand on the boy's cheek. The Codex edit r-plate-a.png pasted onto
the current plate only where it changed, inside her body and his cheek/jaw (his eye box and her head excluded).
Writes fix1/lefthand/plate-new.png (the board plate is replaced only after BOY-FIX-DONE)."""
import sys
sys.path.insert(0, "projects/reel13-story-copy/s1anim/tools-b")
import comp  # noqa: E402
from PIL import Image  # noqa: E402
import numpy as np  # noqa: E402
F = "projects/reel13-story-copy/s3anim/fix1/lefthand"
base = sys.argv[1] if len(sys.argv) > 1 else f"{F}/plate-in.png"
ZONE = [[150, 816, 941, 1672], [150, 735, 235, 816], [325, 735, 560, 816]]
comp.patch(base, f"{F}/r-plate-a.png", ZONE, f"{F}/p-plate.png", thr=14, grow=8)
B = np.asarray(Image.open(base).convert("RGB"), np.float32)
q = np.asarray(Image.open(f"{F}/p-plate.png").convert("RGBA"), np.float32)
a = q[..., 3:4] / 255
Image.fromarray(np.uint8(np.clip(B * (1 - a) + q[..., :3] * a + 0.5, 0, 255))).save(f"{F}/plate-new.png")
print("ok")
