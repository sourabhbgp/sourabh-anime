"""Fix 1 (TECH #8): Maa's hands slide out from under the bundle (one in-between, 05-slide.png) between grip2 and drop.
Her hands and wrists only, from the Codex in-between r-slide.png, pasted on BOY's final 05-grip2.png; his hands kept."""
import sys
sys.path.insert(0, "projects/reel13-story-copy/s1anim/tools-b")
import comp  # noqa: E402
from PIL import Image  # noqa: E402
import numpy as np  # noqa: E402
D = "projects/reel13-story-copy/s3anim/shots/05"
F = "projects/reel13-story-copy/s3anim/fix1/hands05"
ZONE = [[300, 1205, 640, 1430], [600, 1200, 770, 1560]]
comp.patch(f"{D}/05-grip2.png", f"{F}/r-slide.png", ZONE, f"{F}/p-slide.png", thr=16, grow=6)
B = np.asarray(Image.open(f"{D}/05-grip2.png").convert("RGB"), np.float32)
q = np.asarray(Image.open(f"{F}/p-slide.png").convert("RGBA"), np.float32)
a = q[..., 3:4] / 255
Image.fromarray(np.uint8(np.clip(B * (1 - a) + q[..., :3] * a + 0.5, 0, 255))).save(f"{D}/05-slide.png")
print("ok")
