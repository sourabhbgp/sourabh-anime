"""Scene 2 v5: build every still from M0 (the evening 1 master) and the aligned Codex edits.
Run: .venv-parler/bin/python build.py   (in board/work-s2v5). Outputs in out/ (1x, 941 wide) and layers/.
Rule: every still = M0 with only named regions taken from an aligned edit; the room and the boy's head are M0's pixels.
"""
import os, json
import numpy as np, cv2
from comp import load, save, align, box_mask, paste

OUT = os.environ.get('OUT', 'out')          # fix round 1: OUT=out-r1 R1=1 (fixes + night grade); OUT=out-A NIGHT=1 (night grade only, for the proof)
R1 = os.environ.get('R1') == '1'
NIGHT = R1 or os.environ.get('NIGHT') == '1'
os.makedirs(OUT, exist_ok=True); os.makedirs('layers', exist_ok=True)
M0 = load('M0.png')
H, W = M0.shape[:2]

# regions (fractions x0,y0,x1,y1)
PAPA = [0.10, 0.13, 0.40, 0.57]
PLATE = [0.17, 0.58, 0.44, 0.71]
MUM = [0.66, 0.40, 1.0, 1.0]
WIN = [0.88, 0.0, 1.0, 0.37]
FACE = [0.475, 0.38, 0.63, 0.475]   # the boy's face (eyes to chin), never taken from an arm edit

_cache = {}
def al(name, change):
    if name not in _cache:
        e = load(name + '.png')
        if e.shape != M0.shape:
            e = cv2.resize(e, (W, H), interpolation=cv2.INTER_LANCZOS4)
        _cache[name] = align(M0, e, change)[0]
    return _cache[name]

def blob(a, b, boxes, thr=36, opn=5, grow=5, feather=5, exclude=None):
    """mask of solid changed shapes (thin redraw-jitter lines removed by an opening), inside boxes."""
    d = np.abs(a - b).max(axis=2)
    m = (d > thr).astype(np.uint8)
    m *= (box_mask(a.shape, boxes, 0) > 0).astype(np.uint8)
    if opn:
        m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((opn, opn), np.uint8))
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8))
    # fill holes
    ff = m.copy(); hh, ww = ff.shape; fm = np.zeros((hh + 2, ww + 2), np.uint8)
    cv2.floodFill(ff, fm, (0, 0), 1); m = m | (1 - ff)
    m = cv2.dilate(m, np.ones((grow * 2 + 1,) * 2, np.uint8)).astype(np.float32)
    if exclude:
        m *= 1 - box_mask(a.shape, exclude, 0)
    k = feather * 2 + 1
    m = cv2.GaussianBlur(m, (k, k), feather / 2)
    return m * box_mask(a.shape, boxes, 0)

PAL = np.array([(252, 178, 118), (43, 39, 78), (30, 28, 55), (240, 185, 40), (215, 160, 30), (25, 22, 28), (65, 37, 21), (40, 25, 20)], np.float32)
def isboy(img, tol=28):
    d = np.sqrt(((img[:, :, None, :] - PAL[None, None]) ** 2).sum(-1)).min(-1)
    return d < tol

def boymask(a, b, boxes, thr=30, close=31, grow=5, feather=4, exclude=None):
    """changed pixels that are the boy's colours (skin, navy, mustard, hair) in either picture: the arm that moved and
    the place it left. Background that Codex repainted around the arm is NOT taken (M0 keeps it)."""
    bm = box_mask(a.shape, boxes, 0) > 0
    d = np.abs(a - b).max(axis=2) > thr
    m = (d & (isboy(a) | isboy(b)) & bm).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((close, close), np.uint8))
    ff = m.copy(); hh, ww = ff.shape; fm = np.zeros((hh + 2, ww + 2), np.uint8)
    cv2.floodFill(ff, fm, (0, 0), 1); m = m | (1 - ff)
    m = cv2.dilate(m, np.ones((grow * 2 + 1,) * 2, np.uint8)).astype(np.float32)
    if exclude:
        m *= 1 - box_mask(a.shape, exclude, 0)
    k = feather * 2 + 1
    return cv2.GaussianBlur(m, (k, k), feather / 2) * bm

def refine(base, edit, m):
    """inside a solid mask, keep the base where neither picture shows the boy (Codex's repainted wall around a hand)."""
    k = cv2.dilate((isboy(edit) | isboy(base)).astype(np.uint8), np.ones((3, 3), np.uint8)).astype(np.float32)
    k = cv2.GaussianBlur(k, (3, 3), 0.8)
    return m * k

def gainmatch(base, edit, m):
    """scale the edit's colour so a band just outside/at the mask edge matches the base (no light halo)."""
    band = (m > 0.02) & (m < 0.9)
    near = cv2.dilate((m > 0.02).astype(np.uint8), np.ones((15, 15), np.uint8)).astype(bool) & ~(m > 0.9)
    sel = near & (np.abs(base - edit).max(axis=2) < 40)
    if sel.sum() < 50:
        return edit
    g = (base[sel].mean(0) + 1) / (edit[sel].mean(0) + 1)
    return np.clip(edit * g[None, None], 0, 255)

def layer(img, m, path):
    rgba = np.dstack([img, m * 255])
    cv2.imwrite(path, cv2.cvtColor(np.clip(rgba, 0, 255).astype(np.uint8), cv2.COLOR_RGBA2BGRA))

def grade(img, evening):
    """evening 1: as drawn. 2: deep blue dusk, slightly cooler and darker away from the lamp pool.
    3: night, corners darker and cooler, colour 15 % lower. Lamp pool (far end of the table, his face) kept warm."""
    if evening == 1:
        return img
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    # lamp pool centred on the table's far end and his face
    lamp = np.exp(-(((xx - 0.52 * W) / (0.42 * W)) ** 2 + ((yy - 0.55 * H) / (0.30 * H)) ** 2))
    corner = np.clip((((xx - 0.5 * W) / (0.75 * W)) ** 2 + ((yy - 0.5 * H) / (0.75 * H)) ** 2), 0, 1)
    out = img.copy()
    grey = out.mean(axis=2, keepdims=True)
    if evening == 2:
        sat, dark, cool, vig = 0.92, 0.86, (0.91, 0.95, 1.08), 0.22
    else:
        sat, dark, cool, vig = (0.76, 0.68, (0.84, 0.92, 1.15), 0.45) if NIGHT else (0.85, 0.80, (0.88, 0.94, 1.10), 0.32)
    out = grey + (out - grey) * sat
    f = (dark + (1 - dark) * lamp)[..., None] * (1 - vig * corner)[..., None]
    c = np.array(cool, np.float32)[None, None]
    c = c + (1 - c) * lamp[..., None] * 0.8          # the lamp keeps its warmth
    return np.clip(out * f * c, 0, 255)

FIXES = {}          # name -> function(img) applied last (fix round 1), set in main
def put(name, img, note=''):
    if R1:
        for f in FIXES.get(name, []):
            img = f(img)
    save(img, f'{OUT}/{name}.png')
    print(name, note)

def pxbox(x0, y0, x1, y1, feather=4):
    return box_mask(M0.shape, [[x0 / W, y0 / H, x1 / W, y1 / H]], feather)

def shift(img, dx, dy):
    Mt = np.float32([[1, 0, dx], [0, 1, dy]])
    return cv2.warpAffine(img, Mt, (W, H), flags=cv2.INTER_NEAREST, borderMode=cv2.BORDER_REPLICATE)

def headmask(img, box=(178, 250, 318, 380)):
    """Papa's head (hair, face, glasses, neck top) inside box: everything not reachable from the box's top and sides
    without crossing ink, opened to drop thin room lines, the largest piece, holes filled; feathered 1 px."""
    x0, y0, x1, y1 = box
    c = img[y0:y1, x0:x1]
    ink = c.mean(axis=2) < 85
    n, lab = cv2.connectedComponents((~ink).astype(np.uint8), connectivity=4)
    hh = lab.shape[0]
    seeds = set(lab[0, :].tolist()) | set(lab[:hh - 20, 0].tolist()) | set(lab[:hh - 20, -1].tolist())
    seeds.discard(0)
    bg = np.isin(lab, list(seeds))
    hd = (~bg).astype(np.uint8)
    hd = cv2.morphologyEx(hd, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    n, lab2, st, _ = cv2.connectedComponentsWithStats(hd, 8)
    hd = (lab2 == 1 + np.argmax(st[1:, cv2.CC_STAT_AREA])).astype(np.uint8)
    ff = hd.copy(); fm = np.zeros((hh + 2, hd.shape[1] + 2), np.uint8); cv2.floodFill(ff, fm, (0, 0), 1); hd = hd | (1 - ff)
    m = np.zeros((H, W), np.float32); m[y0:y1, x0:x1] = hd
    m[y1 - 6:y1] *= np.linspace(1, 0, 6)[:, None]          # the neck fades out above the collar
    return cv2.GaussianBlur(m, (3, 3), 0.7)

def papa_only(base, ae, box, thr=40):
    """the walking figure only: big changed pieces, not Codex's thin redraw of the almirah behind him."""
    d = (np.abs(ae - base).max(axis=2) > thr).astype(np.uint8) * (box_mask(base.shape, [box], 0) > 0).astype(np.uint8)
    d = cv2.morphologyEx(d, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(d, 8)
    keep = np.isin(lab, [i for i in range(1, n) if st[i, cv2.CC_STAT_AREA] > 2500]).astype(np.uint8)
    keep = cv2.morphologyEx(keep, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))
    inv = (1 - keep).astype(np.uint8); n, lab, st, _ = cv2.connectedComponentsWithStats(inv, 4)
    for i in range(1, n):
        if st[i, cv2.CC_STAT_AREA] < 800:
            keep[lab == i] = 1
    keep = cv2.dilate(keep, np.ones((5, 5), np.uint8)).astype(np.float32)
    return cv2.GaussianBlur(keep, (5, 5), 1.2)

def ellipse(cx, cy, a, b):
    m = np.zeros((H * 4, W * 4), np.uint8)
    cv2.ellipse(m, (int(cx * 4), int(cy * 4)), (int(a * 4), int(b * 4)), 0, 0, 360, 255, -1)
    return cv2.resize(m, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32) / 255

if __name__ == '__main__':
    import sys
    stage = sys.argv[1] if len(sys.argv) > 1 else 'all'
    R = {}
    # --- plates and layers from evening 1
    a = al('e-nopapa', [PAPA]); NOPAPA = a
    boy0 = cv2.GaussianBlur(box_mask(M0.shape, [[0.24, 0.56, 0.45, 0.62], [0.355, 0.45, 0.45, 0.62]], 0), (9, 9), 3)
    m_papa = box_mask(M0.shape, [PAPA], 14) * (1 - boy0); R['arch_empty'] = paste(M0, a, m_papa)
    layer(M0, m_papa, 'layers/papa-e1.png')
    a = al('e-noplate-nomum', [PLATE, MUM]); m_plate = blob(M0, a, [PLATE])
    m_mum = box_mask(M0.shape, [MUM], 14)
    R['table_bare'] = paste(M0, a, m_plate); layer(M0, m_plate, 'layers/plate-e1.png')
    R['no_mum'] = paste(M0, a, m_mum); layer(M0, m_mum, 'layers/knitting-e1.png')
    save(R['arch_empty'], 'layers/plate-room-arch-empty-e1.png'); save(R['table_bare'], 'layers/plate-room-table-bare-e1.png')
    save(R['no_mum'], 'layers/plate-room-no-mummy-e1.png')
    # --- evening 2 regions
    a2 = al('e-eve2', [PAPA, PLATE, MUM, WIN])
    m2p = blob(M0, a2, [PAPA]); m2pl = blob(M0, a2, [PLATE]); m2m = box_mask(M0.shape, [MUM], 14); m2w = box_mask(M0.shape, [WIN], 8)
    def eve2(img):
        for m in (m2p, m2pl, m2m, m2w):
            img = paste(img, a2, m)
        return img
    layer(a2, m2p, 'layers/papa-e2.png'); layer(a2, m2pl, 'layers/plate-e2.png'); layer(a2, m2m, 'layers/knitting-e2.png')
    # --- arm states on the locked body (evening 1 light)
    arms = {}
    for nm, box in [('e-thumb2', [0.10, 0.28, 0.50, 0.66]), ('e-armmid1', [0.10, 0.28, 0.50, 0.66]), ('e-armmid2', [0.10, 0.28, 0.50, 0.66]),
                    ('e-bite', [0.20, 0.40, 0.62, 0.66]), ('e-bitemid', [0.15, 0.40, 0.55, 0.68]), ('e-pick', [0.15, 0.50, 0.50, 0.70])]:
        ae = al(nm, [box]); m = boymask(M0, ae, [box], exclude=None if nm in ('e-bite', 'e-bitemid') else [FACE])
        low = [box[0], max(box[1], 0.50), box[2], box[3]]
        m = np.maximum(m, blob(M0, ae, [low], exclude=([PLATE] if nm != 'e-pick' else []) + [[0.10, 0.13, 0.36, 0.555]])); arms[nm] = (ae, m)
    for nm in ('e-turn', 'e-turnhalf'):
        ae = al(nm, [[0.10, 0.28, 0.72, 0.66]]); arms[nm] = (ae, np.maximum(boymask(M0, ae, [[0.30, 0.29, 0.70, 0.64]], close=15), blob(M0, ae, [[0.30, 0.50, 0.70, 0.64]], exclude=[PLATE, [0.10, 0.13, 0.36, 0.555]])))
    def arm(img, nm):
        ae, m = arms[nm]; return paste(img, gainmatch(M0, ae, m), m)
    PHEAD = [0.200, 0.150, 0.340, 0.240]
    heads = {}
    for nm in ('p-open', 'p-talk', 'p-nod'):
        ae = al(nm, [PHEAD]); heads[nm] = (gainmatch(M0, ae, box_mask(M0.shape, [PHEAD], 8)), box_mask(M0.shape, [PHEAD], 8))
    def ph(img, nm='p-open'):
        ae, m = heads[nm]; return paste(img, ae, m)
    BFACE = [0.455, 0.385, 0.625, 0.475]
    faces = {}
    for nm in ('b-blink', 'b-chew'):
        ae = al(nm, [BFACE]); m = box_mask(M0.shape, [BFACE], 10); faces[nm] = (gainmatch(M0, ae, m), m)
    def bf(img, nm):
        ae, m = faces[nm]; return paste(img, ae, m)
    # the badhiya mouth on the turned head: aligned to the turn composite, mouth box only
    T = arm(M0, 'e-turn')
    TM = [0.452, 0.392, 0.53, 0.443]
    eb = load('b-badhiya.png'); eb = cv2.resize(eb, (W, H), interpolation=cv2.INTER_LANCZOS4) if eb.shape != M0.shape else eb
    eb = align(T, eb, [TM])[0]; mtm = box_mask(M0.shape, [TM], 6)
    # evening 1 (Papa's open-eyed face is the base from here on)
    B1 = ph(M0)
    if R1:
        from eyefix import to_brown
        NH = load('cleanpatch.png')                      # cleanpatch.py: M0's table edge and rug with no hand
        m_nh = load('layers/mask-cleanpatch.png')[..., 0] / 255
        KEEPPAL = np.array([(43, 39, 78), (30, 28, 55), (36, 34, 46), (184, 114, 99), (137, 89, 74), (100, 58, 48), (87, 56, 45)], np.float32)
        PALS = {}
        def keep_base(img, ev=1):
            if ev not in PALS:      # the palette as the evening's grade paints it at the patch
                PALS[ev] = np.array([grade(np.full((H, W, 3), c, np.float32), ev)[975, 270] for c in KEEPPAL], np.float32)
            pal = PALS[ev]
            dd = np.sqrt(((img[:, :, None, :] - pal[None, None]) ** 2).sum(-1)).min(-1) < 26
            k = (dd & (m_nh > 0)).astype(np.uint8)
            k = cv2.morphologyEx(k, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
            n, lab, st, _ = cv2.connectedComponentsWithStats(k, 8)
            k = np.isin(lab, [i for i in range(1, n) if st[i, cv2.CC_STAT_AREA] > 600]).astype(np.uint8)
            k = cv2.morphologyEx(k, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))
            k = cv2.dilate(k, np.ones((3, 3), np.uint8)).astype(np.float32)
            return cv2.GaussianBlur(k, (3, 3), 0.8)
        def clean_ungraded(img):
            return paste(img, NH, m_nh * (1 - keep_base(img)))
        def clean_fix(ev):
            g = grade(NH, ev)
            return lambda img: paste(img, g, m_nh * (1 - keep_base(img, ev)))
        for nm in ['E1-turnhalf', 'E1-turn', 'E1-badhiya', 'E1-nod', 'E1-back']:
            FIXES.setdefault(nm, []).append(clean_fix(1))
        for nm in ['E2-armlow', 'E2-armmid1', 'E2-armmid2', 'E2-thumb', 'E2-nod', 'E2-blink']:
            FIXES.setdefault(nm, []).append(clean_fix(2))
        for nm in ['E3-base', 'E3-papa-chin', 'E3-papa-smile', 'E3-exit1', 'E3-exit2', 'H-empty', 'H-thumb-up',
                   'H-down1', 'H-down2', 'H-down3', 'H-down4', 'H-eyes-plate']:
            FIXES.setdefault(nm, []).append(clean_fix(3))
        for nm in ['E1-turn', 'E1-badhiya', 'E1-nod']:
            FIXES[nm].append(lambda img: to_brown(img, (468, 644, 484, 670)))
        for nm in ['E1-turnhalf', 'E1-back']:
            FIXES[nm].append(lambda img: to_brown(img, (479, 667, 494, 688)))
        def nod(img, dy=4):
            d = (np.abs(img - NOPAPA).max(axis=2) > 28).astype(np.uint8)
            d[:262] = 0; d[389:] = 0; d[:, :176] = 0; d[:, 330:] = 0      # below the bat; thin curls kept (no opening)
            n, lab, st, _ = cv2.connectedComponentsWithStats(cv2.dilate(d, np.ones((3, 3), np.uint8)), 8)
            d = d * (lab == 1 + np.argmax(st[1:, cv2.CC_STAT_AREA])).astype(np.uint8)
            d = cv2.morphologyEx(d, cv2.MORPH_CLOSE, np.ones((17, 17), np.uint8))
            pts = cv2.findNonZero(d[300:378] if False else (d * (np.arange(H)[:, None] >= 300)).astype(np.uint8))
            cv2.fillConvexPoly(d, cv2.convexHull(pts), 1)          # the face and glasses as one solid piece (skin is close to the wall colour)
            ff = d.copy(); fm = np.zeros((H + 2, W + 2), np.uint8); cv2.floodFill(ff, fm, (0, 0), 1); d = d | (1 - ff)
            hm = cv2.dilate(d, np.ones((3, 3), np.uint8)).astype(np.float32)
            hm[383:389] *= np.linspace(1, 0, 6)[:, None]
            r_, g_, b2_ = img[..., 0], img[..., 1], img[..., 2]
            olive = ((g_ >= r_ - 6) & (b2_ <= r_ - 12) & (g_ - b2_ >= 10)).astype(np.uint8)
            hm *= 1 - cv2.morphologyEx(olive, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))   # the almirah behind him never moves
            hm = cv2.GaussianBlur(hm, (3, 3), 0.7)
            save(hm * 255, 'layers/mask-papa-nod-head.png')
            es, hs = shift(img, 0, dy), shift(hm, 0, dy)
            # where the head was and is no longer (and the faint old curls just round its top): painted in from the room
            # around it in this same picture (the empty-room plate's almirah is drawn differently, so it is not used here)
            hb = (hm > 0.3).astype(np.uint8)
            fill = cv2.dilate(hb, np.ones((3, 3), np.uint8)) & (1 - (shift(hm, 0, dy) > 0.6).astype(np.uint8))
            fill[330:] = 0
            out = cv2.inpaint(np.clip(img, 0, 255).astype(np.uint8), fill * 255, 2, cv2.INPAINT_TELEA).astype(np.float32)
            return paste(out, es, hs)
    put('E1-master', B1, 'reading, hand resting (the master, evening 1)')
    put('E1-pick', arm(B1, 'e-pick'))
    put('E1-bitemid', arm(B1, 'e-bitemid'))
    put('E1-bite', arm(B1, 'e-bite'))
    put('E1-chew', bf(B1, 'b-chew'))
    put('E1-papa-talk', ph(bf(B1, 'b-chew'), 'p-talk'))
    put('E1-turnhalf', arm(B1, 'e-turnhalf'))
    put('E1-turn', arm(B1, 'e-turn'))
    put('E1-badhiya', paste(arm(B1, 'e-turn'), gainmatch(T, eb, mtm), mtm))
    if not R1:      # fix round 1: the nod is left out (3 methods failed, see FIXES-S2V5-R1-REPORT.md); Papa keeps the master head
        put('E1-nod', ph(arm(B1, 'e-turn'), 'p-nod'))
    # evening 2
    E2 = ph(eve2(M0))
    put('E2-base', grade(E2, 2))
    put('E2-papa-talk', grade(ph(eve2(M0), 'p-talk'), 2))
    put('E2-armmid2', grade(ph(eve2(arm(M0, 'e-armmid2'))), 2))
    put('E2-armmid1', grade(ph(eve2(arm(M0, 'e-armmid1'))), 2))
    put('E2-thumb', grade(ph(eve2(arm(M0, 'e-thumb2'))), 2))
    if not R1:
        put('E2-nod', grade(ph(eve2(arm(M0, 'e-thumb2')), 'p-nod'), 2))
    put('E2-blink', grade(bf(ph(eve2(arm(M0, 'e-thumb2'))), 'b-blink'), 2))
    # base for the evening 3 edit: thumb up, evening-2 clothes, no Mummy (ungraded; the grade is code)
    E3in = ph(paste(eve2(arm(M0, 'e-thumb2')), al('e-noplate-nomum', [PLATE, MUM]), m_mum))
    save(E3in, 'E3-in.png')
    # masks for the record
    for k, m in [('papa', m_papa), ('plate', m_plate), ('thumb', arms['e-thumb2'][1]), ('turn', arms['e-turn'][1]), ('bite', arms['e-bite'][1]), ('pick', arms['e-pick'][1])]:
        save(m * 255, f'layers/mask-{k}.png')
    # --- evening 3: the evening-3 edit of E3-in; Papa body, plate, shawl, window from it; head and thumb stay locked
    E3B = load('E3-in.png')
    e3 = load('e-eve3.png'); e3 = cv2.resize(e3, (W, H), interpolation=cv2.INTER_LANCZOS4) if e3.shape != M0.shape else e3
    SHAWL = [0.31, 0.44, 0.79, 0.665]
    a3 = align(E3B, e3, [PAPA, PLATE, SHAWL, WIN])[0]
    m3p = blob(E3B, a3, [PAPA], exclude=[PHEAD]); m3pl = blob(E3B, a3, [PLATE])
    m3s = blob(E3B, a3, [SHAWL], exclude=[[0.45, 0.36, 0.62, 0.442], [0.325, 0.38, 0.435, 0.458], PLATE])
    m3w = box_mask(M0.shape, [WIN], 8)
    def eve3(img):
        for m in (m3p, m3pl, m3s, m3w):
            img = paste(img, gainmatch(E3B, a3, m) if m is m3s else a3, m)
        return img
    E3 = eve3(E3B)
    save(E3, 'E3-plate.png')                         # ungraded: the picture every evening-3 edit starts from
    layer(a3, m3pl, 'layers/plate-e3-full.png'); layer(a3, m3s, 'layers/shawl-e3.png')
    if R1:
        m_hem = pxbox(195, 548, 312, 594, 3); g3 = grade(a3, 3)
        for nm in ['E3-base', 'E3-papa-chin', 'E3-papa-smile']:
            FIXES.setdefault(nm, []).insert(0, lambda img: paste(img, g3, m_hem))
    put('E3-base', grade(E3, 3), 'thumb already up, Papa in the sweater, full plate, shawl, night')
    # Papa leaves: the arch as drawn empty in M0 (same room pixels)
    boy3 = np.maximum(box_mask(M0.shape, [[0.385, 0.39, 0.44, 0.43], [0.347, 0.425, 0.44, 0.47], [0.339, 0.455, 0.44, 0.60]], 0), m3s)
    boy3 = cv2.dilate((boy3 > 0.05).astype(np.uint8), np.ones((5, 5), np.uint8)).astype(np.float32)
    m_gone = box_mask(M0.shape, [PAPA], 14) * (1 - cv2.GaussianBlur(boy3, (9, 9), 3))
    save(m_gone * 255, 'layers/mask-papa-gone.png')
    HOLD = paste(E3, NOPAPA, m_gone)
    save(HOLD, 'H-plate.png')
    put('H-empty', grade(HOLD, 3), 'Papa gone, thumb still up')
    layer(a3, np.maximum(m3p, 0), 'layers/papa-e3-body.png')
    # --- evening 3 Papa heads (edits of E3-plate) and his exit (edits of E3-plate, pasted on the empty-arch H-plate)
    def al_to(base, name, change):
        e = load(name + '.png'); e = cv2.resize(e, (W, H), interpolation=cv2.INTER_LANCZOS4) if e.shape != M0.shape else e
        return align(base, e, change)[0]
    mph = box_mask(M0.shape, [PHEAD], 8)
    for nm, out, note in [('p3-chin', 'E3-papa-chin', 'Papa lifts his chin: the question without words'),
                          ('p3-smile', 'E3-papa-smile', 'Papa sees the thumb: pleased, small nod')]:
        ae = al_to(E3, nm, [PHEAD]); put(out, grade(paste(E3, gainmatch(E3, ae, mph), mph), 3), note)
    THUMB_R = [[0.385, 0.39, 0.44, 0.43], [0.347, 0.425, 0.44, 0.47], [0.339, 0.455, 0.44, 0.60]]
    keep_thumb = 1 - cv2.GaussianBlur(cv2.dilate(box_mask(M0.shape, THUMB_R, 0).astype(np.uint8), np.ones((11, 11), np.uint8)).astype(np.float32), (9, 9), 3)
    EXITBOX = [0.0, 0.12, 0.40, 0.58]
    for nm, out, note in [('p3-exit1', 'E3-exit1', 'Papa turns and goes, picture left, under the bat'),
                          ('p3-exit2', 'E3-exit2', 'Papa half out of frame at the left edge')]:
        ae = al_to(HOLD, nm, [EXITBOX])
        if R1:   # Codex's own almirah bits that touch him: the dark bar and handle at its right edge (exit 1), a third handle (exit 2)
            alm = np.maximum(pxbox(232, 255, 280, 505, 2), pxbox(258, 495, 284, 550, 2)) if nm == 'p3-exit1' else pxbox(134, 484, 148, 552, 1)
        m = (papa_only(HOLD, ae, EXITBOX) * (1 - alm) if R1 else blob(HOLD, ae, [EXITBOX], thr=40, opn=5, grow=4)) * keep_thumb
        save(m * 255, f'layers/mask-{out}.png'); put(out, grade(paste(HOLD, gainmatch(HOLD, ae, m), m), 3), note)
    # --- the hold: thumb down, eyes to the plate, the push (edits of H-plate)
    PAL = np.concatenate([PAL, np.array([(184, 114, 99), (137, 89, 74), (100, 58, 48), (87, 56, 45)], np.float32)])
    HBOX = [0.10, 0.30, 0.56, 0.70]
    he = al_to(HOLD, 'h-eyes', [BFACE]); mfe = box_mask(M0.shape, [BFACE], 10); he = gainmatch(HOLD, he, mfe)
    def eyes(img):
        return paste(img, he, mfe)
    put('H-thumb-up', grade(HOLD, 3), 'nobody there, the thumb still up (the picture of the scene)')
    for nm, eyes_on in [('h-down1', False), ('h-down2', False), ('h-down3b', False), ('h-down4', False)]:
        ae = al_to(HOLD, nm, [HBOX, [0.10, 0.55, 0.56, 0.85]])
        m = boymask(HOLD, ae, [HBOX], exclude=[FACE])
        low = blob(HOLD, ae, [[0.10, 0.50, 0.56, 0.85]], thr=36)
        m = np.maximum(m, low)
        m = np.maximum(m, 1 - keep_thumb)          # the whole raised arm area of H is replaced (no knuckle left behind)
        save(m * 255, f'layers/mask-{nm}.png')
        img = paste(HOLD, gainmatch(HOLD, ae, m), m)
        if eyes_on:
            img = eyes(img)
        put('H-' + nm[2:].rstrip('b'), grade(img, 3))
        if nm == 'h-down4':
            put('H-eyes-plate', grade(eyes(img), 3), 'thumb down, eyes on the plate')
            save(img, 'H-down4-plate.png'); D4F = img.copy()
    # the push: edits of H-down4-plate (hand already on the table beside the plate); eyes on the plate throughout
    D4 = load('H-down4-plate.png')
    if R1:
        D4 = D4F                                       # in memory: no PNG rounding, so the stills match H-down4 exactly
        D4 = clean_ungraded(D4)                       # no ghost fingers under anything drawn on it
        TB = load('tablebare-clean.png'); ELL = ellipse(282, 1072, 103, 63)
        def plate_at(D, dx, dy):
            mm = (cv2.dilate(ellipse(282, 1072, 108, 68), np.ones((3, 3), np.uint8)) > 0.01)
            yy_ = np.mgrid[0:H, 0:W][0]
            mm = ((mm | ((m_nh > 0.01) & (yy_ >= 987))) ).astype(np.uint8) * 255
            ys, xs = np.nonzero(mm); ctr = (int((xs.min() + xs.max() + 1) // 2), int((ys.min() + ys.max() + 1) // 2))
            b = cv2.seamlessClone(np.clip(TB, 0, 255).astype(np.uint8), np.clip(D, 0, 255).astype(np.uint8), mm, ctr, cv2.NORMAL_CLONE).astype(np.float32)
            b = paste(D, b, cv2.dilate(mm, np.ones((3, 3), np.uint8)).astype(np.float32) / 255)   # nothing outside the cloned area changes
            es = shift(ELL, dx, dy)
            return paste(b, shift(D, dx, dy), es), es
        PB = {}
        PUSH = [('h-push1c', 0, 0), ('h-push2c', -4, 38), ('h-push3d', -8, 75)]
        for k, (nm, dx, dy) in enumerate(PUSH, 1):
            pb, es = plate_at(D4, dx, dy); PB[k] = pb; save(pb, f'pushbase{k}.png'); save(es * 255, f'layers/mask-plate-push{k}.png')
        for k, (nm, dx, dy) in enumerate(PUSH, 1):
            if not os.path.exists(nm + '.png'):
                print('missing', nm); continue
            pb = PB[k]; es = load(f'layers/mask-plate-push{k}.png')[..., 0] / 255
            ae = al_to(pb, nm, [[0.10, 0.50, 0.56, 0.85]])
            # the plate stays ours (code-moved): nothing of the edit below the plate's far rim band (his hand sits at that rim)
            top = 1072 - 63 + dy
            yy_ = np.mgrid[0:H, 0:W][0]
            excl = cv2.dilate((es > 0.3).astype(np.uint8), np.ones((25, 25), np.uint8)).astype(np.float32) * (yy_ > top + 10)
            m = boymask(pb, ae, [[0.10, 0.45, 0.56, 0.70]], exclude=[FACE])
            SK = np.array([(252, 178, 118), (235, 150, 100), (215, 130, 85), (245, 190, 140), (200, 120, 80)], np.float32)
            sk0 = (np.sqrt(((pb[:, :, None] - SK[None, None]) ** 2).sum(-1)).min(-1) < 40).astype(np.uint8)
            sk0 *= (pxbox(315, 900, 445, 1065, 0) > 0).astype(np.uint8)
            n, lab, st, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(sk0, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8)), 8)
            old = (lab == 1 + np.argmax(st[1:, cv2.CC_STAT_AREA])).astype(np.uint8)
            old = cv2.dilate(old, np.ones((11, 11), np.uint8)).astype(np.float32)      # where the hand on the book was
            oldbox = pxbox(322, 925, 420, 1048, 6) * (1 - cv2.dilate((es > 0.3).astype(np.uint8), np.ones((3, 3), np.uint8)))
            m = np.maximum(np.maximum(m, cv2.GaussianBlur(old, (5, 5), 1.2)), oldbox)   # the old hand's whole place
            excl = excl * (1 - (oldbox > 0.01))
            m = m * (1 - cv2.GaussianBlur(excl, (5, 5), 1.2))
            save(m * 255, f'layers/mask-{nm}.png')
            put('H-' + nm[2:-1], grade(eyes(paste(pb, gainmatch(pb, ae, m), m)), 3))
    for nm in (() if R1 else ('h-push1b', 'h-push2b', 'h-push3b')):
        ae = al_to(D4, nm, [[0.10, 0.50, 0.56, 0.85]])
        m = np.maximum(boymask(D4, ae, [[0.10, 0.45, 0.56, 0.70]], exclude=[FACE]), blob(D4, ae, [[0.10, 0.52, 0.56, 0.85]], thr=36))
        save(m * 255, f'layers/mask-{nm}.png')
        put('H-' + nm[2:-1], grade(eyes(paste(D4, gainmatch(D4, ae, m), m)), 3))
    # evening 2, the low in-between of the arm going up
    ae = al('e-armlow', [[0.10, 0.28, 0.50, 0.66]])
    m = np.maximum(boymask(M0, ae, [[0.10, 0.28, 0.50, 0.66]], exclude=[FACE]), blob(M0, ae, [[0.10, 0.50, 0.50, 0.66]], exclude=[PLATE, [0.10, 0.13, 0.36, 0.555]]))
    arms['e-armlow'] = (ae, m)
    put('E2-armlow', grade(ph(eve2(arm(M0, 'e-armlow'))), 2))
    if R1:
        mbb = pxbox(425, 646, 594, 740, 5)
        put('H-blink', grade(paste(D4, faces['b-blink'][0], mbb), 3), 'one blink, eyes and brows only, on H-down4')
    else:
        put('H-blink', grade(bf(D4, 'b-blink'), 3), 'one blink at 13.70 as the eyes go to the plate')
    put('E1-back', arm(B1, 'e-turnhalf'), 'turning back to the book (same drawing as the half turn)')
