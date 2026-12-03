#!/usr/bin/env python3
"""v8 (copy of v6/end/faces6.py, hair = final/v8/hair.py, treatment B; writes final/v8/faces only). v6-end: every face after the opening, CLEAN skin + the v6 hair (final/v6/hair.py, final/v6/hairmap.json).

1. Clean skin: Codex in-place edits of square face crops ("remove every clipping, change nothing else"; the three
   ending faces also: no drop on a cheek or under a lid, brimming waterline instead): final/v6/end/clean/out/<k>.png
   (jobs-clean.json). Each edit is scaled back to its crop, registered to the source crop (ECC affine) and pasted
   with a feathered ellipse, so nothing outside the face moves.
2. Hair: hair.draw through the affine from the plate's three landmarks (amber eye, brown eye, mouth) to this face's,
   with a per-face skip list (hairs that would float off a turned head or cross an open mouth or a brimming eye).
Writes betrayal-test/v2/reg6/<k>.png (FA, FA-happy, FA-sad, FC-down, FD-up) and final/v6/frames/<k>.png (S1-03Wr1,
S1-03r1, S1-08r2, S1-08r2-blow). v5 files are never touched.
Run from ep02-barber: uv run --with opencv-python-headless --with numpy --with scipy python final/v6/end/faces6.py [keys]"""
import json
import sys
from pathlib import Path
import cv2
import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "final/v8"))
import hair  # noqa: E402

E = ROOT / "final/v6/end"
CROPS = json.load(open(E / "clean/crops.json"))
REG6 = ROOT / "final/v8/faces/reg"; REG6.mkdir(parents=True, exist_ok=True)
F6 = ROOT / "final/v8/faces/frames"; F6.mkdir(parents=True, exist_ok=True)
CL8 = ROOT / "final/v8/faces/clean"; CL8.mkdir(parents=True, exist_ok=True)

# landmarks (amber eye, brown eye, mouth) read on a 600 px view of the v5 crops (final/v5/faces5.py)
V5C = {"S1-03Wr1": [290, 760, 630, 1100], "S1-03r1": [200, 690, 760, 1250], "S1-08r2": [160, 730, 760, 1330],
       "FA": [120, 560, 500, 940], "FC-down": [70, 630, 390, 950], "FD-up": [180, 620, 680, 1120]}
LM = {"S1-03Wr1": [(225, 405), (385, 395), (310, 495)], "S1-03r1": [(195, 370), (355, 365), (275, 468)],
      "FA": [(240, 455), (365, 440), (290, 520)], "FC-down": [(240, 415), (360, 415), (300, 470)],
      "FD-up": [(210, 340), (345, 280), (345, 465)], "S1-08r2": [(235, 250), (395, 200), (330, 355)]}
for k in ("FA-happy", "FA-sad"):
    V5C[k] = V5C["FA"]; LM[k] = LM["FA"]
# per face: hairs left out (names, or prefix*), and whether to drop hairs off the skin (turned heads)
SKIP = {
    "FA": [], "FA-sad": [],
    "FA-happy": ["lip", "lip_l"],               # open smile: nothing across the open mouth
    "FC-down": [],
    "FD-up": ["lip", "lip_l", "lash", "edge_l*"],   # open mouth, brimming eye, turned head: far cheek edge is hair/ear
    "S1-03Wr1": [], "S1-03r1": [],
    "S1-08r2": ["lash", "lid_*"],               # brimming eyes stay clear
}
SKIN = {"FD-up", "S1-08r2", "FC-down"}
LEVEL = {k: 0.6 for k in ("FA", "FA-happy", "FA-sad", "FC-down", "S1-03Wr1")}   # small wide faces: lighter (named hairs r=0 stay)
NUDGE = json.load(open(E / "nudge.json")) if (E / "nudge.json").exists() else {}


def cleaned(k):
    src, (x0, y0, x1, y1) = CROPS[k]
    full = cv2.imread(str(ROOT / src)).astype(np.float32)
    w, h = x1 - x0, y1 - y0
    crop = full[y0:y1, x0:x1]
    ed = cv2.resize(cv2.imread(str(E / f"clean/out/{k}.png")), (w, h), interpolation=cv2.INTER_AREA).astype(np.float32)
    g0 = cv2.GaussianBlur(cv2.cvtColor(crop.astype(np.uint8), cv2.COLOR_BGR2GRAY), (0, 0), 1.5).astype(np.float32)
    g1 = cv2.GaussianBlur(cv2.cvtColor(ed.astype(np.uint8), cv2.COLOR_BGR2GRAY), (0, 0), 1.5).astype(np.float32)
    M = np.eye(2, 3, dtype=np.float32)
    try:
        _, M = cv2.findTransformECC(g0, g1, M, cv2.MOTION_AFFINE, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-6), None, 5)
    except cv2.error as e:
        print(k, "ECC failed, identity", e)
    reg = cv2.warpAffine(ed, M, (w, h), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REFLECT)
    m = np.zeros((h, w), np.float32)
    cv2.ellipse(m, (w // 2, int(h * 0.53)), (int(w * 0.43), int(h * 0.43)), 0, 0, 360, 1, -1)
    m = cv2.GaussianBlur(m, (0, 0), 0.04 * w)[..., None]
    out = full.copy()
    out[y0:y1, x0:x1] = crop * (1 - m) + reg * m
    ring = (m[..., 0] > 0.05) & (m[..., 0] < 0.6)
    print(k, "ECC shift", np.round(M[:, 2], 2), "scale", np.round([M[0, 0], M[1, 1]], 4),
          "ring diff", round(float(np.abs(crop - reg).sum(2)[ring].mean()), 1))
    return out


def face_affine(k):
    x0, y0, x1, y1 = V5C[k]
    S = (x1 - x0) / 600
    return hair.affine([(x0 + a * S, y0 + b * S) for a, b in LM[k]])


def haired(k, img, extra_skip=(), skin_from=None):
    A = face_affine(k)
    skin = hair.auto_skin(skin_from if skin_from is not None else img, A) if k in SKIN else None
    out = hair.draw(img, A, level=LEVEL.get(k, 1.0), skip=set(SKIP.get(k, [])) | set(extra_skip), skin=skin)
    return out


def blow_face(img):
    """S1-08r2 'pff': the small closed mouth replaced by a small round open mouth (feature paste on the locked head)."""
    x0, y0, x1, y1 = V5C["S1-08r2"]; S = (x1 - x0) / 600
    mx, my = x0 + 330 * S, y0 + 355 * S
    out = img.copy()
    skin = np.median(img[int(my) + 14:int(my) + 22, int(mx) - 30:int(mx) + 30].reshape(-1, 3), 0)
    pm = np.zeros(img.shape[:2], np.float32)
    cv2.ellipse(pm, (int(mx), int(my)), (int(30 * S), int(15 * S)), 0, 0, 360, 1, -1)
    pm = cv2.GaussianBlur(pm, (0, 0), 2.0)[..., None]
    out = out * (1 - pm) + skin * pm                                    # wipe the old mouth line
    Q = 4
    big = cv2.resize(out, None, fx=Q, fy=Q, interpolation=cv2.INTER_CUBIC)
    c = (int(mx * Q), int((my + 2 * S) * Q))
    ax = (int(12 * S * Q), int(13 * S * Q))
    cv2.ellipse(big, c, ax, 0, 0, 360, (62, 52, 120), -1, cv2.LINE_AA)        # mouth inside, dark warm red (BGR)
    cv2.ellipse(big, (c[0], c[1] + int(6 * S * Q)), (int(7 * S * Q), int(5 * S * Q)), 0, 0, 360, (110, 110, 214), -1, cv2.LINE_AA)
    cv2.ellipse(big, c, ax, 0, 0, 360, (30, 26, 40), int(2.6 * S * Q), cv2.LINE_AA)  # outline as his line art
    return cv2.resize(big, (img.shape[1], img.shape[0]), interpolation=cv2.INTER_AREA)


keys = sys.argv[1:] or list(CROPS)
for k in keys:
    img = cleaned(k)
    out = haired(k, img)
    if k.startswith("S1-"):
        cv2.imwrite(str(F6 / f"{k}.png"), np.clip(out, 0, 255).astype(np.uint8))
        cv2.imwrite(str(CL8 / f"{k}-clean.png"), np.clip(img, 0, 255).astype(np.uint8))
        if k == "S1-08r2":
            bf = blow_face(img)
            b = haired(k, bf, skin_from=img)
            cv2.imwrite(str(F6 / "S1-08r2-blow.png"), np.clip(b, 0, 255).astype(np.uint8))
            # the last-shot callback: face hair without the tuft (build_end6 renders the 6 tuft hairs per frame, hopping)
            for nm, base in (("S1-08r2-notuft", img), ("S1-08r2-blow-notuft", bf)):
                cv2.imwrite(str(F6 / f"{nm}.png"), np.clip(haired(k, base, {"tuft"}, skin_from=img), 0, 255).astype(np.uint8))
            json.dump(dict(A=face_affine(k).tolist(), note="plate -> S1-08r2 affine for hair.render of the tuft"),
                      open(F6 / "S1-08r2-affine.json", "w"))
    else:
        cv2.imwrite(str(REG6 / f"{k}.png"), np.clip(out, 0, 255).astype(np.uint8))
        cv2.imwrite(str(CL8 / f"{k}-clean.png"), np.clip(img, 0, 255).astype(np.uint8))
    print("wrote", k)
