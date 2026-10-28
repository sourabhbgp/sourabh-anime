"""Frozen-look grade with a real character cut-out (replaces the ChatGPT grey map): skytnt/anime-seg (isnetis.onnx,
Apache-2.0) cuts out every character; the shapes touching the hero box are the hero, everything else (other people,
background) goes grey, cooler and darker (same grade as grade_frozen.py). Our own pixels only.
Usage: grade_seg.py <our.png> <out.png> x0,y0,x1,y1   (a box that holds part of the hero and no one else)"""
import sys
import numpy as np
import onnxruntime as ort
from huggingface_hub import hf_hub_download
from PIL import Image, ImageFilter
from scipy import ndimage

src, out, box = sys.argv[1], sys.argv[2], [int(v) for v in sys.argv[3].split(",")]
# optional: ex=x0,y0,x1,y1 (always grey: another person the cut-out joined to him); noskin (keep only his clothes and hair)
EX = [[int(v) for v in a[3:].split(",")] for a in sys.argv[4:] if a.startswith("ex=")]
NOSKIN = "noskin" in sys.argv[4:]
ours = Image.open(src).convert("RGB")
W, H = ours.size
S = 1024
k = S / max(W, H)
w, h = int(W * k), int(H * k)
pad = np.zeros((S, S, 3), np.float32)
py, px = (S - h) // 2, (S - w) // 2
pad[py:py + h, px:px + w] = np.asarray(ours.resize((w, h), Image.LANCZOS)).astype(np.float32) / 255
sess = ort.InferenceSession(hf_hub_download("skytnt/anime-seg", "isnetis.onnx"), providers=["CPUExecutionProvider"])
m = sess.run(None, {sess.get_inputs()[0].name: pad.transpose(2, 0, 1)[None]})[0][0, 0][py:py + h, px:px + w]
m = np.asarray(Image.fromarray((np.clip(m, 0, 1) * 255).astype(np.uint8)).resize((W, H), Image.BILINEAR)).astype(float) / 255
lab, n = ndimage.label(m > 0.5)
x0, y0, x1, y1 = box
ids = set(np.unique(lab[y0:y1, x0:x1])) - {0}
hero = m * np.isin(lab, list(ids)) if ids else m * 0
for x0e, y0e, x1e, y1e in EX:
    hero[y0e:y1e, x0e:x1e] = 0
if NOSKIN:  # his visible parts are only the navy/mustard shirt and black hair: anything else (her skin, saree) goes grey
    hv = np.asarray(ours.convert("HSV")).astype(float) / 255
    cloth = ((hv[..., 0] > 0.55) & (hv[..., 0] < 0.75) & (hv[..., 1] > 0.25)) | ((hv[..., 0] > 0.08) & (hv[..., 0] < 0.16) & (hv[..., 1] > 0.5)) | (hv[..., 2] < 0.18)
    cloth = ndimage.binary_closing(cloth, iterations=3)
    hero = hero * cloth
mk = np.asarray(Image.fromarray((hero * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1))).astype(float)[..., None] / 255
o = np.asarray(ours).astype(float)
# his hair is black: dark brown pixels on the hero (hair sheen) lose most of their colour; skin and navy are untouched
hsv = np.asarray(ours.convert("HSV")).astype(float) / 255
brownish = ((hsv[..., 0] < 0.12) | (hsv[..., 0] > 0.95)) & (hsv[..., 1] > 0.2)
skin_near = ndimage.binary_dilation(brownish & (hsv[..., 2] > 0.65), iterations=15)  # face/arms: their shading stays
skin_close = ndimage.binary_dilation(brownish & (hsv[..., 2] > 0.65), iterations=6)  # the hairline shadow stays skin
outer = ndimage.distance_transform_edt(hero > 0.5) < 60  # the sheen sits on the outer hair tips, never inside the face
hair = (hero > 0.5) & brownish & (((hsv[..., 2] < 0.42) & ~skin_close) | ((hsv[..., 2] < 0.62) & ~skin_near & outer))
lum = (o[..., 0] * 0.3 + o[..., 1] * 0.59 + o[..., 2] * 0.11)[..., None]
o = np.where(hair[..., None], lum + (o - lum) * 0.25, o)
g = (o[..., 0] * 0.3 + o[..., 1] * 0.59 + o[..., 2] * 0.11)[..., None]
# Sourabh 2026-10-28: lighter NEUTRAL grey, the same level in every frozen cut: the frozen pixels are scaled so their
# mean lands at TARGET (gain limited so a dark shot stays dark-ish and a bright one is not crushed)
TARGET = 120.0
fz = (mk[..., 0] < 0.5)
gain = float(np.clip(TARGET / max(g[..., 0][fz].mean(), 1), 0.85, 2.0)) if fz.any() else 1.0
grey = np.clip(g * gain * [1.0, 1.0, 1.01], 0, 255)
Image.fromarray(np.clip(o * mk + grey * (1 - mk), 0, 255).astype(np.uint8)).save(out)
Image.fromarray((m * 255).astype(np.uint8)).resize((W // 4, H // 4)).save(out.replace(".png", "-allmask.png"))
Image.fromarray((hero * 255).astype(np.uint8)).resize((W // 4, H // 4)).save(out.replace(".png", "-mask.png"))
print(out, "shapes", n, "hero", sorted(ids))
