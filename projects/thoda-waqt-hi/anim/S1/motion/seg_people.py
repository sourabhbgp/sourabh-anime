"""Person mattes for every Scene 1 plate (skytnt/anime-seg isnetis.onnx, local, free). Writes work/seg/<plate>.png
(0..255 soft matte, plate size). Used by shots.py: what hides the far and mid rain; never a picture pixel."""
import glob, os, sys
from pathlib import Path
import numpy as np
from PIL import Image
import onnxruntime as ort

HERE = Path(__file__).resolve().parent
PROJ = HERE.parents[2]
MODEL = glob.glob(os.path.expanduser("~/.cache/huggingface/hub/models--skytnt--anime-seg/snapshots/*/isnetis.onnx"))[0]
OUT = HERE / "work" / "seg"


def plate_path(n):
    p = PROJ / "board" / "frames" / f"{n}.png"
    return p if p.exists() else PROJ / "s1-recut" / "frames" / f"{n}.png"   # (shots.seg caches per drawing)


def seg(sess, im, s=1024):
    a = np.asarray(im.convert("RGB"), np.float32) / 255.0
    h, w = a.shape[:2]
    k = s / max(h, w)
    nh, nw = int(h * k), int(w * k)
    r = np.asarray(Image.fromarray((a * 255).astype(np.uint8)).resize((nw, nh), Image.BILINEAR), np.float32) / 255
    pad = np.zeros((s, s, 3), np.float32)
    ph, pw = (s - nh) // 2, (s - nw) // 2
    pad[ph:ph + nh, pw:pw + nw] = r
    m = sess.run(None, {sess.get_inputs()[0].name: pad.transpose(2, 0, 1)[None]})[0][0, 0]
    m = m[ph:ph + nh, pw:pw + nw]
    return Image.fromarray((np.clip(m, 0, 1) * 255).astype(np.uint8)).resize((w, h), Image.BILINEAR)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    sess = ort.InferenceSession(MODEL, providers=["CPUExecutionProvider"])
    for n in sys.argv[1:]:
        seg(sess, Image.open(plate_path(n))).save(OUT / f"{n}.png")
        print(n)
