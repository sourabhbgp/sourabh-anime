"""Press sheets D2/D3 (ChatGPT zoomed the crop, same zoom in both): segment his hand + handset + cord in cell space
(no plate difference, colours differ), place with one fit found on her static hand (D2 cell 1), composite over plateD
(plateB + her hand from S1-05).  usage: press_cells.py <sheet dir name> <work dir name>"""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from anim_lib import *
sheet, wd = sys.argv[1:3]
os.chdir(ROOT + '/anim')
F = ROOT + '/final/'
H, W = 1536, 1024
plateD = load('work/plateD.png'); k5 = load(F + 'S1-05.png'); k6 = load(F + 'S1-06.png')
S, TX, TY = 0.9495, -2.55, 189.25  # D3: registered on lamp, bottles, rail and her hand of S1-05
cells = cut_grid('sheets/%s/grid.png' % sheet, 2, 2)
Y, X = np.mgrid[0:1024, 0:1024]
yy, xx = np.mgrid[0:H, 0:W]
outs = []
REG = len(sys.argv) > 3 and sys.argv[3] == 'reg'
mvmask = load('work/D3-mask.png', 'L') > 127
fits = {}
for i, c in enumerate(cells, 1):
    c = resize(c, (1024, 1024))
    S, TX, TY = 0.9495, -2.55, 189.25
    if REG:
        w0 = warp(c, S, TX, TY, (H, W))
        vv = ndi.binary_erosion(warp(np.ones((1024, 1024), np.float32), S, TX, TY, (H, W), order=0) > 0.5, iterations=10)
        st = vv & ~ndi.binary_dilation(mvmask, iterations=10)
        s2, tx2, ty2, res = register(w0, k5, st, s0=1.0, step=4)
        S, TX, TY = S * s2, TX * s2 + tx2, TY * s2 + ty2
        print(i, 'registered', round(S, 4), round(TX, 1), round(TY, 1), 'res', round(res, 2))
    fits[i] = [S, TX, TY]
    r, g, b = c[..., 0], c[..., 1], c[..., 2]
    skin = skin_like(c)
    skin = ndi.binary_fill_holes(ndi.binary_closing(ndi.binary_opening(skin, iterations=2), iterations=3))
    lab, n = ndi.label(skin)
    his = np.zeros_like(skin)
    best_sz = 0
    for j in range(1, n + 1):
        cj = lab == j
        ys, xs = np.nonzero(cj)
        if cj.sum() > 1500 and ys.min() < 15 and xs.mean() > 450 and cj.sum() > best_sz:
            his = cj; best_sz = cj.sum()
    # the orange button: saturated orange blob of button size, not one of the static bottle labels (x < 350)
    orange = (r > 215) & (b < 90) & ((r - g) > 80) & ((g - b) > 30)
    orange = ndi.binary_opening(orange, iterations=2)
    lab, n = ndi.label(orange); sz = ndi.sum(orange, lab, range(1, n + 1))
    cand = [j + 1 for j, v in enumerate(sz) if 800 < v < 9000 and ndi.center_of_mass(lab == j + 1)[1] > 350]
    btn = lab == max(cand, key=lambda j: sz[j - 1])
    cream = (c.min(-1) > 150) & ((c.max(-1) - c.min(-1)) < 85)
    cl, cn = ndi.label(ndi.binary_closing(cream | btn, iterations=2))
    ids = np.unique(cl[ndi.binary_dilation(btn, iterations=4)]); ids = ids[ids > 0]
    hs = np.isin(cl, ids)
    # cord: cream pixels in a column under the handset, connected through closing
    ys, xs = np.nonzero(hs)
    col = (np.abs(X - xs.mean()) < 90) & (Y > ys.min())
    by, bx = ndi.center_of_mass(btn)
    rail_top_cell = int((826 - TY) / S) if not REG else 1015
    col = (np.abs(X - bx) < 80) & (Y > by + 20) & (Y < rail_top_cell)
    purple = (b > g + 8) & (r < 175) & ((r - b) < 30)
    labs, ns = ndi.label(skin)
    herc = np.zeros_like(skin)
    for j in range(1, ns + 1):
        cj = labs == j
        if cj.sum() > 3000 and X[cj].mean() < 450 and Y[cj].max() > 900:
            herc |= cj
    cord = col & ~purple & ~ndi.binary_dilation(herc, iterations=2) & ~his
    cord = ndi.binary_opening(cord, iterations=1)
    cord = ndi.binary_closing(cord, iterations=4)
    lab_, n_ = ndi.label(cord)
    if n_:
        touch = np.unique(lab_[ndi.binary_dilation(hs, iterations=15) & cord]); touch = touch[touch > 0]
        cord = np.isin(lab_, touch)
    cord = ndi.binary_fill_holes(cord) & col
    m = his | hs | cord
    save(np.dstack([his*255, hs*255, cord*255]), "work/%s/m-%02d.png" % (wd, i))
    m = ndi.binary_fill_holes(ndi.binary_closing(m, iterations=3))
    m &= ~(ndi.binary_erosion(herc, iterations=2))   # never her skin
    full = warp(c, S, TX, TY, (H, W))
    a = warp(m.astype(np.float32), S, TX, TY, (H, W))
    # his arm above the drawn area (rows < cell top): extrude the drawn forearm straight on along its principal axis
    top = int(np.ceil(TY)) + 3
    src_y = top + 6
    band = np.zeros((H, W), bool); band[src_y:src_y + 140] = True
    xx_all = np.arange(W)[None, :]
    arm = (a > 0.5) & skin_like(full) & band & (xx_all > 380)
    lab_, n_ = ndi.label(arm)
    if n_:
        # the component that reaches the source row
        ids = np.unique(lab_[src_y][lab_[src_y] > 0])
        if len(ids):
            sz_ = {j: (lab_ == j).sum() for j in ids}
            armc = lab_ == max(sz_, key=sz_.get)
            # aim the extrusion at where the key's arm leaves the top of the frame (S1-05 for the first cells, S1-06 later)
            kf = k5 if (i <= 2 or REG) else k6
            pBl = load('work/plateB.png')
            km_ = (np.abs(kf[8:30] - pBl[8:30]).sum(-1) > 40) & skin_like(kf[8:30])
            kx0 = np.nonzero(km_)[1].mean()
            print(i, 'key arm exit x %.0f' % kx0)
            cx_src = np.nonzero(armc[src_y])[0].mean()
            k = (cx_src - kx0) / float(src_y)          # x shift per row going down; going up we subtract
            k = -k
            srow_f = full[src_y].copy(); srow_a = (armc[src_y]).astype(np.float32)
            xs_ = np.arange(W, dtype=np.float32)
            for y in range(0, src_y):
                sh = (y - src_y) * k
                for ch in range(3):
                    full[y, :, ch] = np.where(srow_a[np.clip((xs_ - sh).astype(int), 0, W - 1)] > 0,
                                              np.interp(xs_ - sh, xs_, srow_f[:, ch]), full[y, :, ch])
                a[y] = np.interp(xs_ - sh, xs_, srow_a, left=0, right=0)
            a[:src_y + 2] = np.clip(ndi.gaussian_filter(a[:src_y + 2], 1.0), 0, 1)
            print(i, 'arm extruded from row %d toward the key arm exit (%.2f px per row)' % (src_y, k))
    kf2 = k5 if (i <= 2 or REG) else k6
    below = np.zeros((H, W), bool); below[(840 if not REG else int(TY + 1005 * S)):] = True
    xwin = np.zeros((H, W), bool)
    if i <= 2: xwin[:, 620:840] = True
    else: xwin[:, 300:560] = True
    kc = (np.abs(kf2 - plateD).sum(-1) > 45) & below & xwin
    kc = ndi.binary_closing(ndi.binary_opening(kc, iterations=1), iterations=3)
    lab_, n_ = ndi.label(kc)
    if n_:
        sz_ = ndi.sum(kc, lab_, range(1, n_ + 1)); kc = lab_ == (np.argmax(sz_) + 1)
    ka_ = np.clip(ndi.gaussian_filter(kc.astype(np.float32), 1.0) * 1.3, 0, 1)
    full = np.where(kc[..., None], kf2, full); a = np.maximum(a * (1 - below), ka_)
    # gap between the handset's lower end and the rail: continue the key's coiled cord up to the handset
    hsf = warp(hs.astype(np.float32), S, TX, TY, (H, W)) > 0.5
    if i <= 2 and not REG and hsf.any() and kc.any():
        hy, hx = np.nonzero(hsf)
        bot = hy.max(); bx_ = hx[hy > bot - 12].mean()
        cy_, cx_ = np.nonzero(kc)
        top_k = cy_.min(); kx = cx_[cy_ < top_k + 40].mean()
        if bot + 4 < 840:
            strip_rows = np.arange(bot - 4, 846)
            period = 80
            for y in strip_rows:
                t = (y - (bot - 4)) / max(846 - (bot - 4), 1)
                xc = bx_ * (1 - t) + kx * t
                sy = top_k + 10 + ((y - bot) % period)
                dx = int(round(xc - kx))
                src = np.arange(W) - dx
                ok = (src >= 0) & (src < W)
                rowm = np.zeros(W, bool); rowm[ok] = kc[sy, src[ok]]
                full[y, rowm] = kf2[sy, src[rowm]]
                a[y, rowm] = np.maximum(a[y, rowm], 1.0)
            print(i, 'cord bridged from y %d to the rail' % bot)
    if REG:
        # D4: the cord hangs straight as in S1-05; carry the key's whole cord with the handset (button offset)
        def button(img, valid_=None):
            rr, gg, bb = img[..., 0], img[..., 1], img[..., 2]
            o = (rr > 215) & (bb < 90) & ((rr - gg) > 80) & ((gg - bb) > 30) & (xx > 600) & (yy > 300) & (yy < 1000)
            o = ndi.binary_opening(o, iterations=2)
            lb, nb = ndi.label(o); sb = ndi.sum(o, lb, range(1, nb + 1))
            return np.array(ndi.center_of_mass(lb == (np.argmax(sb) + 1)))
        bk = np.array([666.0, 744.0]); bc = np.array([S * by + TY, S * bx + TX])  # S1-05 button centre (measured)
        dyx = bc - bk
        kcord = (np.abs(k5 - plateD).sum(-1) > 30) & (np.abs(xx - bk[1]) < 70) & (yy > bk[0] + 70)
        kcord = ndi.binary_fill_holes(ndi.binary_closing(ndi.binary_opening(kcord, iterations=1), iterations=4))
        ca = warp(np.clip(ndi.gaussian_filter(kcord.astype(np.float32), 1.0) * 1.3, 0, 1), 1.0, dyx[1], dyx[0], (H, W))
        cf = warp(k5, 1.0, dyx[1], dyx[0], (H, W))
        below_hs = yy > bc[0] + 75
        a = np.where(below_hs, 0, a)
        full = np.where((ca > 0.05)[..., None], cf, full); a = np.maximum(a, ca)
        print(i, 'key cord carried by', np.round(dyx, 1), 'bk', np.round(bk), 'bc', np.round(bc))
    os.makedirs('work/' + wd, exist_ok=True)
    save(to_rgba(full, a), 'work/%s/L-%02d.png' % (wd, i))
    outs.append(resize(comp(plateD, [to_rgba(full, a)]), (256, 384)))
save(np.concatenate([resize(k5, (256, 384))] + outs + [resize(k6, (256, 384))], 1), 'work/%s/strip.png' % wd)
