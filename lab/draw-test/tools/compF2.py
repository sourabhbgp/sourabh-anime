"""Test E compositing: stage renders over the room, then stage 3 lighting (rim on the lit edge, frame
gradient, background gradient, soft bloom on highlights, fine grain). Writes 3840 and 1920 full frames,
2160 face crops and E_compare.png."""
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

D = "/Users/sourabh/Desktop/sourabh-anime/lab/draw-test/out/"
E = D + "F2/"
SRC = "/Users/sourabh/Desktop/sourabh-anime/projects/youtube-01-intro/final/art/graded3/S1-03.png"
X0, FACE = 520, (640, 0, 880, 240)
# background: the original with only HIS final silhouette inpainted (the D plate also erased the
# nightstand edge and the baseboard, which E no longer draws)
_full = cv2.imread(SRC)
_m = cv2.imread(E + "dbg_hero_E.png", 0)
_m1 = cv2.resize(_m, (380, 1080), interpolation=cv2.INTER_AREA) > 0
_mf = np.zeros(_full.shape[:2], np.uint8)
_mf[0:1080, X0:X0 + 380] = _m1
_mf = cv2.dilate(_mf, np.ones((11, 11), np.uint8))
# leftover original hair tips just outside his traced silhouette (dark specks on the wall): inpaint them too
_v = cv2.cvtColor(_full, cv2.COLOR_BGR2HSV)[..., 2]
_near = cv2.dilate(_mf, np.ones((61, 61), np.uint8)) > 0
_yy = np.arange(_full.shape[0])[:, None]
_extra = (_v < 110) & _near & (_yy < 300)
_extra[:, :600] = False
_mf = np.maximum(_mf, cv2.dilate(_extra.astype(np.uint8), np.ones((5, 5), np.uint8)))
bg1 = cv2.inpaint(_full, _mf * 255, 7, cv2.INPAINT_TELEA)[..., ::-1].astype(np.float32) / 255

def load_rgba(p):
    im = cv2.imread(p, cv2.IMREAD_UNCHANGED).astype(np.float32) / 255
    return im[..., [2, 1, 0]], im[..., 3]

def resize_premul(rgb, a, size):
    pm = rgb * a[..., None]
    pm = cv2.resize(pm, size, interpolation=cv2.INTER_AREA)
    a2 = cv2.resize(a, size, interpolation=cv2.INTER_AREA)
    return pm, a2  # premultiplied

def over(bg, pm, a, x, y):
    out = bg.copy()
    h, w = a.shape
    out[y:y + h, x:x + w] = pm + out[y:y + h, x:x + w] * (1 - a[..., None])
    return out

def full_frame(stage):
    rgb, a = load_rgba(E + f"full_{stage:04d}.png")
    scale = 2.0 / 4.5
    size = (round(rgb.shape[1] * scale), round(rgb.shape[0] * scale))
    pm, a2 = resize_premul(rgb, a, size)
    bg = cv2.resize(bg1, (3840, 2160), interpolation=cv2.INTER_LANCZOS4)
    A = np.zeros((2160, 3840), np.float32)
    A[0:a2.shape[0], X0 * 2:X0 * 2 + a2.shape[1]] = a2
    return over(bg, pm, a2, X0 * 2, 0), A, 2.0

def face_frame(stage):
    rgb, a = load_rgba(E + f"face_{stage:04d}.png")
    x0, y0, x1, y1 = FACE
    bg = cv2.resize(bg1[y0:y1, x0:x1], (2160, 2160), interpolation=cv2.INTER_LANCZOS4)
    return over(bg, rgb * a[..., None], a, 0, 0), a, 9.0

def light(img, A, s):
    """s = output px per source px (2 for the 3840 frame, 9 for the face)."""
    H, W = A.shape
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    # background: soft vertical gradient (light top, a little darker bottom), only behind him
    vg = 1.05 - 0.11 * (yy / H)
    img = img * (A[..., None] + (1 - A[..., None]) * vg[..., None])
    # rim light: thin warm edge inside the silhouette on the side facing the light (upper left).
    # It sits inside the outline, on the paint only (ink stays ink), and never outside him: no glow.
    ab = cv2.GaussianBlur(A, (0, 0), 0.8 * s)
    gx, gy = cv2.Sobel(ab, cv2.CV_32F, 1, 0, ksize=3), cv2.Sobel(ab, cv2.CV_32F, 0, 1, ksize=3)
    nrm = np.sqrt(gx ** 2 + gy ** 2) + 1e-6
    nx, ny = -gx / nrm, -gy / nrm  # outward normal
    facing = np.clip((nx * -0.7071 + ny * -0.7071), 0, 1) ** 1.5
    facing = cv2.GaussianBlur(facing * (nrm > 1e-3), (0, 0), 3 * s)
    facing /= max(facing.max(), 1e-6)
    inner = cv2.erode((A > 0.5).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(10 * s) | 1, int(10 * s) | 1)))
    band = (A > 0.5) & (inner == 0)
    lum = img[..., 0] * 0.299 + img[..., 1] * 0.587 + img[..., 2] * 0.114
    paint = lum > 0.16
    rim = cv2.GaussianBlur((band & paint).astype(np.float32) * facing, (0, 0), 0.4 * s)
    img = img + (1 - img) * rim[..., None] * 0.55 * np.array([1.0, 0.95, 0.85], np.float32)
    # frame light: warm and brighter upper left, cooler and a little darker lower right
    t = ((xx / W + yy / H) / 2)[..., None]
    warm = np.array([1.07, 1.03, 0.96], np.float32)
    cool = np.array([0.90, 0.93, 1.00], np.float32)
    img = img * (warm * (1 - t) + cool * t)
    # soft bloom on the brightest highlights only (catchlights, whites)
    lum = img[..., 0] * 0.299 + img[..., 1] * 0.587 + img[..., 2] * 0.114
    hi = np.clip((lum - 0.85) / 0.15, 0, 1)[..., None] * img
    img = 1 - (1 - img) * (1 - cv2.GaussianBlur(hi, (0, 0), 1.5 * s) * 0.35)
    # very fine grain
    rng = np.random.default_rng(7)
    img = img + rng.normal(0, 0.010, (H, W, 1)).astype(np.float32)
    return np.clip(img, 0, 1)

def save(img, path):
    Image.fromarray((np.clip(img, 0, 1) * 255 + 0.5).astype(np.uint8)).save(path)

f, A, sc = full_frame(2)
fl = light(f, A, sc)
save(fl, E + "F2_full_3840.png")
save(cv2.resize(fl, (1920, 1080), interpolation=cv2.INTER_AREA), E + "F2_full_1920.png")
fc, Af, sf = face_frame(2)
F_face = light(fc, Af, sf)
save(F_face, E + "F2_face.png")
fc3, Af3, sf3 = face_frame(3)
save(light(fc3, Af3, sf3), E + "F2_face_closed.png")
fc1, Af1, sf1 = face_frame(1)
save(fc1, E + "F2_face_flats.png")
orig = np.asarray(Image.open(SRC).convert("RGB").crop(FACE).resize((2160, 2160), Image.LANCZOS)).astype(np.float32) / 255
e2 = np.asarray(Image.open(D + "E2/E2_step3_face.png").convert("RGB")).astype(np.float32) / 255
panels = [(orig, "original S1-03"), (e2, "E2"), (F_face, "F2 (model sheet v2)")]
T = 1000
out = Image.new("RGB", (T * 3, T + 60), "white")
dr = ImageDraw.Draw(out)
try:
    font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 36)
except Exception:
    font = None
for i, (im, lab) in enumerate(panels):
    out.paste(Image.fromarray((im * 255).astype(np.uint8)).resize((T, T), Image.LANCZOS), (i * T, 60))
    dr.text((i * T + 14, 12), lab, fill="black", font=font)
out.save(E + "F2_compare.png")
ims = [Image.open(SRC).convert("RGB"), Image.open(D + "E2/E2_step3_full_1920.png"), Image.open(E + "F2_full_1920.png")]
ph = Image.new("RGB", (540 * 3 + 20, 304 + 40), "white")
d2 = ImageDraw.Draw(ph)
for i, (im, lab) in enumerate(zip(ims, ["original", "E2", "F2"])):
    ph.paste(im.resize((540, 304), Image.LANCZOS), (i * 550, 40))
    d2.text((i * 550 + 6, 8), lab, fill="black", font=ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 24) if font else None)
ph.save(E + "F2_phone.png")
print("ok")
