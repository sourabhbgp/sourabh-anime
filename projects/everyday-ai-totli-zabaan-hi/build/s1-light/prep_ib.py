"""S1L-v1 prep 1: cut the in-between grids (3x2, white gutters), scale each cell to its face box, register it on the
static room (SIFT on the background outside the head, then ECC), colour-match it to the base plate, and build ONE
feathered paste mask per setup (head, hair, shoulders only). Also registers S-G0/S-G3 (face pastes onto S-G1) and S-H2
onto S-H1. Run: ~/Desktop/blender-experiments/.venv/bin/python build/s1-light/prep_ib.py
Out: build/s1-light/prep/ib/<seq>_<k>.png (box-size, registered), prep/mask_G.png, mask_H.png, prep/ib.json"""
import os, sys, json, numpy as np, cv2
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); import reg
P = os.path.abspath(f"{H}/../.."); B = f"{P}/board/chatgpt/s1-light"; O = f"{H}/prep/ib"; os.makedirs(O, exist_ok=True)
BOX = {"G": (0, 0, 840, 840), "H": (50, 0, 941, 891)}
SEQ = {"lift": ("G", "S-G0", "S-G1"), "fade": ("G", "S-G1", "S-G3"), "open": ("H", "S-H2", "S-H1")}
BASE = {"G": "S-G1", "H": "S-H1"}

def region(k, n):
    """generous head + hair + shoulders region in box px (uint8 0/255)"""
    m = np.zeros((n, n), np.uint8)
    if k == "G":
        cv2.ellipse(m, (285, 390), (300, 345), 0, 0, 360, 255, -1)       # head and hair
        cv2.ellipse(m, (340, 800), (430, 170), 0, 0, 360, 255, -1)       # neck, shoulders, top of the dress
    else:
        cv2.ellipse(m, (330, 470), (345, 400), 0, 0, 360, 255, -1)
        cv2.ellipse(m, (380, 880), (520, 230), 0, 0, 360, 255, -1)
    return m

def cells(path):
    a = cv2.imread(path); g = cv2.cvtColor(a, cv2.COLOR_BGR2GRAY)
    def runs(v):
        idx = np.where(v > 0.97)[0]; r = []
        for i in idx:
            if r and i == r[-1][1] + 1: r[-1][1] = i
            else: r.append([i, i])
        return r
    cr = runs((g > 235).mean(0)); rr = runs((g > 235).mean(1))
    xs = [(cr[i][1] + 1, cr[i + 1][0]) for i in range(3)]; ys = [(rr[i][1] + 1, rr[i + 1][0]) for i in range(2)]
    out = []
    for y0, y1 in ys:
        for x0, x1 in xs:
            out.append(a[y0 + 2:y1 - 2, x0 + 2:x1 - 2])                   # 2 px off the gutter anti-alias
    return out

def load(n):
    a = cv2.imread(f"{B}/{n}.png")
    if a.shape[0] < 1672: a = cv2.copyMakeBorder(a, 0, 1672 - a.shape[0], 0, 0, cv2.BORDER_REPLICATE)
    return a

def main():
    rep = {}
    for k in ("G", "H"):
        x0, y0, x1, y1 = BOX[k]; n = x1 - x0
        base = load(BASE[k])[y0:y1, x0:x1]
        R = region(k, n); bg = cv2.erode(255 - R, np.ones((25, 25), np.uint8)); bg[: 8] = 0; bg[-8:] = 0; bg[:, :8] = 0; bg[:, -8:] = 0
        diffs = np.zeros((n, n), np.float32)
        for s, (kk, a0, a1) in SEQ.items():
            if kk != k: continue
            for j, c in enumerate(cells(f"{B}/ib/ib-{s}.png")):
                c = cv2.resize(c, (n, n), interpolation=cv2.INTER_LANCZOS4)
                d0 = reg.bg_diff(c, base, bg)
                M, ninl, med = reg.sift_sim(c, base, bg, bg)
                M = reg.ecc_refine(c, base, M, bg)
                w = reg.warp(c, M, (n, n))
                w = reg.colour_match(w, base, bg)
                d1 = reg.bg_diff(w, base, bg)
                cv2.imwrite(f"{O}/{s}_{j + 1}.png", w)
                sc = float(np.sqrt(abs(np.linalg.det(M[:, :2]))))
                rep[f"{s}_{j + 1}"] = dict(inliers=ninl, med_px=round(med, 2), scale=round(sc, 4), tx=round(float(M[0, 2]), 1), ty=round(float(M[1, 2]), 1),
                                          bgdiff_before=round(d0, 2), bgdiff_after=round(d1, 2))
                bd = np.abs(cv2.GaussianBlur(w, (0, 0), 6).astype(np.float32) - cv2.GaussianBlur(base, (0, 0), 6).astype(np.float32)).mean(2)
                diffs = np.maximum(diffs, bd)
        # paste mask: where the drawings really change (blurred diff), inside the generous head/shoulder region
        ch = ((diffs > 10) & (R > 0)).astype(np.uint8) * 255
        ch = cv2.morphologyEx(ch, cv2.MORPH_CLOSE, np.ones((41, 41), np.uint8))
        cnt, _ = cv2.findContours(ch, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        fill = np.zeros_like(ch)
        for c in cnt:
            if cv2.contourArea(c) > 3000: cv2.drawContours(fill, [c], -1, 255, -1)
        fill = cv2.dilate(fill, np.ones((31, 31), np.uint8)) & R
        m = cv2.GaussianBlur(fill.astype(np.float32) / 255, (0, 0), 12)
        # fade to 0 at the box edges that are inside the frame (G: right and bottom; H: left, right and bottom)
        e = np.ones((n, n), np.float32); r = np.arange(n, dtype=np.float32)
        ramp = np.clip((n - 1 - r - 6) / 40, 0, 1)
        e *= ramp[:, None]; e *= ramp[None, :]
        if k == "H": e *= np.clip((r - 6) / 40, 0, 1)[None, :]
        m *= e
        cv2.imwrite(f"{H}/prep/mask_{k}.png", (m * 255).astype(np.uint8))
        rep[f"mask_{k}_area"] = round(float(m.mean()), 3)
    # S-G0 / S-G3 / S-H2 against their base (whole plate)
    for a, b in (("S-G0", "S-G1"), ("S-G2", "S-G1"), ("S-G3", "S-G1"), ("S-H2", "S-H1"), ("S-M2", "S-M1"), ("S-C2", "S-C1")):
        A, Bm = load(a), load(b); M, ninl, med = reg.sift_sim(A, Bm)
        rep[f"{a}->{b}"] = dict(inliers=ninl, med_px=round(med, 2), M=np.round(M, 4).tolist())
        cv2.imwrite(f"{H}/prep/{a}_reg.png", reg.warp(A, M, (941, 1672)))
    json.dump(rep, open(f"{H}/prep/ib.json", "w"), indent=1)
    for k, v in rep.items(): print(k, v)

if __name__ == "__main__": main()
