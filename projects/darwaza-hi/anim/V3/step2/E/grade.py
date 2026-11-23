"""Polish R1 #3: the end's look matched to the flat anime of Scenes 1 and 2 (18 to 63 s): less painted texture and
micro sharpness (edge-preserving flattening: the outlines stay, the knit, skin pores and wrinkles calm down), a
little more colour and contrast (Scene 2 is cleaner and more saturated). Applied in output space (1080x1920 uint8
or float RGB), strength k 0..1 (ramped in on the shared floor plate, see build_e.py)."""
import numpy as np
import cv2

FLAT = 0.85        # share of the flattened picture
SAT = 1.12         # saturation
CON = 1.06         # contrast around mid grey


def grade(img, k=1.0):
    if k <= 1e-4:
        return img
    a = np.clip(img, 0, 255).astype(np.uint8)
    bgr = cv2.cvtColor(a, cv2.COLOR_RGB2BGR)
    f = cv2.edgePreservingFilter(bgr, flags=cv2.RECURS_FILTER, sigma_s=15, sigma_r=0.16)
    f = cv2.bilateralFilter(f, 7, 18, 5)
    out = cv2.cvtColor(f, cv2.COLOR_BGR2RGB).astype(np.float32) * FLAT + a.astype(np.float32) * (1 - FLAT)
    g = out.mean(2, keepdims=True)
    out = g + (out - g) * SAT
    out = 128 + (out - 128) * CON
    out = np.clip(out, 0, 255)
    return a.astype(np.float32) * (1 - k) + out * k
