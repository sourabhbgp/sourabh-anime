"""Shot 18 fix (orchestrator 2026-11-27): his head locked across caught / mid / plate.
k-caught = nohand (arm down; hair only where the plate's hand was) + eyesup (eyes/brows/mouth only)
k-mid    = mid2 (raised hand; hair only where the plate's hand was)
k-blink  = kblink features (the eye change sits inside this blink)
m-smile / m-blink: under-eye lines cleaned (she is about 30)."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import comp  # noqa: E402

EP = HERE.parent.parent
D = EP / "step2/shots/18"
PL = EP / "board/frames/S1-18.png"
P = np.asarray(Image.open(PL).convert("RGB"), np.float32)
lum = lambda x: x[..., 0] * .3 + x[..., 1] * .59 + x[..., 2] * .11
HEAD = np.zeros(P.shape[:2], bool)
HEAD[380:720, 0:440] = True                      # head + hair box
plate_hair = lum(P) < 70
# the plate's hand and raised sleeve inside the head box (what must be replaced by hair / new arm)
plate_hand = HEAD & ~plate_hair
plate_hand[:, 150:] = False                       # the hand sits left of x 150; the face is not touched
plate_hand = ndi.binary_dilation(plate_hand, iterations=4)


def body_patch(raw, out, extra_skin=False):
    comp.patch(PL, D / f"raw/{raw}.png", [[20, 380, 220, 1250]], D / f"p/{out}.png", grow=8, feather=4)
    q = np.asarray(Image.open(D / f"p/{out}.png"), np.float32)
    a = q[..., 3] / 255
    allow = ~HEAD | plate_hand
    if extra_skin:  # the raised hand drawn over the hair
        E = q[..., :3]
        allow |= ndi.binary_dilation((E[..., 0] > 185) & (lum(E) > 120) & HEAD, iterations=3)
    a = a * ndi.gaussian_filter(allow.astype(np.float32), 1.5)
    q[..., 3] = a * 255
    Image.fromarray(np.uint8(q), "RGBA").save(D / f"p/{out}.png")


def clean_lines(path, boxes, k=2.5):
    q = np.asarray(Image.open(path).convert("RGBA"), np.float32)
    rgb = q[..., :3]
    L = lum(rgb)
    skin = (L > 140) & (rgb[..., 0] > 190)
    for x0, y0, x1, y1 in boxes:
        sl = (slice(y0, y1), slice(x0, x1))
        R, Sk, Ls = rgb[sl], skin[sl].astype(np.float32), L[sl]
        num = np.stack([ndi.gaussian_filter(R[..., c] * Sk, 5) for c in range(3)], -1)
        base = num / (ndi.gaussian_filter(Sk, 5)[..., None] + 1e-6)
        g = (Ls < lum(base) - k) & (Ls > 110)
        g = ndi.binary_dilation(g, iterations=1) & (Ls > 100)
        w = ndi.gaussian_filter(g.astype(np.float32), 0.8)[..., None]
        R[:] = R * (1 - w) + base * w
    q[..., :3] = rgb
    Image.fromarray(np.uint8(np.clip(q, 0, 255)), "RGBA").save(path)


if __name__ == "__main__":
    body_patch("nohand", "k-armdown")
    body_patch("mid3", "k-mid", extra_skin=True)  # round 2: back of the hand to camera, fingers curled, elbow low
    FEAT = [[150, 590, 370, 805]]
    comp.patch(PL, D / "raw/eyesup.png", FEAT, D / "p/k-eyesup.png", grow=4, feather=3)
    comp.patch(PL, D / "raw/kblink.png", FEAT, D / "p/k-blink.png", grow=4, feather=3)
    # her smile without under-eye lines; blink patch cleaned the same way
    comp.patch(PL, D / "raw/msmile2.png", [[570, 640, 760, 870]], D / "p/m-smile.png", full=True, feather=3, grow=2)
    UNDER = [[640, 738, 712, 776], [572, 700, 612, 728]]
    for n in ("m-smile", "m-blink"):
        clean_lines(D / f"p/{n}.png", UNDER)
