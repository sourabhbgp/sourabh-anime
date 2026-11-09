"""S1L-v3 face states with the HEAD LOCKED (Sourabh on v2: "like a bulb blinking on and off in different positions").
Per angle ONE base drawing (D: L-D1, P: v3/P1, H: S-H1). Every state is a Codex in-place edit of that base; it is
registered to the base on the face (ECC affine on the blurred face with the eye and mouth regions masked out), colour
matched on a ring round the paste region, and only a small feathered region is pasted:
  eyes  = both eyes + brows (one rotated ellipse)       -> expression changes (down, mid, hope, drain, hurt)
  lids  = the two eyes only (no brows)                  -> blinks (closed)
  mouth = the mouth                                     -> P-ai flap, drain / hurt corners
  hand  = P's left hand (pat lift)
Outside each region the plate IS the base (diff 0 by construction).
Run (repo root): ~/Desktop/blender-experiments/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/s1-light-v3/faces.py
Out: build/s1-light-v3/plates/<name>.png (941x1672 full plates), masks/<angle>_<region>.png, check/*.png"""
import os, json, numpy as np, cv2
H = os.path.dirname(os.path.abspath(__file__)); P = os.path.abspath(f"{H}/../.."); B = f"{P}/board/chatgpt/s1-light"; V3 = f"{B}/v3"
O = f"{H}/plates"; MK = f"{H}/masks"; CK = f"{H}/check"
for d in (O, MK, CK): os.makedirs(d, exist_ok=True)

def load(p):
    a = cv2.imread(p)
    if a.shape[:2] != (1672, 941):
        a = cv2.copyMakeBorder(a, 0, max(0, 1672 - a.shape[0]), 0, max(0, 941 - a.shape[1]), cv2.BORDER_REPLICATE)[:1672, :941]
    return a

# landmarks measured on the bases (gridded full-size crops): eye centres L/R (picture left/right), brows, mouth, face roi
ANG = {
    "D": dict(base=f"{B}/L-D1.png", eL=(275, 580), eR=(395, 537), bL=(270, 520), bR=(400, 487), m=(380, 670), bi=(330, 482), bir=13, roi=(170, 400, 480, 760)),
    "P": dict(base=f"{V3}/P1.png", eL=(200, 538), eR=(273, 513), bL=(183, 505), bR=(263, 485), m=(260, 598), bi=(228, 485), bir=11, roi=(110, 420, 350, 680)),
    "H": dict(base=f"{B}/S-H1.png", eL=(350, 646), eR=(517, 587), bL=(325, 575), bR=(500, 512), m=(492, 767), bi=(425, 508), bir=16, roi=(170, 400, 680, 860)),
    # v3.1 ending: the two-shot after he has gone (P1 edited: him removed, the button in her hand); same landmarks as P
    "Q": dict(base=f"{V3}/P-empty.png", eL=(200, 538), eR=(273, 513), bL=(183, 505), bR=(263, 485), m=(260, 598), bi=(228, 485), bir=11, roi=(110, 420, 350, 680)),
    # v3.2 ending: the top view (T1, new), her eyes on the empty floor where he stood, the button in her hand
    "T": dict(base=f"{V3}/T1.png", eL=(320, 324), eR=(369, 306), bL=(312, 305), bR=(362, 289), m=(362, 357), bi=(340, 287), bir=6, roi=(270, 250, 420, 380)),
}
# states: name -> (angle, source image, regions)
STATES = {
    "D-closed": ("D", f"{V3}/D-closed.png", ["lids"]),
    "D-hurt":   ("D", f"{V3}/D-hurt.png", ["eyes", "mouth"]),
    "P-down":   ("P", f"{V3}/P-down.png", ["lids", "mouth"]),   # lids only: its brows sit 10 px lower (ghost brows in the blink)
    "P-closed": ("P", f"{V3}/P-closed.png", ["lids"]),
    "P-mid":    ("P", f"{V3}/P-mid.png", ["lids"]),
    "P-ai":     ("P", f"{V3}/P-ai.png", ["mouth"]),
    "P-drain":  ("P", f"{V3}/P-drain.png", ["eyes", "mouth"]),
    "P-lift":   ("P", f"{V3}/P-lift.png", ["hand"]),
    "H-flinch": ("H", f"{V3}/H-flinch.png", ["eyes", "mouth"]),
    "H-closed": ("H", f"{V3}/H-closed.png", ["lids"]),
    "H-shrug":  ("H", f"{V3}/H-shrug.png", ["body"]),        # v3.2 startle: shoulders hitched up and in (peak)
    "H-shrug-half": ("H", f"{V3}/H-shrug-half.png", ["body"]),  # half-way release
    "T-closed": ("T", f"{V3}/T-closed.png", ["lids"]),
    "T-sad":    ("T", f"{V3}/T-sad.png", ["eyes", "mouth"]),
    "T-lift":   ("T", f"{V3}/T-lift.png", ["hand"]),
    "Q-mid":    ("Q", f"{V3}/P-mid.png", ["lids"]),          # eyes on the empty spot where he stood
    "Q-closed": ("Q", f"{V3}/P-closed.png", ["lids"]),
    "Q-sad":    ("Q", f"{V3}/P-drain.png", ["mouth"]),       # the small smile gone
    "Q-lift":   ("Q", f"{V3}/P-empty-lift.png", ["hand"]),   # the hand with the button lifted
}

def geo(a):
    eL, eR = np.float32(a["eL"]), np.float32(a["eR"]); d = float(np.linalg.norm(eR - eL))
    ang = float(np.degrees(np.arctan2(eR[1] - eL[1], eR[0] - eL[0]))); return eL, eR, d, ang

def region(k, r, feather=True):
    a = ANG[k]; eL, eR, d, ang = geo(a); m = np.zeros((1672, 941), np.float32)
    def ell(c, ax, an=ang): cv2.ellipse(m, (int(c[0]), int(c[1])), (int(ax[0]), int(ax[1])), an, 0, 360, 1.0, -1)
    if r == "lids":
        for e in (eL, eR): ell(e, (0.40 * d, 0.21 * d))
        sig = 0.05 * d
    elif r == "eyes":
        bL, bR = np.float32(a["bL"]), np.float32(a["bR"]); c = (eL + eR + bL + bR) / 4
        ell(c, (1.00 * d, 0.50 * d)); sig = 0.07 * d
    elif r == "mouth":
        ell(np.float32(a["m"]), (0.50 * d, 0.27 * d)); sig = 0.06 * d
    elif r == "body":        # H: everything below the jaw line (shoulders, neck, chest, arms, blanket) and the hair below the ear
        pts = np.array([(0, 790), (190, 805), (250, 860), (300, 885), (400, 900), (480, 895), (560, 868), (620, 828), (700, 795),
                        (941, 765), (941, 1672), (0, 1672)], np.int32)
        cv2.fillPoly(m, [pts], 1.0); sig = 6
    elif r == "hand" and k == "T":   # top view: her hand with the button, the cord near it, the shadow
        cv2.ellipse(m, (630, 800), (85, 100), -30, 0, 360, 1.0, -1); sig = 8
    elif r == "hand" and k == "Q":   # her hand with the button + the cord loop (redrawn with the lift) + the shadow
        cv2.ellipse(m, (515, 1085), (185, 150), 0, 0, 360, 1.0, -1); sig = 12
    elif r == "hand":        # P's left hand on the sheet + room above it for the lift and its shadow
        cv2.ellipse(m, (585, 1110), (110, 115), -20, 0, 360, 1.0, -1); sig = 10
    if feather: m = cv2.GaussianBlur(m, (0, 0), sig)
    if r == "eyes":                                            # the bindi always stays the base's (no bindi jump)
        h = np.zeros_like(m); cv2.circle(h, a["bi"], a["bir"], 1.0, -1)
        m = m * (1 - (cv2.GaussianBlur(h, (0, 0), 2.5) if feather else h))
    return np.clip(m, 0, 1)

def reg_mask(k, regions):
    """where to register: the face roi minus every region that may change (eyes, mouth), plus no hand"""
    x0, y0, x1, y1 = ANG[k]["roi"]; m = np.zeros((1672, 941), np.uint8); m[y0:y1, x0:x1] = 255
    for r in ("eyes", "mouth"):
        m[region(k, r, False) > 0] = 0
    return m

def register(src, base, k, regions):
    """warp src onto base. Face: ECC affine on the blurred grey face (changing regions masked out). Hand: ECC on the
    blanket and arm round the hand."""
    if regions == ["body"]:   # register on the head (face, hair, pillow above the jaw), which must not move
        m = np.zeros((1672, 941), np.uint8); m[250:860, 120:820] = 255; m[region(k, "body", False) > 0] = 0
        for r in ("eyes", "mouth"): m[region(k, r, False) > 0] = 0
    elif regions == ["hand"] and k == "T":
        m = np.zeros((1672, 941), np.uint8); m[600:1000, 450:850] = 255; m[region(k, "hand", False) > 0] = 0
    elif regions == ["hand"]:
        m = np.zeros((1672, 941), np.uint8); m[800:1400, 200:900] = 255; m[region(k, "hand", False) > 0] = 0
    else:
        m = reg_mask(k, regions)
    g = lambda a: cv2.GaussianBlur(cv2.cvtColor(a, cv2.COLOR_BGR2GRAY).astype(np.float32), (0, 0), 2.0)
    W = np.eye(2, 3, dtype=np.float32)
    crit = (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 300, 1e-6)
    try:
        _, W = cv2.findTransformECC(g(base), g(src), W, cv2.MOTION_AFFINE, crit, m, 5)
    except cv2.error as e:
        print("ECC failed", e);
    w = cv2.warpAffine(src, W, (941, 1672), flags=cv2.INTER_LANCZOS4 | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
    return w, W

def colour_match(w, base, M):
    ring = (cv2.GaussianBlur((M > 0.02).astype(np.float32), (0, 0), 12) > 0.02) & (M < 0.02)
    out = w.astype(np.float32)
    for c in range(3):
        a, b = out[..., c][ring], base[..., c][ring].astype(np.float32)
        out[..., c] = (out[..., c] - a.mean()) * (b.std() / (a.std() + 1e-6)) + b.mean()
    return np.clip(out, 0, 255)

def local(w, base, Mr):
    """refine the registered state on a ring just outside the paste region (where the seam would show): ECC euclidean
    on the blurred grey ring, so the features at the region's edge sit exactly on the base"""
    core = Mr > 0.02; big = cv2.dilate(core.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (61, 61)))
    ring = ((big > 0) & ~(Mr > 0.5)).astype(np.uint8) * 255
    g = lambda a: cv2.GaussianBlur(cv2.cvtColor(np.clip(a, 0, 255).astype(np.uint8), cv2.COLOR_BGR2GRAY).astype(np.float32), (0, 0), 1.5)
    W = np.eye(2, 3, dtype=np.float32)
    try:
        _, W = cv2.findTransformECC(g(base), g(w), W, cv2.MOTION_EUCLIDEAN, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 300, 1e-6), ring, 3)
    except cv2.error as e: print("local ECC failed", e)
    return cv2.warpAffine(w.astype(np.float32), W, (941, 1672), flags=cv2.INTER_LANCZOS4 | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE), W

def no_bindi(w, k):
    """paint the state's own bindi out (inpaint) so only the base's bindi shows (H-flinch drew it 10 px lower: a double dot)"""
    a = ANG[k]; _, _, d, _ = geo(a); x, y = a["bi"]; r = int(0.45 * d)
    s = w[y - r:y + r, x - r:x + r].astype(np.int32); B_, G_, R_ = s[..., 0], s[..., 1], s[..., 2]
    m = ((R_ > 65) & (R_ - G_ > 45) & (G_ < 50) & (B_ < 50)).astype(np.uint8)
    n, lab, st, cen = cv2.connectedComponentsWithStats(m)        # keep only round dark-red blobs (bindis), never brows
    keep = np.zeros_like(m)
    for i in range(1, n):
        ww, hh, ar = st[i, 2], st[i, 3], st[i, 4]
        if 15 <= ar <= 1500 and 0.6 < ww / max(hh, 1) < 1.6 and ar > 0.5 * ww * hh: keep[lab == i] = 255
    print("  bindi blobs painted out:", int((keep > 0).sum()), "px")
    m = cv2.dilate(keep, np.ones((7, 7), np.uint8))
    out = np.clip(w, 0, 255).astype(np.uint8).copy()
    out[y - r:y + r, x - r:x + r] = cv2.inpaint(out[y - r:y + r, x - r:x + r], m, 6, cv2.INPAINT_TELEA)
    return out.astype(np.float32)

def bindi(out, base, k):
    """bindi centre (dark red dot) in the result minus in the base, px"""
    def c(a):
        x0, y0, x1, y1 = ANG[k]["roi"]; s = a[y0:y1, x0:x1].astype(int)
        m = (s[..., 2] > 70) & (s[..., 2] < 200) & (s[..., 1] < 40) & (s[..., 0] < 50)
        ys, xs = np.nonzero(m); return np.array([xs.mean(), ys.mean()]) if len(xs) else np.array([np.nan, np.nan])
    return np.round(c(out) - c(base), 2).tolist()

def feat_err(w, base, k):
    """residual misregistration: phase correlation on the nose/bindi strip (outside the paste regions)"""
    a = ANG[k]; eL, eR, d, _ = geo(a); cx, cy = int((eL[0] + eR[0]) / 2), int((eL[1] + eR[1]) / 2 + 0.45 * d)
    r = int(0.35 * d); sl = (slice(cy - r, cy + r), slice(cx - r, cx + r))
    g = lambda x: cv2.cvtColor(x[sl].astype(np.uint8), cv2.COLOR_BGR2GRAY).astype(np.float32)
    (dx, dy), _ = cv2.phaseCorrelate(g(base), g(w)); return round(dx, 2), round(dy, 2)

def main():
    rep = {}; bases = {k: load(a["base"]) for k, a in ANG.items()}
    for k, b in bases.items():
        cv2.imwrite(f"{O}/{k}-base.png", b)
        for r in ("lids", "eyes", "mouth") + (("hand",) if k in ("P", "Q", "T") else ()) + (("body",) if k == "H" else ()):
            cv2.imwrite(f"{MK}/{k}_{r}.png", (region(k, r) * 255).astype(np.uint8))
    for name, (k, src, regs) in STATES.items():
        if not os.path.exists(src): print("missing", src); continue
        base = bases[k]; s = load(src); w0, W = register(s, base, k, regs)
        if "eyes" in regs: w0 = no_bindi(w0, k)
        M = np.zeros((1672, 941), np.float32); out = base.astype(np.float32); Ws = {}
        for r in regs:                       # each region: local refinement on the ring round it, then paste
            Mr = region(k, r); w, Wl = local(w0, base, Mr); Ws[r] = np.round(Wl, 3).tolist()
            w = colour_match(w, base, Mr)
            out = out * (1 - Mr[..., None]) + w * Mr[..., None]; M = np.maximum(M, Mr)
        out = np.clip(out + 0.5, 0, 255).astype(np.uint8); cv2.imwrite(f"{O}/{name}.png", out)
        np.save(f"{O}/{name}_mask.npy", M)
        outside = np.abs(out.astype(int) - base.astype(int)).max(2)[M < 1e-4].max()
        rep[name] = dict(W=np.round(W, 4).tolist(), local=Ws, bindi=bindi(out, base, k) if "eyes" in regs else None, outside_max=int(outside))
        print(name, rep[name])
    json.dump(rep, open(f"{H}/faces.json", "w"), indent=1)

if __name__ == "__main__": main()
