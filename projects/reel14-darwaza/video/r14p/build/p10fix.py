"""r14p: whole-mouth pastes (Sourabh 2026-12-09: joined/doubled mouths at full size).
The mouth drawings were pasted through diff masks, so parts of the base mouth stayed (her doubled left corner,
his two half-mouths). Here each mouth state replaces the WHOLE mouth ellipse (feathered in skin), on top of r14o."""
import numpy as np
import cv2
import s10fix, n10fix
from s10fix import feather, ell_mask, PW, PH

ELL12 = [(805, 1115, 215, 150)]
ELLD = [(760, 1165, 200, 115)]
INK = [0]


def install(L):
    P = s10fix.s12_parts(L)
    e = ell_mask((PH, PW), ELL12)
    mA = feather(e & P["allow"], 0, 5.0)
    for st, (img, m) in list(P["mouthA"].items()):
        P["mouthA"][st] = (img, np.maximum(m, mA))
    # the Codex mid kept the base's old left corner line under its new corner: paint it out (inpaint, dark ink only)
    img, m = P["mouthA"]["M"]
    x0, x1, y0, y1 = 704, 768, 1098, 1126
    sub = np.clip(img[y0 - 20:y1 + 20, x0 - 20:x1 + 20], 0, 255).astype(np.uint8)
    g = cv2.cvtColor(sub, cv2.COLOR_RGB2GRAY).astype(int)
    ink = np.zeros(g.shape, np.uint8)
    skin = np.median(g)
    box = ink.copy(); box[20:-20, 20:-20] = 1
    ink[(g < skin - 25) & (box > 0)] = 255
    ink = cv2.dilate(ink, np.ones((3, 3), np.uint8), iterations=2) * box
    fixed = cv2.inpaint(sub, ink, 5, cv2.INPAINT_TELEA).astype(np.float32)
    img = img.copy(); img[y0 - 20:y1 + 20, x0 - 20:x1 + 20] = fixed
    P["mouthA"]["M"] = (img, m)
    INK[0] = int((ink > 0).sum())
    mB = feather(e & s10fix.jaw_allow(P["B"][0]), 0, 5.0)
    for st, (img, m) in list(P["mouthB"].items()):
        P["mouthB"][st] = (img, np.maximum(m, mB))
    D = n10fix.parts_d()
    h, w = D["base"].shape[:2]
    mD = feather(ell_mask((h, w), ELLD), 0, 5.0)
    for k in ("press", "squeeze"):
        if k in D:
            x, m = D[k]
            D[k] = (x, np.maximum(m, mD))
