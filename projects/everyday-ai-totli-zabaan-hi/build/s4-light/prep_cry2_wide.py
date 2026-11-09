"""S4L-v5 prep: the wider cry close. CRY2-WIDE (one Codex outpaint of CRY2-BASE shrunk 1/1.4 into a grey border, new/v5/) is
registered to CRY2-BASE (SIFT similarity: scale 0.7143, offset 134,239), upscaled 1.4x into a 1317x2341 canvas so that CRY2-BASE
sits at the integer offset (188, 334), and the ORIGINAL CRY2-BASE pixels are pasted back over it: alpha 1 everywhere inside except
a 40 px feathered margin on the top, left and bottom, and on the right at x 735 to 760 (right of that the outpaint keeps its own lamp,
jug and door; CRY2-BASE's soft lamp there did not line up). All eye, mouth and tear masks lie inside the alpha-1 core, so every
patch still lands on the same pixels. Out: prep/CRY2-CANVAS.png, prep/masks/C2_paste.png, prep/cry2_wide.json
Run: ~/Desktop/blender-experiments/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/s4-light/prep_cry2_wide.py"""
import os, sys, json, cv2, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, f"{H}/../s1-light"); import reg
o = cv2.imread(f"{H}/prep/CRY2-BASE.png"); w = cv2.imread(f"{H}/new/v5/CRY2-WIDE.png")
M, ni, med = reg.sift_sim(o, w); s = float(M[0, 0]); t = M[:, 2]
OX, OY, CW, CH = 188, 334, 1317, 2341
T = np.float32([[1 / s, 0, -t[0] / s + OX], [0, 1 / s, -t[1] / s + OY]])
can = cv2.warpAffine(w, T, (CW, CH), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE)
core = np.zeros((1672, 941), np.uint8); core[40:1632, 40:735] = 255
a = np.clip(cv2.GaussianBlur(core.astype(np.float32) / 255, (0, 0), 14) * 1.3, 0, 1); a[:, 760:] = 0
for nm in ("C2_eyes", "C2_mouth", "C2_tear"):
    mk = cv2.imread(f"{H}/prep/masks/{nm}.png", 0); assert (a[mk > 0] >= 0.999).all(), nm      # every patch inside the untouched core
out = can.astype(np.float32); sub = out[OY:OY + 1672, OX:OX + 941]
out[OY:OY + 1672, OX:OX + 941] = sub * (1 - a[..., None]) + o.astype(np.float32) * a[..., None]
cv2.imwrite(f"{H}/prep/CRY2-CANVAS.png", np.clip(out + 0.5, 0, 255).astype(np.uint8)); cv2.imwrite(f"{H}/prep/masks/C2_paste.png", (a * 255).astype(np.uint8))
json.dump(dict(inliers=ni, median_px=round(med, 2), scale=round(s, 5), offset=[OX, OY], canvas=[CW, CH]), open(f"{H}/prep/cry2_wide.json", "w"), indent=1)
print(ni, med, s)
