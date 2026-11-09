"""S1L-v2 prep for the F shot (K-11d plate, 941x1672):
- walk drawings: cells of v2/walk1.png (cell 1 only), walk1b.png, walk2.png (3x2 grids of the crop X0..X1, Y0..Y1),
  each scaled to the crop, registered on the room (SIFT similarity + ECC on everything but the man), and pasted on the
  K-11d plate with a feathered mask of where the man is (cell vs plate difference, cleaned). walkC = K-11c's own man
  pasted the same way, K11d = the plate.
- lone pat layers lp_lift / lp_peak / lp_down: v2/pat-*.png registered on K-11d, one fixed feathered mask over the hand,
  button and cord (RGBA, alpha = mask).
Run: ~/Desktop/blender-experiments/.venv/bin/python build/s1-light/prep_v2.py  -> build/s1-light/prep/walk/*.png, walk.json"""
import os, sys, json, numpy as np, cv2
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); import reg, prep_light as pl
P = os.path.abspath(f"{H}/../.."); V = f"{P}/board/chatgpt/s1-light/v2"; O = f"{H}/prep/walk"; os.makedirs(O, exist_ok=True)
X0, Y0, X1, Y1 = 380, 260, 940, 1100
PL = cv2.imread(f"{V}/refs/K-11d-941.png"); BC = PL[Y0:Y1, X0:X1]

def person_mask(cell, base):
    d = np.abs(cv2.GaussianBlur(cell, (0, 0), 3).astype(np.float32) - cv2.GaussianBlur(base, (0, 0), 3).astype(np.float32)).max(2)
    m = ((d > 38) | (cell.max(2) < 95)).astype(np.uint8)          # dark shirt/hair/jeans over the dark TV: no hole
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    keep = np.zeros_like(m)
    for i in range(1, n):
        if st[i, 4] > 1500: keep[lab == i] = 1
    ff = keep.copy(); tmp = np.zeros((ff.shape[0] + 2, ff.shape[1] + 2), np.uint8); cv2.floodFill(ff, tmp, (0, 0), 1); keep = keep | (1 - ff)
    keep = cv2.dilate(keep, np.ones((15, 15), np.uint8))
    a = cv2.GaussianBlur(keep.astype(np.float32), (0, 0), 6)
    e = np.ones_like(a); r = 20                                                   # fade at the crop edge inside the frame
    for k in range(r): f = (k + 1) / r; e[k, :] = np.minimum(e[k, :], f); e[:, k] = np.minimum(e[:, k], f); e[-1 - k, :] = np.minimum(e[-1 - k, :], f)
    return a * e, float(keep.mean())

def place(cell, name, rep):
    c = cv2.resize(cell, (X1 - X0, Y1 - Y0), interpolation=cv2.INTER_LANCZOS4)
    M, ni, med = reg.sift_sim(c, BC)
    w = reg.warp(c, M, (X1 - X0, Y1 - Y0))
    m0, _ = person_mask(w, BC); bg = ((m0 < 0.05) * 255).astype(np.uint8)
    M = reg.ecc_refine(c, BC, M, bg); w = reg.warp(c, M, (X1 - X0, Y1 - Y0)); w = reg.colour_match(w, BC, bg)
    m, area = person_mask(w, BC)
    o = PL.astype(np.float32).copy(); sub = o[Y0:Y1, X0:X1]
    o[Y0:Y1, X0:X1] = sub * (1 - m[..., None]) + w * m[..., None]
    cv2.imwrite(f"{O}/{name}.png", np.clip(o + 0.5, 0, 255).astype(np.uint8))
    ys, xs = np.where(m > 0.5)
    rep[name] = dict(inl=ni, med=round(med, 2), bgdiff=round(reg.bg_diff(w, BC, bg), 2), area=round(area, 3),
                     bbox=[int(xs.min()) + X0, int(ys.min()) + Y0, int(xs.max()) + X0, int(ys.max()) + Y0] if len(xs) else None)

def main():
    rep = {}
    cv2.imwrite(f"{O}/K11d.png", PL)
    place(pl.cells(f"{V}/walk1.png")[0], "walk1_1", rep)
    for j, c in enumerate(pl.cells(f"{V}/walk1b.png")): place(c, f"walk1b_{j + 1}", rep)
    for j, c in enumerate(pl.cells(f"{V}/walk2.png")): place(c, f"walk2_{j + 1}", rep)
    place(cv2.imread(f"{V}/refs/K-11c-941.png")[Y0:Y1, X0:X1], "walkC", rep)
    # lone pats
    hm = np.zeros(PL.shape[:2], np.float32); cv2.ellipse(hm, (735, 1370), (190, 125), -20, 0, 360, 1, -1)
    cv2.ellipse(hm, (600, 1440), (130, 70), -10, 0, 360, 1, -1)                     # wrist + cord loop
    hm = cv2.GaussianBlur(hm, (0, 0), 12)
    for n in ("lift", "peak", "down"):
        a = cv2.resize(cv2.imread(f"{V}/pat-{n}.png"), (941, 1672), interpolation=cv2.INTER_LANCZOS4)
        bgm = ((hm < 0.01) * 255).astype(np.uint8)
        M, ni, med = reg.sift_sim(a, PL, bgm, bgm); w = reg.warp(a, M, (941, 1672)); w = reg.colour_match(w, PL, bgm)
        # (tried 2026-11-09: moving each drawing so its button sits on a straight lift path, and a tight diff mask: the
        # forearm then broke at the sleeve. Kept as Codex drew them, with the one fixed hand mask.)
        cv2.imwrite(f"{O}/lp_{n}.png", np.dstack([w, (hm * 255).astype(np.uint8)]))
        rep[f"lp_{n}"] = dict(inl=ni, med=round(med, 2), M=np.round(M, 4).tolist(), bgdiff=round(reg.bg_diff(w, PL, bgm), 2))
    json.dump(rep, open(f"{H}/prep/walk.json", "w"), indent=1)
    for k, v in rep.items(): print(k, {a: b for a, b in v.items() if a != "M"})
main()
