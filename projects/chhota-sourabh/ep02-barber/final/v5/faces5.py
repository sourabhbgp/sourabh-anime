#!/usr/bin/env python3
"""v5 face hair for every face after the opening (V5-BRIEF point 4): the hatched patches thinned, the loose-strand map added.

Per face: the v3 face (the lighter clump map) with NONE of the dense v4 hatch additions inside the face, its own clumps
thinned by a grey closing over about half of their stroke blobs (eyes, brows and mouth protected), then the loose
clippings of final/open/strandmap.json (dark curved line + light rim) placed by an affine from three landmarks
(amber eye, brown eye, mouth). Cape additions are kept whole.
Writes final/v5/frames/<k>.png and betrayal-test/v2/reg5/<k>.png (+ add-<k>.png, the face matte extension).
Run from ep02-barber: uv run --with opencv-python-headless --with numpy --with scipy python final/v5/faces5.py"""
import json, shutil, sys
from pathlib import Path
import cv2, numpy as np

SM = json.load(open("final/open/strandmap.json"))
L0 = np.float32([SM["landmarks"][k] for k in ("eye_amber", "eye_brown", "mouth")])
C = {}
C.update(json.load(open("final/crops-v3.json")))
fc = json.load(open("final/crops.json")); C["S1-08r1"] = fc["S1-08r1"]; C["S1-08r2"] = fc["S1-08r2"]
bc = json.load(open("betrayal-test/v2/crops.json")); bc["FA-sad"] = bc["FA"]
C.update(bc)
# landmarks read on a 600 px view of each crop: amber eye, brown eye, mouth
LM = {"S1-03Wr1": [(225, 405), (385, 395), (310, 495)], "S1-03r1": [(195, 370), (355, 365), (275, 468)],
      "FA": [(240, 455), (365, 440), (290, 520)], "FB-stun": [(295, 350), (435, 300), (410, 440)],
      "FC-down": [(240, 415), (360, 415), (300, 470)], "FD-up": [(210, 340), (345, 280), (345, 465)],
      "S1-08r1": [(240, 265), (410, 260), (325, 368)], "S1-08r2": [(235, 250), (395, 200), (330, 355)]}
LM["FA-happy"] = LM["FA-sad"] = LM["FA"]; LM["FB-happy"] = LM["FB-stun"]
# strands that do not sit on this head's visible skin (turned heads, the brush or a hand in front): left out
SKIP = json.load(open("final/v5/strand-skip.json")) if Path("final/v5/strand-skip.json").exists() else {}
NUDGE = json.load(open("final/v5/strand-nudge.json")) if Path("final/v5/strand-nudge.json").exists() else {}
STRAND_C = np.array([26.0, 22.0, 24.0], np.float32); RIM_C = np.array([214.0, 238.0, 255.0], np.float32)
Path("final/v5/frames").mkdir(exist_ok=True); Path("betrayal-test/v2/reg5").mkdir(exist_ok=True)


def hair_pts(c, ang, L, bend, n=11):
    u = np.linspace(-0.5, 0.5, n)
    lx, ly = u * L, bend * L * (0.25 - u * u) * 4
    ca, sa = np.cos(ang), np.sin(ang)
    return np.stack([c[0] + lx * ca - ly * sa, c[1] + lx * sa + ly * ca], 1)


for k, (x0, y0, x1, y1) in C.items():
    if len(sys.argv) > 1 and k not in sys.argv[1:]:
        continue
    bt = k in bc
    v3 = cv2.imread(f"betrayal-test/v2/reg/{k}.png" if bt else f"final/frames/{k}.png").astype(np.float32)
    v4 = cv2.imread(f"betrayal-test/v2/reg4/{k}.png" if bt else f"final/v4/frames/{k}.png").astype(np.float32)
    add = cv2.imread(f"betrayal-test/v2/reg4/add-{k}.png" if bt else f"final/v4/frames/add-{k}.png", 0).astype(np.float32) / 255
    H, W = add.shape
    S = (x1 - x0) / 600
    lm = np.float32([(x0 + a * S, y0 + b * S) for a, b in LM[k]])
    A = cv2.getAffineTransform(L0, lm)
    ks = float(np.sqrt(abs(np.linalg.det(A[:, :2]))))
    # keep-mask over the hatch additions inside the face
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2 + int(0.06 * (y1 - y0))
    reg = np.zeros((H, W), np.float32)
    cv2.ellipse(reg, (cx, cy), (int(0.40 * (x1 - x0)), int(0.42 * (y1 - y0))), 0, 0, 360, 1, -1)
    reg = cv2.GaussianBlur(reg, (0, 0), 0.025 * (x1 - x0))
    noise = cv2.GaussianBlur(np.random.default_rng(3).normal(size=(H, W)).astype(np.float32), (0, 0), max(4.0, 11.0 * ks))
    sel = (add > 0.3) & (reg > 0.5)
    thr = np.quantile(noise[sel], 0.9) if sel.any() else 0.0      # about a tenth of the v4 hatch additions stay
    K = np.zeros((H, W), np.float32)      # none of the dense v4 hatch additions stay on the face: the kept bits read as dark spots
    K = K * reg + (1 - reg)                               # cape bits outside the face: all kept
    out = v3 + K[..., None] * (v4 - v3)
    add5 = add * K
    # the clumps already drawn into the v3 face: thin them too. A grey closing fills thin dark strokes with the skin around
    # them; it replaces about half of the stroke blobs, only where strokes are dense (a clump), never near the eyes or mouth.
    ed = float(np.hypot(*(lm[1] - lm[0])))
    kz = int(2 * round(5.5 * ks) + 1)
    closed = cv2.morphologyEx(out, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (max(5, kz), max(5, kz))))
    lum = lambda x: x @ np.array([0.114, 0.587, 0.299], np.float32)
    inner = (reg > 0.9) & (lum(out) > 140)
    skin_med = np.median(out[inner].reshape(-1, 3), 0)
    stroke = (lum(closed) - lum(out) > 26) & (reg > 0.5) & (np.abs(closed - skin_med).sum(2) < 110)
    prot = np.zeros((H, W), np.uint8)
    for e in lm[:2]:
        cv2.ellipse(prot, (int(e[0]), int(e[1] - 0.20 * ed)), (int(0.82 * ed), int(0.64 * ed)), 0, 0, 360, 1, -1)   # eye AND the whole brow, tail included (a tighter one nicked a brow end)
    cv2.ellipse(prot, (int(lm[2][0]), int(lm[2][1])), (int(0.34 * ed), int(0.2 * ed)), 0, 0, 360, 1, -1)
    dens = cv2.GaussianBlur(stroke.astype(np.float32), (0, 0), 7 * ks + 2)
    rem = stroke & (dens > 0.16) & (prot == 0) & (noise < np.quantile(noise[stroke], 0.85) if stroke.any() else False)
    ra = cv2.GaussianBlur(cv2.dilate(rem.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(np.float32), (0, 0), 0.7)[..., None]
    out = out * (1 - ra) + closed * ra
    base_removed = int(rem.sum()); base_strokes = int((stroke & (dens > 0.16)).sum())
    add5 = np.maximum(add5, ra[..., 0] * reg)
    # loose clippings (bold tapered, as the cut hair on the cape), 4x supersampled
    Q = 4
    dark = np.zeros((H * Q, W * Q), np.uint8); rim = np.zeros((H * Q, W * Q), np.uint8)
    for name, st in SM["strands"].items():
        if name in SKIP.get(k, []):
            continue
        p = hair_pts(st["c"], st["ang"], st["L"], st["bend"])
        d = np.gradient(p, axis=0); nrm = np.stack([-d[:, 1], d[:, 0]], 1); nrm /= np.linalg.norm(nrm, axis=1, keepdims=True) + 1e-9
        u = np.linspace(-1, 1, len(p)); hw = (SM["width"] / 2) * np.clip(1 - u * u, 0, 1) ** 0.75
        poly = np.concatenate([p + nrm * hw[:, None], (p - nrm * hw[:, None])[::-1]])
        nd = NUDGE.get(k, {}).get(name, (0, 0.13 * ed) if name == "lash" and k not in ("S1-08r1", "S1-08r2") else (0, 0))   # big eyes: the lash hair starts AT the lower lid
        q = (poly @ A[:, :2].T + A[:, 2] + np.float32(nd)) * Q
        cv2.fillPoly(dark, [(q * 16).astype(np.int32)], 255, cv2.LINE_AA, shift=4)
        cv2.fillPoly(rim, [((q + np.float32([1.2, 1.7]) * ks * Q) * 16).astype(np.int32)], 255, cv2.LINE_AA, shift=4)
    dark = cv2.resize(dark, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
    rim = cv2.resize(rim, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
    r = (cv2.GaussianBlur(rim, (0, 0), 0.5) * 0.8)[..., None]
    out = out * (1 - r) + RIM_C * r
    d = (cv2.GaussianBlur(dark, (0, 0), 0.4) * 0.97)[..., None]
    out = out * (1 - d) + STRAND_C * d
    add5 = np.maximum(add5, np.clip(cv2.GaussianBlur(np.maximum(dark, rim), (0, 0), 1.2) * 3, 0, 1))
    dst = f"betrayal-test/v2/reg5/{k}.png" if bt else f"final/v5/frames/{k}.png"
    cv2.imwrite(dst, np.clip(out, 0, 255).astype(np.uint8))
    cv2.imwrite(dst.replace(f"/{k}.png", f"/add-{k}.png"), (np.clip(add5, 0, 1) * 255).astype(np.uint8))
    print(k, "scale", round(ks, 3), "v4 additions kept", round(float((add * K * (reg > 0.5))[sel].sum() / max(add[sel].sum(), 1e-6)), 2),
          "v3 clump strokes removed", round(base_removed / max(base_strokes, 1), 2))
for p in Path("betrayal-test/v2/reg4").glob("*.png"):          # arm drawings and masks are unchanged
    if not (Path("betrayal-test/v2/reg5") / p.name).exists():
        shutil.copy(p, Path("betrayal-test/v2/reg5") / p.name)
