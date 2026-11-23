"""Silhouette mattes for the E3-03 zoom layers (rembg isnet-anime, as anim/V3/e3_masks.py), written to work/e3-masks/
so the step 1 folder is not touched. Union of key and pose plate. Run: ../../../H/py e3_masks_e.py"""
import os
os.environ.setdefault("U2NET_HOME", os.path.expanduser("~/.rembg"))
from pathlib import Path
import numpy as np
from PIL import Image
from rembg import remove, new_session
HERE = Path(__file__).resolve().parent
FR = HERE.parents[3] / "board/frames"
OUT = HERE / "work/e3-masks"; OUT.mkdir(parents=True, exist_ok=True)
S = new_session("isnet-anime")


def alpha(n):
    return np.asarray(remove(Image.open(FR / f"{n}.png").convert("RGB"), session=S))[..., 3].astype(np.float32) / 255


for key, pose in [("E3-03a", "E3-03a2"), ("E3-03b", "E3-03b2")]:
    m = np.maximum(alpha(key), alpha(pose))
    Image.fromarray((m * 255).astype(np.uint8)).save(OUT / f"{key}-raw.png")
print("ok")
