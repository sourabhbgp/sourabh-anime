"""Silhouette mattes for the E3-03 zoom (rembg isnet-anime): her figure in E3-03a/a2 and E3-03b/b2. The zoom keeps
her sharp from the inner drawing and takes the room from the outer one (the redrawn rooms do not match).
Writes e3-masks/<name>.png (union of key and pose plate). Run: ../H/py e3_masks.py"""
import os
os.environ.setdefault("U2NET_HOME", os.path.expanduser("~/.rembg"))
from pathlib import Path
import numpy as np, cv2
from PIL import Image
from rembg import remove, new_session
HERE = Path(__file__).resolve().parent
FR = HERE.parents[1] / "board/frames"
OUT = HERE / "e3-masks"; OUT.mkdir(exist_ok=True)
S = new_session("isnet-anime")

def alpha(n):
    return np.asarray(remove(Image.open(FR / f"{n}.png").convert("RGB"), session=S))[..., 3].astype(np.float32) / 255

for key, pose in [("E3-03a", "E3-03a2"), ("E3-03b", "E3-03b2")]:
    m = np.maximum(alpha(key), alpha(pose))
    Image.fromarray((m * 255).astype(np.uint8)).save(OUT / f"{key}-raw.png")
