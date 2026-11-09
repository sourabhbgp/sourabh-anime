"""Scene 4 light (S4L-v1) prep: every drawing of a multi-drawing shot becomes a FULL plate on that shot's ONE base drawing.
A variant is registered to the base (SIFT similarity on the room, ECC refine), colour matched on a ring around its region,
and pasted ONLY inside a fixed feathered region mask (eyes, mouth, tear, arm, hand) built from where the variants differ
from the base inside a hand-set box. Outside the masks every plate IS the base (checked: max abs diff there = 0).
Bases: N-MASTER, REACH-A, TIP-A2, LOOK-A2, BELL-HAND-A, STR, SWL-A (with SWL-0 face/arm, SWL-IB arm, SWL-C arm), CRY-A.
In-between grids: REACH-IB cells 2-3, TIP-IB cell 2, SWL-IB cells 1-4 (each cell registered on the room, scale free).
Run: ~/Desktop/blender-experiments/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/s4-light/prep_s4.py
Out: build/s4-light/prep/<plate>.png, prep/masks/*.png, prep/prep.json"""
import os, sys, json, numpy as np, cv2
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, f"{H}/../s1-light"); import reg
P = os.path.abspath(f"{H}/../.."); B = f"{P}/board/chatgpt/s4-light"; NEW = f"{H}/new"
O = f"{H}/prep"; MK = f"{O}/masks"; os.makedirs(MK, exist_ok=True)
W, HH = 941, 1672
rep = {}

def load(n):
    for p in (f"{NEW}/{n}.png", f"{B}/v2/{n}.png", f"{B}/{n}.png"):
        if os.path.exists(p): a = cv2.imread(p); break
    if a.shape[:2] != (HH, W): a = cv2.resize(a, (W, HH), interpolation=cv2.INTER_LANCZOS4)
    return a

def grid_cells(path, xs, ys):
    a = cv2.imread(f"{B}/v2/{path}")
    return [a[y0:y1, x0:x1] for y0, y1 in ys for x0, x1 in xs]

def rect_mask(rects, shape=(HH, W)):
    m = np.zeros(shape, np.uint8)
    for r in rects:
        if r[0] == "poly": cv2.fillPoly(m, [np.int32(r[1])], 255)
        elif r[0] == "ell": cv2.ellipse(m, r[1], r[2], 0, 0, 360, 255, -1)
        else: x0, y0, x1, y1 = r; m[y0:y1, x0:x1] = 255
    return m

def to_base(src, base, bgmask=None, scale_free=False, ecc=True):
    """warp src onto base: SIFT similarity on the room (bgmask on base coords), ECC affine refine on the room"""
    msk_src = None
    if bgmask is not None and not scale_free: msk_src = bgmask
    M, ni, med = reg.sift_sim(src, base, msk_src, bgmask)
    if ecc and bgmask is not None and not scale_free:
        M = reg.ecc_refine(src, base, M, bgmask, affine=True)
    w = reg.warp(src, M, (W, HH))
    return w, dict(inl=ni, med=round(med, 2), M=np.round(M, 4).tolist())

def diff_mask(base, variants, allow, thr=14, grow=10, close=21):
    """union of |variant - base| > thr (light blur) inside the allowed area, closed, holes filled, grown"""
    u = np.zeros((HH, W), np.uint8)
    for v in variants:
        d = np.abs(cv2.GaussianBlur(v, (0, 0), 2).astype(np.float32) - cv2.GaussianBlur(base, (0, 0), 2).astype(np.float32)).max(2)
        u |= ((d > thr) & (allow > 0)).astype(np.uint8) * 255
    u = cv2.morphologyEx(u, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (close, close)))
    n, lab, st, _ = cv2.connectedComponentsWithStats(u)
    keep = np.zeros_like(u)
    for i in range(1, n):
        if st[i, 4] >= 60: keep[lab == i] = 255
    cs, _ = cv2.findContours(keep, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE); cv2.drawContours(keep, cs, -1, 255, -1)
    if grow: keep = cv2.dilate(keep, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * grow + 1, 2 * grow + 1)))
    return cv2.bitwise_and(keep, allow)

def soft(m, feather):
    """feathered alpha that is exactly 0 outside the (hard) mask m and reaches 1 inside: blur of an eroded core, clipped to m"""
    core = cv2.erode(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * feather + 1, 2 * feather + 1)))
    a = cv2.GaussianBlur(core.astype(np.float32) / 255, (0, 0), feather / 2.0)
    a = np.clip(a * 1.6, 0, 1); a[m == 0] = 0
    return a

def ring_of(m, r=26):
    big = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))); return cv2.subtract(big, m)

def paste(base, src, alpha, cm=True, mhard=None):
    s = src
    if cm and mhard is not None: s = reg.colour_match(src, base, ring_of(mhard))
    a = alpha[..., None]
    return (base.astype(np.float32) * (1 - a) + s.astype(np.float32) * a + 0.5).astype(np.uint8)

def save(name, img): cv2.imwrite(f"{O}/{name}.png", img)
def savem(name, a): cv2.imwrite(f"{MK}/{name}.png", (a * 255).astype(np.uint8))

def outside_check(name, plate, base, alpha):
    d = np.abs(plate.astype(np.int16) - base.astype(np.int16)).max(2)
    rep.setdefault("outside_mask_maxdiff", {})[name] = int(d[alpha == 0].max()) if (alpha == 0).any() else 0

def shot(base_name, plates, regions, plate_alias=None):
    """plates: {plate: [(variant image, region names)]}; regions: {region: (allowed area, thr, grow, feather, [variant images that define it])}"""
    base = load(base_name); save(f"{plate_alias or base_name}", base)
    alphas, hards = {}, {}
    for rn, (allow, thr, grow, fe, defs) in regions.items():
        hm = diff_mask(base, defs, allow, thr, grow); a = soft(hm, fe); alphas[rn] = a; hards[rn] = hm; savem(f"{base_name}_{rn}", a)
        rep.setdefault("mask_px", {})[f"{base_name}_{rn}"] = int((a > 0).sum())
    for pn, layers in plates.items():
        out = base.copy(); union = np.zeros((HH, W), np.float32)
        for img, rns in layers:
            for rn in rns:
                out = paste(out, img, alphas[rn], True, hards[rn]); union = np.maximum(union, alphas[rn])
        save(pn, out); outside_check(pn, out, base, union)
    return base, alphas, hards

# ------------------------------------------------------------------ N-MASTER: blink
nm = load("N-MASTER"); nbl, r = to_base(load("N-MASTER-BL"), nm, 255 - rect_mask([(120, 740, 320, 870)])); rep["N-MASTER-BL"] = r
shot("N-MASTER", {"N-MASTER_bl": [(nbl, ["eyes"])]}, {"eyes": (rect_mask([(160, 775, 262, 832)]), 12, 6, 5, [nbl])})

# ------------------------------------------------------------------ STR: blink
st = load("STR"); sbl, r = to_base(load("STR-BL"), st, 255 - rect_mask([(220, 500, 420, 640)])); rep["STR-BL"] = r
shot("STR", {"STR_bl": [(sbl, ["eyes"])]}, {"eyes": (rect_mask([(240, 530, 392, 615)]), 12, 7, 6, [sbl])})

# ------------------------------------------------------------------ LOOK: blink + eyes lift to the jug
la = load("LOOK-A2"); bgL = 255 - rect_mask([(0, 520, 900, 1250)])
lbl, r = to_base(load("LOOK-BL"), la, bgL); rep["LOOK-BL"] = r
lb, r = to_base(load("LOOK-B"), la, bgL); rep["LOOK-B"] = r
shot("LOOK-A2", {"LOOK_bl": [(lbl, ["eye"])], "LOOK_b": [(lb, ["eye"])]}, {"eye": (rect_mask([(185, 575, 256, 722)]), 12, 7, 5, [lbl, lb])})

# ------------------------------------------------------------------ LOOK v3 (QA: in LOOK-A2 the near, paralysed RIGHT arm reached): base LOOK-A
# (near right arm curled at her chest, far left arm reaching), blink and eyes-to-jug as in-place edits LOOKA-BL, LOOKA-B
if os.path.exists(f"{NEW}/LOOKA-B.png"):
    lk = load("LOOK-A"); bgK = 255 - rect_mask([(0, 520, 900, 1250)])
    kbl, r = to_base(load("LOOKA-BL"), lk, bgK); rep["LOOKA-BL"] = r
    kb, r = to_base(load("LOOKA-B"), lk, bgK); rep["LOOKA-B"] = r
    shot("LOOK-A", {"LOOKA_bl": [(kbl, ["eye"])], "LOOKA_b": [(kb, ["eye"])]}, {"eye": (rect_mask([(178, 628, 262, 724)]), 12, 7, 5, [kbl, kb])}, plate_alias="LOOKA")

# ------------------------------------------------------------------ REACH: arm (cells 2, 3), REACH-B
ra = load("REACH-A"); bgR = 255 - rect_mask([(170, 640, 560, 1070)])
rb, r = to_base(load("REACH-B"), ra, bgR); rep["REACH-B"] = r
RC = grid_cells("REACH-IB.png", [(3, 468), (474, 940)], [(2, 832), (838, 1667)])
rcw = []
for i in (1, 2):
    c = cv2.resize(RC[i], (W, HH), interpolation=cv2.INTER_LANCZOS4); w, r = to_base(c, ra, bgR); rep[f"REACH-IB{i + 1}"] = r; rcw.append(w)
armR = rect_mask([(285, 725, 545, 1050)])
shot("REACH-A", {"REACH_c2": [(rcw[0], ["arm"])], "REACH_c3": [(rcw[1], ["arm"])], "REACH_b": [(rb, ["arm"])]},
     {"arm": (armR, 16, 12, 8, [rb] + rcw)})

# ------------------------------------------------------------------ TIP: glass + hand (cell 2), TIP-B2
ta = load("TIP-A2"); bgT = 255 - rect_mask([(260, 0, 800, 1140)])
tb, r = to_base(load("TIP-B2"), ta, bgT); rep["TIP-B2"] = r
TC = grid_cells("TIP-IB.png", [(2, 541), (544, 1084)], [(2, 723), (726, 1446)])
# cell 2 is a 3:4 crop around the tray: scale-free SIFT on the thali/tray/blister (everything but glass and hand)
c2 = TC[1]; cm2 = np.full(c2.shape[:2], 255, np.uint8); cm2[0:420, 230:540] = 0      # cell coords: glass + hand area excluded
M, ni, med = reg.sift_sim(c2, ta, cm2, bgT); tc2 = reg.warp(c2, M, (W, HH)); rep["TIP-IB2"] = dict(inl=ni, med=round(med, 2), M=np.round(M, 4).tolist())
covered = reg.warp(np.full(c2.shape[:2], 255, np.uint8), M, (W, HH), cv2.BORDER_CONSTANT)
covered = cv2.erode(covered, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (51, 51)))   # stay 25 px inside the cell's edge
tipR = rect_mask([(370, 0, 800, 760), (440, 640, 680, 890)])                          # B2: forearm, hand, the glass's two places
c2R = cv2.bitwise_and(rect_mask([("poly", [(560, 290), (800, 290), (800, 330), (735, 610), (660, 790), (470, 805), (370, 700), (380, 560), (470, 470), (560, 330)])]), covered)
shot("TIP-A2", {"TIP_c2": [(tc2, ["c2"])], "TIP_b": [(tb, ["glass"])]}, {"glass": (tipR, 18, 14, 9, [tb]), "c2": (c2R, 18, 14, 9, [tc2])})

# ------------------------------------------------------------------ BELL-HAND: thumb press (B), fingers loosen (C)
ha = load("BELL-HAND-A"); bgH = 255 - rect_mask([(0, 640, 870, 1440)])
hb, r = to_base(load("BELL-HAND-B"), ha, bgH); rep["BELL-HAND-B"] = r
hc, r = to_base(load("BELL-HAND-C"), ha, bgH); rep["BELL-HAND-C"] = r
handR = rect_mask([(0, 640, 870, 1440)])
shot("BELL-HAND-A", {"BH_b": [(hb, ["hand"])], "BH_c": [(hc, ["hand"])]}, {"hand": (handR, 16, 14, 10, [hb, hc])})

# ------------------------------------------------------------------ SWL (base SWL-A: head, hair, eye shut, hand with tablet at the lips)
sa = load("SWL-A"); bgS = 255 - rect_mask([(0, 520, 900, 1360)])
s0, r = to_base(load("SWL-0"), sa, bgS); rep["SWL-0"] = r
SC = grid_cells("SWL-IB.png", [(3, 452), (455, 905)], [(3, 834), (838, 1669)]); scw = []
for i in range(4):
    c = cv2.resize(SC[i], (W, HH), interpolation=cv2.INTER_LANCZOS4); w, r = to_base(c, sa, bgS)
    locS = rect_mask([(560, 600, 941, 900), (600, 1080, 941, 1300)])            # room right of her and the far tray: refine there (cells are redraws)
    M2 = reg.ecc_refine(c, sa, np.float32(r["M"]), locS, affine=True); w = reg.warp(c, M2, (W, HH))
    r.update(M=np.round(M2, 4).tolist(), local_bgdiff=round(reg.bg_diff(w, sa, locS), 2)); rep[f"SWL-IB{i + 1}"] = r; scw.append(w)
have_c = os.path.exists(f"{NEW}/SWL-C1.png")
sc = to_base(load("SWL-C1"), sa, bgS)[0] if have_c else None
if have_c: rep["SWL-C1"] = to_base(load("SWL-C1"), sa, bgS)[1]
# regions: eye; "front" = her lips and the space in front of her face where the hand with the tablet is (never the hair);
# "arm" = the rest of the moving arm, the tray and bowl (never the hair: ponytail left of x 150 above y 830)
armS = rect_mask([("poly", [(150, 800), (345, 800), (345, 690), (900, 690), (900, 1345), (60, 1345), (60, 830)])])
frontS = rect_mask([(215, 705, 345, 800)])
eyeS = rect_mask([(186, 630, 262, 712)])
defs_arm = [s0] + scw + ([sc] if have_c else [])
plates = {"SWL_0": [(s0, ["eye", "front", "arm"])], "SWL_a": []}
for i in range(4): plates[f"SWL_c{i + 1}"] = [(s0, ["front"] + (["eye"] if i < 2 else [])), (scw[i], ["cfront", "arm"])]   # cells 1-2: lids lowered (SWL-0), 3-4 shut   # lips from SWL-0 (no tablet there yet), the cell only right of her profile
if have_c: plates["SWL_after"] = [(s0, ["front"]), (sc, ["arm"])]
cfrontS = rect_mask([(268, 705, 345, 800)])
shot("SWL-A", plates, {"eye": (eyeS, 12, 6, 5, [s0]), "front": (frontS, 14, 8, 6, [s0] + scw), "cfront": (cfrontS, 14, 6, 5, scw), "arm": (armS, 18, 14, 10, defs_arm)})

# ------------------------------------------------------------------ SWALLOW (v2 shot 13, base SWALLOW-A): hand comes down (SWA-1, SWA-2 edits), lips close;
# the head going back is SWALLOW-B as its own drawing (a cut on the head's move, with SWB-MID between if drawn)
if os.path.exists(f"{NEW}/SWA-2.png"):
    swa = load("SWALLOW-A"); bgW = 255 - rect_mask([(380, 640, 941, 1672)])
    w1, r = to_base(load("SWA-1"), swa, bgW); rep["SWA-1"] = r
    w2, r = to_base(load("SWA-2"), swa, bgW); rep["SWA-2"] = r
    shot("SWALLOW-A", {"SWW_1": [(w1, ["hand"])], "SWW_2": [(w2, ["hand"])]}, {"hand": (rect_mask([(440, 690, 941, 1672)]), 16, 12, 9, [w1, w2])})

    for nm_ in ("SWB-MID", "SWALLOW-B"):                       # the head going back: whole drawings, registered on the room
        wb, r = to_base(load(nm_), swa, 255 - rect_mask([(0, 200, 941, 1672)])); rep[nm_] = r; save(f"SWW_{nm_}", wb)

# ------------------------------------------------------------------ CRY2 (v2 shot 14, new close from the Scene 8 tear angle, base CRY2-BASE)
# layers saved per region (registered, colour matched on a ring); the builder mixes them per frame (eye dissolves, rolling tears, mouths)
if os.path.exists(f"{NEW}/cry2/CRY2-CLOSED.png"):
    NEW2 = f"{NEW}/cry2"
    def load2(n):
        a = cv2.imread(f"{NEW2}/{n}.png")
        return cv2.resize(a, (W, HH), interpolation=cv2.INTER_LANCZOS4) if a.shape[:2] != (HH, W) else a
    c2 = load2("CRY2-BASE"); save("CRY2-BASE", c2); bg2 = 255 - rect_mask([(240, 440, 760, 1000)])
    L = {}
    for nm_ in ("WET", "WELL", "ROLL", "HALF", "CLOSED", "M-B", "M-E", "M-AI", "M-TA", "M-PART"):
        L[nm_], r = to_base(load2(f"CRY2-{nm_}"), c2, bg2); rep[f"CRY2-{nm_}"] = r
    eyeA = rect_mask([(300, 462, 690, 745)]); mouthA = rect_mask([(470, 795, 705, 945)])
    tearA = rect_mask([(318, 690, 410, 880), (600, 640, 690, 820)])
    he = eyeA.copy(); ae = soft(he, 14)        # the whole eyes-and-brows box: the closed lids lower the brows, a diff mask left a ghost brow
    hm = diff_mask(c2, [L[k] for k in ("M-B", "M-E", "M-AI", "M-TA", "M-PART")], mouthA, 10, 10); am = soft(hm, 8)
    ht = diff_mask(L["WELL"], [L["ROLL"]], tearA, 8, 7); ht = cv2.bitwise_and(ht, cv2.bitwise_not(cv2.erode(he, np.ones((25, 25), np.uint8)))); at = soft(ht, 5)
    for k_, a_ in (("C2_eyes", ae), ("C2_mouth", am), ("C2_tear", at)): savem(k_, a_); rep.setdefault("mask_px", {})[k_] = int((a_ > 0).sum())
    for nm_ in ("WET", "WELL", "ROLL", "HALF", "CLOSED"): save(f"C2E_{nm_}", reg.colour_match(L[nm_], c2, ring_of(he)))
    for nm_ in ("M-B", "M-E", "M-AI", "M-TA", "M-PART"): save(f"C2M_{nm_[2:]}", reg.colour_match(L[nm_], c2, ring_of(hm)))
    save("C2T_ROLL", reg.colour_match(L["ROLL"], c2, ring_of(ht)))

# ------------------------------------------------------------------ CRY (base CRY-A): blink, tear, mouths, lids
ca = load("CRY-A"); bgC = 255 - rect_mask([(200, 380, 560, 830)])
cbl, r = to_base(load("CRY-A-BL"), ca, bgC); rep["CRY-A-BL"] = r
cb, r = to_base(load("CRY-B"), ca, bgC); rep["CRY-B"] = r
# M-CRY cells: crops of CRY-B (90,250)-(560,1086) at 1:1, 2x2 per sheet; registered (scale free) on the face's surroundings
cells = {}
for sheet in ("M-CRY1", "M-CRY2"):
    a = cv2.imread(f"{B}/{sheet}.png")
    for k, (x0, y0) in enumerate([(0, 0), (470, 0), (0, 836), (470, 836)]):
        c = a[y0 + 4:y0 + 832, x0 + 4:x0 + 466]
        cmk = np.full(c.shape[:2], 255, np.uint8); cmk[130:520, 100:420] = 0           # eyes, nose, mouth excluded
        M, ni, med = reg.sift_sim(c, cb, cmk, bgC | rect_mask([(0, 0, W, 380)]))
        cells[f"{sheet}_{k + 1}"] = reg.warp(c, M, (W, HH)); rep[f"{sheet}_{k + 1}"] = dict(inl=ni, med=round(med, 2), M=np.round(M, 4).tolist())
eyesC = rect_mask([(230, 455, 362, 612), (378, 435, 498, 568)])
mouthC = rect_mask([("ell", (410, 697), (80, 52))])
tearC = rect_mask([(262, 575, 340, 712)])
mdefs = [cb] + [cells[k] for k in cells]
edefs = [cbl, cells["M-CRY2_3"], cells["M-CRY2_4"]]
PL = {"CRY_bl": [(cbl, ["eyes"])], "CRY_half": [(cells["M-CRY2_3"], ["eyes"])],
      "CRY_t_own": [(cb, ["tear", "mouth"])]}                                     # tear + CRY-B's own parted lips
for k, nm_ in [("M-CRY1_1", "B"), ("M-CRY1_2", "E"), ("M-CRY1_3", "AI"), ("M-CRY1_4", "TA"), ("M-CRY2_1", "REST"), ("M-CRY2_2", "PART")]:
    PL[f"CRY_t_{nm_}"] = [(cb, ["tear"]), (cells[k], ["mouth"])]
PL["CRY_t_half"] = [(cb, ["tear"]), (cells["M-CRY2_3"], ["eyes", "mouth"])]
PL["CRY_t_closed"] = [(cb, ["tear"]), (cells["M-CRY2_4"], ["eyes", "mouth"])]
PL["CRY_t_bl_half"] = [(cb, ["tear"]), (cells["M-CRY2_1"], ["mouth"]), (cells["M-CRY2_3"], ["eyes"])]   # blink in the silence: closed resting mouth
PL["CRY_t_bl"] = [(cb, ["tear"]), (cells["M-CRY2_1"], ["mouth"]), (cells["M-CRY2_4"], ["eyes"])]
shot("CRY-A", PL, {"eyes": (eyesC, 10, 8, 7, edefs), "mouth": (mouthC, 10, 10, 9, mdefs), "tear": (tearC, 8, 8, 7, [cb])})

if os.path.exists(f"{NEW}/END-WIDE-B.png"): save("END-WIDE-B", load("END-WIDE-B"))   # v3: button hanging off the far rail (in-place edit of END-WIDE)
json.dump(rep, open(f"{O}/prep.json", "w"), indent=1)
for k, v in rep.items():
    if isinstance(v, dict) and "inl" in v: print(k, v["inl"], v["med"], v["M"][0][:2], [round(v["M"][0][2], 1), round(v["M"][1][2], 1)])
print("outside-mask max diff:", rep["outside_mask_maxdiff"]); print("mask px:", rep["mask_px"])
