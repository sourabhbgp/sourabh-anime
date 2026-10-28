"""Shot G compositing: room plate + GP drawings + model-sheet lighting, MP4 with the voice, strip."""
import json, os, subprocess
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
ROOT = "/Users/sourabh/Desktop/sourabh-anime/lab/draw-test/"
G = ROOT + "out/G/"
SRC = "/Users/sourabh/Desktop/sourabh-anime/projects/youtube-01-intro/final/art/graded3/S1-03.png"
X0 = 520
_full = cv2.imread(SRC)
_m = cv2.imread(G + "base_dbg_hero_E.png", 0)
_m1 = cv2.resize(_m, (380, 1080), interpolation=cv2.INTER_AREA) > 0
_mf = np.zeros(_full.shape[:2], np.uint8)
_mf[0:1080, X0:X0 + 380] = _m1
_mf = cv2.dilate(_mf, np.ones((11, 11), np.uint8))
_v = cv2.cvtColor(_full, cv2.COLOR_BGR2HSV)[..., 2]
_near = cv2.dilate(_mf, np.ones((61, 61), np.uint8)) > 0
_yy = np.arange(_full.shape[0])[:, None]
_extra = (_v < 110) & _near & (_yy < 300)
_extra[:, :600] = False
_mf = np.maximum(_mf, cv2.dilate(_extra.astype(np.uint8), np.ones((5, 5), np.uint8)))
plate = cv2.inpaint(_full, _mf * 255, 7, cv2.INPAINT_TELEA)[..., ::-1].astype(np.float32) / 255
SX0 = 367  # source crop 367..900 x 0..300 -> 1920x1080 (3.6 px per source px); right edge = end of the drawing canvas
bg = cv2.resize(plate[0:300, 367:900], (1920, 1080), interpolation=cv2.INTER_LANCZOS4)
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


tl = json.load(open(G + "timeline.json"))
os.makedirs(G + "frames", exist_ok=True)
faces = []
for t in tl:
    d = t["d"]
    im = cv2.imread(G + f"g_{d:04d}.png", cv2.IMREAD_UNCHANGED).astype(np.float32) / 255
    rgb, a = im[..., [2, 1, 0]], im[..., 3]
    x = round((X0 - SX0) * 3.6)
    h_, w_ = a.shape
    h_ = min(h_, 1080)
    out = bg.copy()
    w_ = min(w_, 1920 - x)
    rgb, a = rgb[:, :w_], a[:, :w_]
    out[0:h_, x:x + w_] = rgb[:h_] * a[:h_, :, None] + out[0:h_, x:x + w_] * (1 - a[:h_, :, None])
    A = np.zeros((1080, 1920), np.float32)
    A[0:h_, x:x + w_] = a[:h_]
    out = light(out, A, 1.8)
    img = Image.fromarray((np.clip(out, 0, 1) * 255 + 0.5).astype(np.uint8))
    img.save(G + f"frames/G_{d:04d}.png")
    fx0 = round((640 - SX0) * 3.6)
    faces.append(img.crop((fx0, 0, fx0 + 864, 864)).resize((360, 360), Image.LANCZOS))
cols = 9
font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 18)
strip = Image.new("RGB", (cols * 360, ((len(faces) + cols - 1) // cols) * 386), "white")
dr = ImageDraw.Draw(strip)
for i, (f, t) in enumerate(zip(faces, tl)):
    x, y = (i % cols) * 360, (i // cols) * 386
    strip.paste(f, (x, y + 26))
    dr.text((x + 6, y + 4), f"#{t['d']} mouth {t['mouth']} blink {t['blink']} head {t['u_head']}", fill="black", font=font)
strip.save(G + "G_strip.png")
lst = G + "list.txt"
with open(lst, "w") as fh:
    for t in tl:
        fh.write(f"file '{G}frames/G_{t['d']:04d}.png'\nduration {2/24:.6f}\n")
    fh.write(f"file '{G}frames/G_{tl[-1]['d']:04d}.png'\n")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-i", G + "line.wav",
                "-filter_complex", "[0:v]fps=24,format=yuv420p[v];[1:a]adelay=2250|2250,apad[a]", "-map", "[v]", "-map", "[a]",
                "-t", "4.5", "-c:v", "libx264", "-crf", "17", "-c:a", "aac", "-b:a", "192k", G + "G_anim.mp4"], check=True)
os.remove(lst)
print("ok")
