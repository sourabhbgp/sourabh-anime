"""S1L-v1 prep: every face/mouth drawing as a FULL plate on its setup's base, so the room is always the base's pixels.
- G (base S-G1): S-G0, lift_1..6, S-G1, S-G2 (mouth only), fade_1..6, S-G3.  H (base S-H1 / S-H2 body): S-H2, open_1..6, S-H1.
- M (base S-M1): M2 = S-M1 + S-M2's mouth.  C (base S-C1): C2 = S-C1 + S-C2's mouth.
In-between cells (3x2 grids, white gutters) are scaled to their face box and registered on the room around the head
(SIFT similarity on the background, then ECC affine on a ring band just outside the head), colour matched on that ring,
and pasted with ONE fixed feathered head+hair+neck mask per setup (dress, hands, room stay the base).
Run: ~/Desktop/blender-experiments/.venv/bin/python build/s1-light/prep_light.py   -> build/s1-light/prep/plates/*.png, prep/light.json"""
import os, sys, json, numpy as np, cv2
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); import reg, headreg
P = os.path.abspath(f"{H}/../.."); B = f"{P}/board/chatgpt/s1-light"; # v1: prep/plates (grow 10, feather 11); v2: S1L_PREP=plates2 -> grow 24, feather 22 (softer edge: no ghost line)
O = f"{H}/prep/" + os.environ.get("S1L_PREP", "plates"); os.makedirs(O, exist_ok=True)
GROW, FEATH = (24, 22) if os.environ.get("S1L_PREP") == "plates2" else (10, 11)
BOX = {"G": (0, 0, 840, 840), "H": (50, 0, 941, 891)}

def load(n):
    a = cv2.imread(f"{B}/{n}.png")
    if a.shape[0] < 1672: a = cv2.copyMakeBorder(a, 0, 1672 - a.shape[0], 0, 0, cv2.BORDER_REPLICATE)
    return a[:1672, :941]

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
    return [a[y0 + 2:y1 - 2, x0 + 2:x1 - 2] for y0, y1 in ys for x0, x1 in xs]

def head(k, n, grow=0):
    m = np.zeros((n, n), np.uint8)
    if k == "G":
        cv2.ellipse(m, (300, 405), (275 + grow, 305 + grow), 0, 0, 360, 255, -1)
        cv2.rectangle(m, (170 - grow, 520), (530 + grow, 715 + grow), 255, -1)
    else:
        cv2.ellipse(m, (305, 560), (325 + grow, 385 + grow), 0, 0, 360, 255, -1)
    return m

def edge_fade(k, n):
    r = np.arange(n, dtype=np.float32); e = np.ones((n, n), np.float32)
    ramp_hi = np.clip((n - 1 - r - 4) / 36, 0, 1)                 # right and bottom box edges sit inside the frame
    e *= ramp_hi[:, None]; e *= ramp_hi[None, :]
    if k == "H": e *= np.clip((r - 4) / 36, 0, 1)[None, :]           # H box starts at x=50
    return e

def paste_mask(k, n):
    m = cv2.GaussianBlur(head(k, n, GROW).astype(np.float32) / 255, (0, 0), FEATH)
    return m * edge_fade(k, n)

def ring(k, n):
    r = cv2.subtract(head(k, n, 110), head(k, n, 15))
    r[:6] = 0; r[-6:] = 0; r[:, :6] = 0; r[:, -6:] = 0
    return r

def register(c, base, k):
    n = base.shape[0]; rg = ring(k, n); bg = 255 - head(k, n, 15); bg[:6] = 0; bg[-6:] = 0; bg[:, :6] = 0; bg[:, -6:] = 0
    M, ninl, med = reg.sift_sim(c, base, bg, bg)
    M2 = reg.ecc_refine(c, base, M, rg, affine=True)
    w = reg.warp(c, M2, (n, n)); w = reg.colour_match(w, base, rg)
    return w, M2, ninl, med, reg.bg_diff(w, base, rg)

FACE = {"G": ((330, 440), (150, 190)), "H": ((380, 610), (175, 205))}
def headfit(w, f0, f1, u, k):
    """the redrawn cell's head is put on the straight path from the start head (u=0) to the end head (u=1):
    whole-cell similarity found on the face only (edges), so the head does not pulse or jump between drawings"""
    n = w.shape[0]; m = np.zeros((n, n), np.uint8); c, ax = FACE[k]; cv2.ellipse(m, c, ax, 0, 0, 360, 255, -1)
    rng = 45 if k == "H" else 27
    _, e0, p0 = headreg.search(w, f0, m, c, rng=rng, srange=(0.95, 1.05))
    _, e1, p1 = headreg.search(w, f1, m, c, rng=rng, srange=(0.95, 1.05))
    q = [a * (1 - u) + b * u for a, b in zip(p0, p1)]
    M = headreg.sim(q[0], q[1], q[2], c)
    return reg.warp(w, M, (n, n)), dict(to_start=p0, to_end=p1, used=[round(x, 3) for x in q])

def mouth_patch(base, other, ctr, ax, feather=6):
    m = np.zeros(base.shape[:2], np.uint8); cv2.ellipse(m, ctr, ax, 0, 0, 360, 255, -1)
    m = cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), feather)[..., None]
    return (base * (1 - m) + other * m).astype(np.uint8)

def main():
    rep = {}
    def put(name, img): cv2.imwrite(f"{O}/{name}.png", img)
    # ---- G ----
    g1 = load("S-G1"); x0, y0, x1, y1 = BOX["G"]; n = x1 - x0; bG = g1[y0:y1, x0:x1]; mG = paste_mask("G", n)[..., None]
    cv2.imwrite(f"{O}/../maskG_{os.path.basename(O)}.png", (mG[..., 0] * 255).astype(np.uint8))
    def compG(face):
        o = g1.copy(); o[y0:y1, x0:x1] = (bG * (1 - mG) + face * mG + 0.5).astype(np.uint8); return o
    FW = {}
    for nm in ("S-G0", "S-G3"):
        A = load(nm); M, ni, med = reg.sift_sim(A, g1); w = reg.warp(A, M, (941, 1672))
        put(nm[2:], compG(w[y0:y1, x0:x1])); FW[nm] = w[y0:y1, x0:x1]; rep[nm] = dict(inl=ni, med=round(med, 2), M=np.round(M, 4).tolist())
    put("G1", g1)
    G0f, G3f = FW["S-G0"], FW["S-G3"]
    A = load("S-G2"); M, ni, med = reg.sift_sim(A, g1); g2 = reg.warp(A, M, (941, 1672))
    put("G2", mouth_patch(g1, g2, (440, 560), (95, 55)))
    for s in ("lift", "fade"):
        for j, c in enumerate(cells(f"{B}/ib/ib-{s}.png")):
            c = cv2.resize(c, (n, n), interpolation=cv2.INTER_LANCZOS4)
            w, M, ni, med, d = register(c, bG, "G")
            f0, f1 = (G0f, bG) if s == "lift" else (bG, G3f)
            w, hf = headfit(w, f0, f1, (j + 1) / 7, "G"); put(f"{s}{j + 1}", compG(w))
            rep[f"{s}{j + 1}"] = dict(inl=ni, med=round(med, 2), ringdiff=round(d, 2), head=hf, M=np.round(M, 4).tolist())
    # ---- H ----
    h1 = load("S-H1"); A = load("S-H2")
    bgm = np.zeros((1672, 941), np.uint8); bgm[:330] = 255; bgm[:700, 760:] = 255
    M, ni, med = reg.sift_sim(A, h1, bgm, bgm); M = reg.ecc_refine(A, h1, M, bgm, affine=True); h2 = reg.warp(A, M, (941, 1672))
    rep["S-H2"] = dict(inl=ni, med=round(med, 2), M=np.round(M, 4).tolist(), topdiff=round(reg.bg_diff(h2, h1, bgm), 2))
    put("H1", h1); put("H2", h2)
    x0, y0, x1, y1 = BOX["H"]; n = x1 - x0; mH = paste_mask("H", n)[..., None]
    cv2.imwrite(f"{O}/../maskH_{os.path.basename(O)}.png", (mH[..., 0] * 255).astype(np.uint8))
    for j, c in enumerate(cells(f"{B}/ib/ib-open.png")):
        c = cv2.resize(c, (n, n), interpolation=cv2.INTER_LANCZOS4)
        w, M, ni, med, d = register(c, h1[y0:y1, x0:x1], "H")
        w, hf = headfit(w, h2[y0:y1, x0:x1], h1[y0:y1, x0:x1], (j + 1) / 7, "H")
        rep[f"open{j + 1}"] = dict(inl=ni, med=round(med, 2), ringdiff=round(d, 2), head=hf, M=np.round(M, 4).tolist())
        for bn, bimg in (("b2", h2), ("b1", h1)):          # the body below the face box comes from H2 early, H1 late
            o = bimg.copy(); bb = bimg[y0:y1, x0:x1]; o[y0:y1, x0:x1] = (bb * (1 - mH) + w * mH + 0.5).astype(np.uint8)
            put(f"open{j + 1}_{bn}", o)
    # ---- M, C mouths ----
    m1 = load("S-M1"); A = load("S-M2"); M, ni, med = reg.sift_sim(A, m1); m2 = reg.warp(A, M, (941, 1672))
    put("M1", m1); put("M2", mouth_patch(m1, m2, (552, 505), (48, 36), 5))
    c1 = load("S-C1"); A = load("S-C2"); M, ni, med = reg.sift_sim(A, c1); c2 = reg.warp(A, M, (941, 1672))
    put("C1", c1); put("C2", mouth_patch(c1, c2, (598, 578), (70, 52), 6))
    put("D1", load("L-D1"))
    json.dump(rep, open(f"{O}/../{os.path.basename(O)}.json", "w"), indent=1)
    for k, v in rep.items(): print(k, {a: b for a, b in v.items() if a != "M"})

if __name__ == "__main__": main()
