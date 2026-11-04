"""Reel eight hook: compositing fixes on the insert plates and layers found in the hook-v1 QA (2026-11-02).

No new drawing: only masks, cel translation, re-use of key pixels, and extending a cut-off arm along its own edges.
Run: lab/draw-test/.venv/bin/python hook-test/build/fix_layers.py   -> build/fixed-layers/ (hd_parts.py prefers these)

1. Plates (plateA/B/D): the rail and wall where S1-04's forearm was removed had a notched rail, a broken lower rail
   edge and a diagonal seam. Left of the handset clip (x < 785) from the rail top down to the blanket (y 842-1250),
   and inside the old-arm patch, the clean INS-plate drawing is used with a smooth colour match to plateA.
2. pull: stray rail strips cut out of every layer (vertical opening in the rail band); g2/g3: his arm above the
   sheet's crop was a mis-joined, half-faded borrowed arm (looked severed): replaced by his own drawn arm extended
   upward along its edges; r1..g7: his hand = the K2 key hand (cel) leaving up-right on an ease-in, her hand from the
   cells (his drawn hand there hovered, then vanished, with a fingertip fragment in g7).
3. palm: the clip, handset and cord in the layers doubled the plate's (two handsets, a floating cord piece): layers are
   cut to her hand and his hand only, the plate with the handset in its clip (plateA) shows under p2..p5; her forearm,
   which stopped short of the frame edge, is extended to it; his arm entering from the top (half faded) is extended up;
   p6 gets the S1-05 key cord (moved with the handset), clipped at the blanket.
4. press: alpha specks (cord debris) removed.
"""
import os
import numpy as np, cv2

HERE = os.path.dirname(os.path.abspath(__file__))
HT = os.path.dirname(HERE)
ANIM = os.path.join(HT, 'art/anim')
OUT = os.path.join(HERE, 'fixed-layers')


def rd(p, alpha=True):
    return cv2.imread(os.path.join(ANIM, p), cv2.IMREAD_UNCHANGED if alpha else cv2.IMREAD_COLOR)


def wr(rel, im):
    p = os.path.join(OUT, rel); os.makedirs(os.path.dirname(p), exist_ok=True); cv2.imwrite(p, im)


# ------------------------------------------------------------------ 1. plates
def fix_plates():
    A = rd('work/plateA.png', False).astype(np.float32)
    I = cv2.imread(os.path.join(HT, 'art/final/INS-plate.png')).astype(np.float32)
    same = (np.abs(A - I).max(2) < 1.5)                        # where plateA was filled from INS-plate
    same = cv2.morphologyEx(same.astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    R = cv2.dilate(same, np.ones((31, 31), np.uint8))
    R[842:1250, :785] = 1
    R[:, 785:] = 0                                             # never touch the clip, handset and cord
    # smooth colour gain INS -> plateA, measured where plateA is its own drawing (outside R, not the handset)
    w = ((R == 0) & (np.arange(1024)[None, :] < 760)).astype(np.float32)
    sig = 45
    num = cv2.GaussianBlur(A * w[..., None], (0, 0), sig); den = cv2.GaussianBlur(I * w[..., None], (0, 0), sig)
    wb = cv2.GaussianBlur(w, (0, 0), sig)[..., None]
    ok = wb > 0.02
    gain = np.where(ok, (num + 1) / (den + 1), 1.0)
    # fill gain where no support with a wider blur of the supported gain
    sup = (wb[..., 0] > 0.02).astype(np.float32)
    g2 = cv2.GaussianBlur(gain * sup[..., None], (0, 0), 120) / np.maximum(cv2.GaussianBlur(sup, (0, 0), 120), 1e-3)[..., None]
    gain = np.where(wb > 0.2, gain, g2)
    gain = np.clip(gain, 0.8, 1.25)
    Ic = np.clip(I * gain, 0, 255)
    Rf = cv2.GaussianBlur(R.astype(np.float32), (0, 0), 4)[..., None]
    Rf[:, 780:] = R[:, 780:, None]
    newA = A * (1 - Rf) + Ic * Rf
    for name in ('plateA', 'plateB', 'plateD'):
        P = rd(f'work/{name}.png', False).astype(np.float32)
        keep = (np.abs(P - A).max(2) > 2).astype(np.float32)    # what this plate changed vs plateA stays
        keep = cv2.GaussianBlur(cv2.dilate(keep, np.ones((3, 3), np.uint8)), (0, 0), 1)[..., None]
        out = newA * (1 - keep) + P * keep
        wr(f'work/{name}.png', np.clip(out + 0.5, 0, 255).astype(np.uint8))
    return newA


# ------------------------------------------------------------------ helpers
def remove_rail_strips(L, y0=836, y1=964, k=61):
    a = L[..., 3]
    b = (a > 127).astype(np.uint8)
    op = cv2.morphologyEx(b, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_RECT, (1, k)))
    op = cv2.dilate(op, np.ones((5, 5), np.uint8)).astype(np.float32)
    keep = np.ones_like(op); keep[y0:y1] = op[y0:y1]
    keep = cv2.GaussianBlur(keep, (0, 0), 1.2)
    L[..., 3] = (a * np.minimum(keep, 1)).astype(np.uint8)
    return L


def drop_small(L, min_px=1500):
    a = L[..., 3]
    n, lab, st, _ = cv2.connectedComponentsWithStats((a > 20).astype(np.uint8))
    for i in range(1, n):
        if st[i, 4] < min_px:
            a[lab == i] = 0
    return L


def edges(a_row, lo, hi):
    on = np.where(a_row[lo:hi] > 128)[0]
    if len(on) < 4:
        return None
    return lo + on.min(), lo + on.max()


def extend_up(L, yc, lo, hi, fit=50):
    """Replace everything above row yc in columns lo..hi with the arm at rows yc.. continued upward along its own
    left and right edges (fitted lines) and its own cross-section (row yc+2), outlines included."""
    ys, ls, rs = [], [], []
    for y in range(yc, yc + fit):
        e = edges(L[y, :, 3], lo, hi)
        if e:
            ys.append(y); ls.append(e[0]); rs.append(e[1])
    pl = np.polyfit(ys, ls, 1); pr = np.polyfit(ys, rs, 1)
    yr = yc + 2
    l0, r0 = int(round(np.polyval(pl, yr))), int(round(np.polyval(pr, yr)))
    m = 5
    prof = L[yr, max(0, l0 - m):min(L.shape[1], r0 + m + 1)].astype(np.float32)
    L[:yc, lo:hi] = 0
    for y in range(yc - 1, -1, -1):
        l, r = np.polyval(pl, y), np.polyval(pr, y)
        w = int(round(r - l)) + 2 * m + 1
        if w < 4:
            continue
        row = cv2.resize(prof[None], (w, 1), interpolation=cv2.INTER_LINEAR)[0]
        x0 = int(round(l)) - m
        a0, a1 = max(x0, 0), min(x0 + w, L.shape[1])
        if a1 <= a0:
            continue
        seg = row[a0 - x0:a1 - x0]
        cur = L[y, a0:a1].astype(np.float32)
        take = seg[:, 3:4] >= cur[:, 3:4]
        L[y, a0:a1] = np.where(take, seg, cur).astype(np.uint8)
    return L


def extend_left(L, xc, lo, hi, fit=40):
    """Same as extend_up, for an arm cut by a vertical line at column xc, continued toward x = 0 (rows lo..hi)."""
    T = np.ascontiguousarray(L.transpose(1, 0, 2))
    T = extend_up(T, xc, lo, hi, fit)
    return np.ascontiguousarray(T.transpose(1, 0, 2))


def components(a, thr=40):
    n, lab, st, cen = cv2.connectedComponentsWithStats((a > thr).astype(np.uint8))
    return n, lab, st, cen


def shift(L, dx, dy):
    M = np.float32([[1, 0, dx], [0, 1, dy]])
    return cv2.warpAffine(L, M, (L.shape[1], L.shape[0]), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))


def over(dst, src):
    a = src[..., 3:4].astype(np.float32) / 255; b = dst[..., 3:4].astype(np.float32) / 255
    ao = a + b * (1 - a)
    c = (src[..., :3] * a + dst[..., :3] * b * (1 - a)) / np.maximum(ao, 1e-6)
    return np.dstack([c, ao * 255]).clip(0, 255).astype(np.uint8)


# ------------------------------------------------------------------ 2. pull
def fix_pull():
    K2 = rd('pull/04.png')
    n, lab, st, cen = components(K2[..., 3])
    his_i = [i for i in range(1, n) if st[i, 1] <= 10 and st[i, 0] > 400]
    his = K2.copy(); his[..., 3] = np.where(np.isin(lab, his_i), K2[..., 3], 0)
    # his hand leaves up-right along his forearm (ease-in): fraction of D per drawing
    direc = np.array([0.5, -0.866]); D = 700
    leave = {'05': 0.08, '06': 0.25, '07': 0.52, '08': 1.0, '09': None}
    for f in ['01', '02', '03', '04', '05', '06', '07', '08', '09', '10']:
        L = rd(f'pull/{f}.png')
        if f not in ('02', '03'):
            L = remove_rail_strips(L)
        if f in ('02', '03'):
            # the cell's drawing of his hand stops at the sheet crop (x 752, y 335); above and right of it was a
            # mis-joined borrowed arm. Keep the drawn part (her hand and his fingers in her curl), put the K2 hand
            # cel under it at the place that best matches his drawn hand back, and continue his arm to the top edge.
            a = L[..., 3].astype(np.float32) / 255
            ha = his[..., 3].astype(np.float32) / 255
            reg = np.zeros_like(a); reg[335:470, 560:752] = 1
            best = None
            for dx in range(-260, 61, 4):
                for dy in range(-20, 301, 4):
                    e = (((shift(ha, dx, dy) - a) ** 2) * reg).sum()
                    if best is None or e < best[0]:
                        best = (e, dx, dy)
            _, dx, dy = best
            H = shift(his, dx, dy)
            H = extend_up(H, int(dy) + 8, 450, 1024)
            m = np.zeros(a.shape, np.float32); m[338:, :752] = 1
            m = cv2.GaussianBlur(m, (0, 0), 2.5); m[338:, :700] = 1
            L[..., 3] = (L[..., 3] * m).astype(np.uint8)
            L = over(H, L)
            print('pull', f, 'K2 hand cel at', dx, dy)
            L = remove_rail_strips(L)
        if f in leave:
            n, lab, st, cen = components(L[..., 3])
            hers = [i for i in range(1, n) if cen[i][1] > 560 and st[i, 4] > 1500]
            L[..., 3] = np.where(np.isin(lab, hers), L[..., 3], 0).astype(np.uint8)
            if leave[f] is not None:
                d = direc * D * leave[f]
                L = over(L, shift(his, d[0], d[1]))          # they no longer touch here
        L = drop_small(L)
        wr(f'pull/{f}.png', L)


# ------------------------------------------------------------------ 3. palm
def extend_down(L, yc, lo, hi, fit=40):
    """extend_up mirrored: continue an arm below row yc along its own edges."""
    Fl = np.ascontiguousarray(L[::-1])
    Fl = extend_up(Fl, L.shape[0] - 1 - yc, lo, hi, fit)
    return np.ascontiguousarray(Fl[::-1])


def fix_palm():
    key = rd('palm/07.png')                                    # S1-05 key layer
    bk = (813.76, 442.01)                                      # its orange button (centroid)
    n, lab, st, cen = components(key[..., 3])
    hi_ = [i for i in range(1, n) if st[i, 0] > 600 and st[i, 1] <= 10]
    keyhis = key.copy(); keyhis[..., 3] = np.where(np.isin(lab, hi_), key[..., 3], 0)
    keyhis[700:, 745:, 3] = 0                                   # the key's empty clip and rail bits stay on the plate
    for f in ['01', '02', '03', '04', '05', '06', '07']:
        L = rd(f'palm/{f}.png')
        if f != '07':
            L = remove_rail_strips(L)
            a = L[..., 3]
            cut = np.zeros_like(a); cut[740:, 690:] = 1        # the clip, handset and cord pieces
            if f == '06':
                cut[:, 600:] = 1                               # his hand, handset and cord: rebuilt below
            a[cut == 1] = 0
            L[..., 3] = a
            L = drop_small(L, 800)
            # her forearm below the rail: the cells' lower forearm was a faded, streaked join; continue the drawn
            # forearm from just under the rail down to the blanket along its own edges
            L = extend_down(L, 1000, 0, 560)
            L[1278:, :560, 3] = 0
            if f == '05':
                L = extend_up(L, 300, 600, 1024)
            if f == '06':
                # p6 = the S1-05 key's hand + handset + cord as one cel, half way between the clip and the key
                b6 = (794.63, 578.05)
                H = shift(keyhis, b6[0] - bk[0], b6[1] - bk[1])
                H = extend_up(H, int(b6[1] - bk[1]) + 8, 600, 1024)
                H[1262:, :, 3] = 0
                L = over(L, H)
        wr(f'palm/{f}.png', L)


# ------------------------------------------------------------------ 4. press
# press: one cord only. Per row (y 700-990) keep the cord run near its centre line (read off the layers on a grid);
# this drops the second, cut-off cord strand in q1/q1b and the rail and wall blocks stuck to the cord.
CORD_PATH = {
    '02': [(700, 683), (800, 683), (900, 680), (990, 680)],
    '03': [(648, 662), (700, 672), (760, 690), (820, 715), (860, 745), (990, 745)],
    '04': [(745, 612), (790, 660), (830, 705), (860, 725), (990, 727)],
}


def keep_cord(L, path, y0=700, y1=990, x0=560, x1=800, half=34):
    ys = [p[0] for p in path]; xs = [p[1] for p in path]
    for y in range(y0, y1):
        if y < ys[0]:
            continue
        c = np.interp(y, ys, xs)
        row = L[y, x0:x1, 3]
        xx = np.arange(x0, x1)
        row[np.abs(xx - c) > half] = 0
    return L


def fix_press():
    for f in ['01', '02', '03', '04', '05', '06', '07']:
        L = rd(f'press/{f}.png')
        if f in CORD_PATH:
            L = keep_cord(L, CORD_PATH[f])
        L[842:962, :600, 3] = 0                            # old rail pieces next to her hand (the plate has the rail)
        L = drop_small(L, 1500)
        wr(f'press/{f}.png', L)


# ------------------------------------------------------------------ 5. beta-exit
def fix_beta_exit():
    """h1/h2 were pasted as a whole box (x 298-707, y 415-1115) of the cell, so its slightly shifted window, curtain and
    wall moved for 5 frames. Keep only what changed against S1-07 (his new pose and where his old pose was), never the
    window and curtain left of his head."""
    P = cv2.imread(os.path.join(HT, 'art/final/S1-07.png')).astype(np.float32)
    for f in ['01', '02']:
        L = rd(f'beta-exit/{f}.png')
        d = np.abs(L[..., :3].astype(np.float32) - P).max(2) * (L[..., 3] > 0)
        m = (d > 35).astype(np.uint8)
        m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
        m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8))
        n, lab, st, _ = cv2.connectedComponentsWithStats(m)
        big = [i for i in range(1, n) if st[i, 4] > 4000]
        m = np.isin(lab, big).astype(np.uint8)
        inv = (1 - m).astype(np.uint8)                       # fill holes
        n2, lab2, st2, _ = cv2.connectedComponentsWithStats(inv)
        border = set(np.unique(np.concatenate([lab2[0], lab2[-1], lab2[:, 0], lab2[:, -1]])))
        m = np.where(np.isin(lab2, list(border)), m, 1).astype(np.uint8)
        m = cv2.dilate(m, np.ones((7, 7), np.uint8))
        m[:820, :440] = 0
        mf = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 2)
        L[..., 3] = (L[..., 3] * mf).astype(np.uint8)
        wr(f'beta-exit/{f}.png', L)


# ------------------------------------------------------------------ 6. catch (S1-03)
def skin_mask(im):
    h = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)
    H, Sa, V = h[..., 0].astype(int), h[..., 1].astype(int), h[..., 2].astype(int)
    return ((H >= 5) & (H <= 22) & (Sa > 90) & (V > 120)).astype(np.uint8)


def big_parts(m, min_px=1500):
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    return np.isin(lab, [i for i in range(1, n) if st[i, 4] >= min_px]).astype(np.uint8)


REG = (slice(760, 1140), slice(280, 720))      # the hands area of S1-03a/S1-03 (y, x)


def fix_catch():
    """c1..c6 were whole boxes of a redrawn ChatGPT cell: rail, posts, gown, jeans and a yellow patch of his forearm
    all jumped against the plate. Keep only the cells' skin (her hand and forearm, his hand), colour-matched to the key,
    over a plate with both K1 hands removed (S1-03 pixels where S1-03a had a hand); his forearm above y 870 stays the
    plate's. The head cells c5/c6 lose the curtain box left of his head."""
    K1 = cv2.imread(os.path.join(HT, 'art/final/S1-03a.png')); K2 = cv2.imread(os.path.join(HT, 'art/final/S1-03.png'))
    reg = np.zeros(K1.shape[:2], np.uint8); reg[REG] = 1
    def loose_skin(im):
        h = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)
        return ((h[..., 0] >= 4) & (h[..., 0] <= 24) & (h[..., 1] > 60) & (h[..., 2] > 90)).astype(np.uint8)
    hands = reg.copy(); hands[:870, 540:] = 0                  # his forearm above y 870 stays the plate's (K1 = K2 there)
    s1 = big_parts(skin_mask(K1) * hands); s2 = big_parts(skin_mask(K2) * reg)
    k2h = cv2.dilate(s2, np.ones((9, 9), np.uint8))
    diff = (np.abs(K1.astype(int) - K2.astype(int)).max(2) > 40).astype(np.uint8) * hands
    k1h = np.maximum(cv2.dilate(s1, np.ones((21, 21), np.uint8)), cv2.dilate(diff, np.ones((5, 5), np.uint8))) * hands
    take = (k1h == 1) & (k2h == 0)
    plate = K1.copy(); plate[take] = K2[take]
    k2_mean = K2[s2 == 1].reshape(-1, 3).astype(np.float32).mean(0)
    for f in ['02', '03', '04', '05', '06', '07']:
        L = rd(f'catch-hands/{f}.png')
        sk = big_parts(skin_mask(L[..., :3]) * (L[..., 3] > 128) * reg)
        ramp = np.clip((np.arange(sk.shape[0]) - 850) / 30.0, 0, 1)[:, None]
        mm = np.where(np.arange(sk.shape[1])[None, :] >= 540, ramp, 1.0) * cv2.dilate(sk, np.ones((5, 5), np.uint8))
        mm = cv2.GaussianBlur(mm.astype(np.float32), (0, 0), 1.0)
        rgb = L[..., :3].astype(np.float32)
        gain = k2_mean / np.maximum(rgb[sk == 1].reshape(-1, 3).mean(0), 1)
        rgb = np.clip(rgb * gain, 0, 255)
        C = np.clip(plate.astype(np.float32) * (1 - mm[..., None]) + rgb * mm[..., None] + 0.5, 0, 255).astype(np.uint8)
        # what is left of the K1 hands (slivers beside the new arm, where S1-03 has its own arm): fill from around
        # K1 hand pixels kept beside S1-03's own hand (fingertip bits, an arm edge): small, filled from around them
        R = (k1h == 1) & (~take) & (mm < 0.3) & (diff == 1)
        R = cv2.dilate(R.astype(np.uint8), np.ones((3, 3), np.uint8))
        C = cv2.inpaint(C, R, 3, cv2.INPAINT_TELEA)
        al = np.maximum(k1h.astype(np.float32), mm)
        al = cv2.GaussianBlur(al, (0, 0), 1.0)
        wr(f'catch-hands/{f}.png', np.dstack([C, np.clip(al * 255 + 0.5, 0, 255).astype(np.uint8)]))
        print('catch', f, 'skin gain', np.round(gain, 3), 'filled px', int(R.sum()))
    for f in ['01', '02']:
        L = rd(f'catch-head/{f}.png')
        a = L[..., 3].astype(np.float32)
        ramp = np.clip((np.arange(a.shape[1]) - 650) / 10.0, 0, 1)[None, :]
        L[..., 3] = (a * ramp).astype(np.uint8)
        wr(f'catch-head/{f}.png', L)


# ------------------------------------------------------------------ 7. mummy-smile
def fix_mummy_smile():
    """s1/s2 were whole-head cells: her hair and face lines redrew for 7 frames (boil) while only the mouth should move
    (S1-08 and S1-09 share the head pose). Keep only the mouth and cheeks of the cells (feathered ellipse)."""
    m = np.zeros((1536, 1024), np.float32)
    cv2.ellipse(m, (380, 662), (95, 48), 0, 0, 360, 1, -1)
    m = cv2.GaussianBlur(m, (0, 0), 8)
    for f in ['02', '03']:
        L = rd(f'mummy-smile/{f}.png')
        L[..., 3] = (L[..., 3].astype(np.float32) * m).astype(np.uint8)
        wr(f'mummy-smile/{f}.png', L)


# ------------------------------------------------------------------ 8. mummy-blink
def fix_mummy_blink():
    """The half-blink cell redrew her cheek, jaw edge and a white fleck under her eye (reads as a tear: not allowed).
    Keep only the two eyes (lids) of it."""
    m = np.zeros((1536, 1024), np.float32)
    cv2.ellipse(m, (309, 593), (40, 17), -15, 0, 360, 1, -1)
    cv2.ellipse(m, (391, 567), (40, 22), -15, 0, 360, 1, -1)
    m = cv2.GaussianBlur(m, (0, 0), 4)
    L = rd('mummy-blink/01.png')
    L[..., 3] = (L[..., 3].astype(np.float32) * m).astype(np.uint8)
    wr('mummy-blink/01.png', L)


if __name__ == '__main__':
    fix_plates(); fix_pull(); fix_palm(); fix_press(); fix_beta_exit(); fix_catch(); fix_mummy_smile(); fix_mummy_blink()
    print('fixed layers in', OUT)
