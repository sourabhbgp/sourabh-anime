"""A real eye reflection for S1-02g (Sourabh 2026-10-28: "not a theater screen"): the frozen mother at the pot, taken
from our own grey reflection drawing, made SMALL (about a third of the iris height), bulged like a cornea (barrel
mapping of the reflection layer only, never the frame), FAINT (grey at about 55 percent over the iris), her kitchen
almost gone (anime-seg figure + pot ellipse at full strength, everything else at 10 percent), clipped to the iris.
Usage: eye_reflection.py <eye.png> <reflection_src.png> <out.png> src=x0,y0,x1,y1 pot=cx,cy,rx,ry at=cx,cy h=PX
       iris=cx,cy,r [alpha=0.55] [k=0.18] [bg=0.10]"""
import sys
import numpy as np
import onnxruntime as ort
from huggingface_hub import hf_hub_download
from PIL import Image
from scipy import ndimage as nd
eye_p, src_p, out_p = sys.argv[1:4]; kw = dict(x.split("=") for x in sys.argv[4:])
f = lambda k: [float(v) for v in kw[k].split(",")]
x0, y0, x1, y1 = map(int, f("src")); pcx, pcy, prx, pry = f("pot"); ax, ay = f("at"); h = float(kw["h"])
icx, icy, ir = f("iris"); A = float(kw.get("alpha", 0.55)); K = float(kw.get("k", 0.18)); BG = float(kw.get("bg", 0.10))
eye = np.asarray(Image.open(eye_p).convert("RGB")).astype(np.float32); H, W, _ = eye.shape
src = Image.open(src_p).convert("RGB").crop((x0, y0, x1, y1)); sw, sh = src.size
s = np.asarray(src).astype(np.float32)
# figure mask (anime-seg, Apache-2.0) + the pot
S = 1024; k = S / max(sw, sh); w_, h_ = int(sw * k), int(sh * k); pad = np.zeros((S, S, 3), np.float32)
py, px = (S - h_) // 2, (S - w_) // 2; pad[py:py + h_, px:px + w_] = np.asarray(src.resize((w_, h_), Image.LANCZOS)) / 255
sess = ort.InferenceSession(hf_hub_download("skytnt/anime-seg", "isnetis.onnx"), providers=["CPUExecutionProvider"])
m = sess.run(None, {sess.get_inputs()[0].name: pad.transpose(2, 0, 1)[None]})[0][0, 0][py:py + h_, px:px + w_]
m = np.asarray(Image.fromarray((np.clip(m, 0, 1) * 255).astype(np.uint8)).resize((sw, sh), Image.BILINEAR)).astype(np.float32) / 255
yy, xx = np.mgrid[0:sh, 0:sw].astype(np.float32)
pot = (((xx - (pcx - x0)) / prx) ** 2 + ((yy - (pcy - y0)) / pry) ** 2 < 1).astype(np.float32)
mask = np.clip(np.maximum(m, pot), 0, 1); mask = nd.gaussian_filter(mask, 3)
mask = BG + (1 - BG) * mask
grey = s @ np.array([0.3, 0.59, 0.11], np.float32)
# scale to the target height
sc = h / sh; tw, th = int(sw * sc), int(sh * sc)
grey = np.asarray(Image.fromarray(grey).resize((tw, th), Image.LANCZOS)); mask = np.asarray(Image.fromarray(mask).resize((tw, th), Image.LANCZOS))
# place with a cornea bulge: output pixel -> layer pixel through a barrel map about the iris centre
Y, X = np.mgrid[0:H, 0:W].astype(np.float32)
dx, dy = (X - icx) / ir, (Y - icy) / ir; r2 = dx * dx + dy * dy
scale = 1 + K * r2                                             # the edge of the cornea squeezes the picture
ux, uy = icx + (X - icx) * scale, icy + (Y - icy) * scale       # undistorted position
lx, ly = ux - (ax - tw / 2), uy - (ay - th / 2)                 # into the layer
inside = (lx >= 0) & (lx < tw - 1) & (ly >= 0) & (ly < th - 1)
gl = nd.map_coordinates(grey, [ly, lx], order=1, mode="constant", cval=0)
ml = nd.map_coordinates(mask, [ly, lx], order=1, mode="constant", cval=0) * inside
# soft fade at the layer's own edges, clip to the iris disc
ex = np.minimum(np.minimum(lx, tw - lx), np.minimum(ly, th - ly)); ml *= np.clip(ex / float(kw.get("fade", 40)), 0, 1) ** 1.5
ml *= np.clip((ir - 6 - np.hypot(X - icx, Y - icy)) / 10, 0, 1)
al = (A * ml)[..., None]
out = eye * (1 - al) + np.repeat(gl[..., None], 3, -1) * al
Image.fromarray(np.clip(out, 0, 255).round().astype(np.uint8)).save(out_p); print(out_p)
