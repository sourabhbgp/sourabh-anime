"""Kid rig parts from the art (originals untouched). All head parts stay on the 1254x1254 head canvas.

  head.png        head without the collar piece (cut under the chin) and without the top of the hair curl
  curl.png        the hair curl alone (rotates about its root, 768,195)
  face-mask.png   the skin of the face only: the SVG eyes are masked by it, so hair falls over them as drawn
  head-rim-r.png  thin edge of the head on the picture-right side (warm door light), -l = left side (moon)
  body-rim-r.png  the same for the torso
  arm-plain.png   forearm + open hand only (sleeve cut off; the joint hides under the blanket)
  arm-phone.png   forearm + hand + phone only
Run from showcase/video with the .venv-parler python.
"""
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi

A = "../art/"


def load(n):
    return np.array(Image.open(A + n).convert("RGBA")).astype(np.float32)


def save(arr, n):
    Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGBA").save("assets/" + n, optimize=True)
    print(n)


def poly_mask(shape, pts):
    m = Image.new("L", (shape[1], shape[0]), 0)
    ImageDraw.Draw(m).polygon(pts, fill=255)
    return np.array(m) > 0


def rim(alpha, dx, k=16, blur=1.6):
    """Edge band of a shape on the side the light comes from (dx=+1: light from picture-right)."""
    a = alpha / 255.0
    sh = np.roll(a, -dx * k, axis=1)
    if dx > 0: sh[:, -k:] = 0
    else: sh[:, :k] = 0
    r = np.clip(a - sh, 0, 1) * a
    r = ndi.gaussian_filter(r, blur)
    out = np.zeros(alpha.shape + (4,), np.float32)
    out[..., :3] = 255
    out[..., 3] = np.clip(r * 1.25, 0, 1) * 255
    return out


# ---------------- head ----------------
h = load("kid-head-blank.png")
H, W = h.shape[:2]
yy, xx = np.mgrid[0:H, 0:W]
h[yy > 1053, 3] = 0                                   # collar piece and neck go; the body brings its own
curl_poly = [(620, 0), (830, 0), (830, 150), (803, 188), (790, 203), (748, 203), (737, 170), (700, 125), (620, 105)]
cm = poly_mask(h.shape, curl_poly)
curl = h.copy(); curl[~cm, 3] = 0
head = h.copy(); head[cm & (yy < 172), 3] = 0         # the root (172..203) stays on the head too: no gap when it swings
save(head, "head.png"); save(curl, "curl.png")

rgb = h[..., :3]
skin = np.array([248, 164, 112], np.float32)
near = (np.abs(rgb - skin).max(axis=2) < 46) & (h[..., 3] > 200)
near |= ((rgb[..., 0] > 200) & (rgb[..., 1] > 70) & (rgb[..., 1] < 175) & (rgb[..., 2] > 60) & (rgb[..., 2] < 150) & (h[..., 3] > 200))  # blush
lab, n = ndi.label(near)
face = lab == lab[800, 480]
face = ndi.binary_closing(face, iterations=6) | face
face = ndi.binary_fill_holes(face)                    # nose, blush strokes
face = ndi.binary_dilation(face, iterations=3) & (yy < 1050)
fm = np.zeros_like(h); fm[..., :3] = 255
fm[..., 3] = np.clip(ndi.gaussian_filter(face.astype(np.float32), 1.0) * 1.6 - 0.3, 0, 1) * 255
save(fm, "face-mask.png")
print("face bbox", np.argwhere(face).min(0)[::-1], np.argwhere(face).max(0)[::-1])

save(rim(head[..., 3], +1), "head-rim-r.png")
save(rim(head[..., 3], -1), "head-rim-l.png")

# ---------------- body ----------------
b = load("kid-body-sit.png")
save(b, "body.png")
save(rim(b[..., 3], +1, k=22), "body-rim-r.png")
save(rim(b[..., 3], -1, k=22), "body-rim-l.png")

# ---------------- arms ----------------
ap = load("kid-arm-plain.png")
yy, xx = np.mgrid[0:ap.shape[0], 0:ap.shape[1]]
ap[yy < 520, 3] = 0
save(ap, "arm-plain.png")

ph = load("kid-arm-phone.png")
p1 = np.array([725, 455], np.float32); nrm = np.array([-140, 260], np.float32); nrm /= np.linalg.norm(nrm)
side = (xx - p1[0]) * nrm[0] + (yy - p1[1]) * nrm[1]
ph[side < 8, 3] = 0
save(ph, "arm-phone.png")
for n in ("arm-plain.png", "arm-phone.png", "head.png", "curl.png"):
    print(n, Image.open("assets/" + n).getbbox())
