"""r14m package s10b: the s10-3 bell shot (r14l [2917, 2962)) on a NEW whole drawing (he faces the wall, the switch
right of the door frame). Plate override on the r14l chain; the chain's own push (same z and anchor), lamp breathing,
moths and grade run unchanged on top, with the lamp layer moved to where the new drawing's lamp is.
Life: one blink (eyes-only drawings on the locked plate), lamp breathing + moths, the slow push."""
from pathlib import Path
import cv2
import numpy as np
import scipy.ndimage as nd
from PIL import Image

PKG = Path("/Users/sourabh/Desktop/sourabh-anime/projects/reel14-darwaza/video/r14m/parts/s10b")
RAW = PKG / "art/raw"
PW, PH = 1440, 2559
PICK = "bellD"                     # the picked candidate (art/raw/<PICK>.png)
LAMP_XY = (630, 334, 1.2)        # the new drawing's lamp (glow peak 631,335; old plate 634,330 vs the chain's 633,329)
CURL = [None]
C = {}


def rgb(p, size=None):
    im = Image.open(p).convert("RGB")
    if size and im.size != size:
        im = im.resize(size, Image.LANCZOS)
    return np.asarray(im, np.float32)


def plate():
    if "p" not in C:
        C["p"] = rgb(RAW / f"{PICK}.png", (PW, PH))
    return C["p"]


FACE_BOX = (720, 505, 1118, 903)    # plate px of the Codex face crop (art/in/dface.png)
EYE_ELL = (887, 750, 56, 24)         # plate px: the eye, lids and lashes (not the brow, not the grin)
EYES = {"half": RAW / "eyeHalf.png", "shut": RAW / "eyeShut.png"}
BLINK = {2938: "half", 2939: "shut", 2940: "shut", 2941: "half"}    # r14l's own blink sat at 2939 to 2941


def eyes_layer(name):
    """an eyes-only drawing (Codex edit of the face crop) back on the plate: resampled through the drawing's native
    size so it is exactly as soft as the plate, through a feathered eye ellipse times a soft mask of what changed"""
    if name not in C:
        x0, y0, x1, y1 = FACE_BOX
        w, h = x1 - x0, y1 - y0
        nat = round(w * 941 / PW)
        im = Image.open(EYES[name]).convert("RGB").resize((nat, nat), Image.LANCZOS).resize((w, h), Image.LANCZOS)
        new = np.asarray(im, np.float32)
        base = plate()[y0:y1, x0:x1]
        yy, xx = np.mgrid[y0:y1, x0:x1]
        cx, cy, ax, ay = EYE_ELL
        ell = (((xx - cx) / ax) ** 2 + ((yy - cy) / ay) ** 2 <= 1).astype(np.float32)
        ell = cv2.GaussianBlur(ell, (0, 0), 5.0)
        d = cv2.GaussianBlur(np.abs(new - base).max(2), (0, 0), 1.5) > 12
        d = nd.binary_dilation(d, iterations=5)
        m = ell * cv2.GaussianBlur(d.astype(np.float32), (0, 0), 2.0)
        # match the edit's level to the plate around the eye (Codex shifts colour a little)
        ring = (ell > 0.02) & (ell < 0.5)
        new = new + (base[ring].mean(0) - new[ring].mean(0))
        C[name] = (x0, y0, new, m)
    return C[name]


def plate3(fl):
    p = plate()
    nm = BLINK.get(fl)
    if nm:
        x0, y0, new, m = eyes_layer(nm)
        p = p.copy()
        h, w = m.shape
        p[y0:y0 + h, x0:x0 + w] = p[y0:y0 + h, x0:x0 + w] * (1 - m[..., None]) + new * m[..., None]
    return p


def install(L):
    R10 = L.R10
    prev = R10.plate10
    if LAMP_XY:
        L.R13.R12.LAMP["s10-3"] = LAMP_XY

    def plate10_s10b(nm, k):
        fl = CURL[0]
        if nm == "s10-3" and fl is not None and 2917 <= fl < 2962:
            return plate3(fl)
        return prev(nm, k)

    R10.plate10 = plate10_s10b
