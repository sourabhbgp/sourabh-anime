"""bat53.py: scene 1's bat as ONE layer for all of S5-3 -> layers/s53-bat.png (upright, axis x = 100, rows as the source picture from y = 680).
Knob, upper handle and blade from the master, the handle under his hand from 'low'; blade shoulders cut to the slope of S0-hook-props / S5-grip.
put(state, a, skip): old bat out (smooth wall), layer in, turned about its toe, hands and sleeves of the state stay in front."""
import numpy as np, cv2, sys; sys.path.insert(0, '../work-s2v5'); import comp as C
H, W = 1672, 941; Y0, CX, BW = 680, 100, 200; TOE = (490.5, 1640.0); UP, LEAN = 0.0, -0.0605; INK = (20, 14, 16)
def rows(p, a, b, w=BW):                                              # the picture turned so that the line x = a*y+b stands upright at CX (small angle about y0 = middle)
    t = np.arctan(a); ym = 1150; M = np.float32([[np.cos(t), np.sin(t), a*ym+b-np.cos(t)*CX-np.sin(t)*(ym-Y0)], [-np.sin(t), np.cos(t), ym+np.sin(t)*CX-np.cos(t)*(ym-Y0)]])
    return cv2.warpAffine(p, M, (w, H-Y0), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
def build():
    m, l = C.load('out/s53s-master.png'), C.load('out/s53s-low.png'); hx = 484.5
    hu = rows(m, -.0134, 483.3+.0134*900); hl = rows(l, -.0589, 530.7+.0589*900); bl = rows(m, .0095, 485.2-.0095*1090); y = lambda v: v-Y0
    r = bl.copy(); r[:y(924)] = hu[:y(924)]; k = 53/51; hl = cv2.warpAffine(hl, np.float32([[k, 0, 100.5-k*100.5], [0, 1, 0]]), (BW, H-Y0), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); ta, tb = hu[y(860):y(915), 80:120], hl[y(935):y(990), 80:120]; dk = cv2.GaussianBlur((np.abs(hl-np.median(m[640:690, 420:600].reshape(-1, 3), 0)).max(2) > 60).astype(np.float32), (0, 0), .8)[..., None]; hl = hl*(1+dk*(np.median(ta, 0).mean(0)/np.median(tb, 0).mean(0)-1)); r[y(924):y(1086)] = hl[y(924):y(1086)]
    ref = np.median(m[640:690, 420:600].reshape(-1, 3), 0)
    def edge(q, v, lo, hi):                                           # from the axis outwards to the wall
        d = np.abs(q[v-2:v+3].mean(0)-ref).max(1) > 60; a = b = CX
        while a > lo and d[a-3:a].any(): a -= 1
        while b < hi and d[b+1:b+4].any(): b += 1
        if v >= 420: xs = np.where(np.abs(q[v-2:v+3].mean(0)-ref).max(1)[36:168] > 45)[0]; return 36+xs[0], 36+xs[-1]+1      # blade: from the wall inwards
        return a, b+1
    E = {v: edge(r, y(v), 40, 160) for v in list(range(712, 1084, 6))+list(range(1130, 1660, 10))}; return r, E
def layer():
    r, E = build(); y = lambda v: v-Y0; z = 8; h = H-Y0
    hs = [v for v in E if 770 <= v <= 1070]; L, R = [np.array([0, np.median([E[v][k] for v in hs])]) for k in (0, 1)]; print([E[v] for v in hs][::4]); bs = [v for v in E if v >= 1140]; md = lambda k: np.convolve(np.pad([np.median([E[w][k] for w in bs if abs(w-v) <= 20]) for v in bs], 2, 'edge'), np.ones(5)/5, 'valid'); bl_, br_ = md(0), md(1); fl = lambda v: float(np.interp(v, bs, bl_)); fr = lambda v: float(np.interp(v, bs, br_))
    print('handle %.1f..%.1f' % (np.polyval(L, 900), np.polyval(R, 900)), 'blade %.1f..%.1f' % (fl(1200), fr(1200)))
    big = cv2.resize(r, None, fx=z, fy=z, interpolation=cv2.INTER_CUBIC); g = lambda P: np.int32(np.round((np.float32(P)-[0, Y0])*z)); n0, n1 = np.polyval(L, 1080)-2, np.polyval(R, 1080)+2; T, SL = 1085, 44
    import thumb as TH
    cl = TH.spline(np.float32([(n0, T), (n0-6, T+10), (fl(T+SL)+7, T+SL-11), (fl(T+SL)+1.9, T+SL), (fl(T+SL+18)+1.9, T+SL+18)])); cr = TH.spline(np.float32([(n1, T), (n1+7, T+10), (fr(T+SL)-7, T+SL-11), (fr(T+SL)-1.9, T+SL), (fr(T+SL+18)-1.9, T+SL+18)]))
    wood = np.median(r[y(1140):y(1160), 70:120].reshape(-1, 3), 0); side = np.median(r[y(1150):y(1300), int(fr(1200))-9:int(fr(1200))-5].reshape(-1, 3), 0)
    # wood where the old square top line ran, then the narrow side on the right slope, then the ink
    old = np.zeros((h, BW), np.float32); cv2.rectangle(old, (0, y(1082)), (BW, y(1101)), 1, -1); fill = np.repeat(r[y(1103):y(1104)], h, 0); hn = np.zeros((h, BW), np.float32); cv2.rectangle(hn, (int(n0), 0), (int(np.ceil(n1)), y(1089)), 1, -1); old = cv2.GaussianBlur(old*(1-hn), (0, 0), .8); r2 = C.paste(r, fill, old); big = cv2.resize(r2, None, fx=z, fy=z, interpolation=cv2.INTER_CUBIC)
    cv2.fillPoly(big, [g(np.vstack([cr, (cr-[7.5, -2])[::-1]]))], side.tolist(), cv2.LINE_AA)
    for c in (cl, cr): cv2.polylines(big, [g(c)], False, INK, int(3.6*z), cv2.LINE_AA)
    cv2.line(big, tuple(g([(n0, T+1)])[0]), tuple(g([(n1, T+1)])[0]), INK, int(2.6*z), cv2.LINE_AA)
    yy = np.array([v for v in E if v <= 1070][::-1]); kl = [E[v][0]+.6 if v < 768 else np.polyval(L, v)+.4 for v in yy]; kr = [E[v][1]-.6 if v < 768 else np.polyval(R, v)-.4 for v in yy]
    top = [(E[712][0]+3, 709), (E[712][0]+10, 706.5), (E[712][1]-10, 706.5), (E[712][1]-3, 709)]; bot = np.arange(T+SL+20, H, 10)
    S = np.vstack([np.float32([[fl(v)+.5, v] for v in bot[::-1]]), (cl-[1.5, 0])[::-1], np.float32(list(zip(kl, yy))), top, np.float32(list(zip(kr, yy)))[::-1], cr+[1.5, 0], np.float32([[fr(v)-.5, v] for v in bot])])
    A = np.zeros(big.shape[:2], np.uint8); cv2.fillPoly(A, [g(S)], 255); sz = (BW, h); out = np.dstack([cv2.resize(big, sz, interpolation=cv2.INTER_AREA).clip(0, 255), cv2.resize(A, sz, interpolation=cv2.INTER_AREA)]).astype(np.float32); C.save(out[..., :3], 'out/bat53-rgb.png'); cv2.imwrite('layers/s53-bat.png', cv2.cvtColor(out.clip(0, 255).astype(np.uint8), cv2.COLOR_RGBA2BGRA)); return out
_B = None
def turned(a):                                                       # the layer in the picture, axis x = TOE.x + a*(y - TOE.y)
    global _B
    if _B is None: _B = layer()
    t = np.arctan(a); M = np.float32([[np.cos(t), np.sin(t), 0], [-np.sin(t), np.cos(t), 0]]); c = np.float32([CX, TOE[1]-Y0]); M[:, 2] = np.float32(TOE)-M[:, :2]@c
    pm = _B.copy(); pm[..., :3] *= pm[..., 3:]/255; q = cv2.warpAffine(pm, M, (W, H), flags=cv2.INTER_CUBIC, borderValue=0); al = (q[..., 3]/255).clip(0, 1); return q[..., :3].clip(0, 255), al
def wall(p):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); u, v = (xx-470)/300, (yy-1100)/500; B = np.stack([np.ones_like(u), u, v, u*v, u*u, v*v, v**3, u*v*v], -1); z = np.zeros((H, W), bool); z[600:1620, 390:640] = 1; med = np.median(p[640:690, 420:600].reshape(-1, 3), 0); k = z & (np.abs(p-med).max(2) < 14)
    for _ in range(3): co = np.linalg.lstsq(B[k][::7], p[k][::7], rcond=None)[0]; f = B@co; k = z & (np.abs(p-f).max(2) < 5)
    return f.astype(np.float32)
OLD = {'master': (-.0134, 483.3), 'lean': (-.1, 534.8)}                # axis of the drawn handles: slope, x at y = 900
def put(p, a, old_axis=(-.0589, 530.7), f=None, tight=None):         # tight = (x0, y0, x1, y1): there the bat may cover the wall pixels round the fingers (no pale fringe)
    f = wall(p) if f is None else f; near = (np.abs(p-f).max(2) < 9).astype(np.uint8); n, lab, st, _ = cv2.connectedComponentsWithStats(near, 4); w = np.isin(lab, [i for i in range(1, n) if st[i, 4] > 900])
    z = np.zeros((H, W), np.uint8); z[690:1672, 405:640] = 1; lum = p.max(2); s = ((~w) & (lum > 135) & (p[..., 0] > p[..., 2]+25)).astype(np.uint8); s[1084:, 418:590] = 0; s = cv2.morphologyEx(s, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)); n, lab, st, _ = cv2.connectedComponentsWithStats(s, 4); s = np.isin(lab, [i for i in range(1, n) if st[i, 4] > 150]).astype(np.uint8); keep = cv2.dilate(s, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
    if tight: x0, y0, x1, y1 = tight; k2 = cv2.morphologyEx((keep & ((np.abs(p-f).max(2) >= 24) | (s > 0))).astype(np.uint8), cv2.MORPH_OPEN, np.ones((2, 2), np.uint8)); keep[y0:y1, x0:x1] = k2[y0:y1, x0:x1]
    X = lambda y: old_axis[1]+old_axis[0]*(y-900) if y < 1078 else TOE[0]+a*(y-TOE[1])
    old = np.zeros((H, W), np.uint8); cv2.fillPoly(old, [np.int32([(X(y)+d, y) for y, d in ((695, -42), (695, 42), (752, 42), (752, 33), (1077, 34), (1078, 78), (1300, 72), (1672, 72), (1672, -72), (1300, -72), (1078, -72), (1077, -34), (752, -33), (752, -42))])], 1); old = old*(~w)*(1-keep); old = cv2.dilate(old.astype(np.uint8), np.ones((5, 5), np.uint8))*(1-keep)
    m = cv2.GaussianBlur(old.astype(np.float32), (0, 0), .7); r = C.paste(p, f, m); q, al = turned(a); al2 = al*(1-cv2.GaussianBlur(keep.astype(np.float32), (0, 0), .7)); al2 = al2[..., None]; return r*(1-al2)+q/np.maximum(al, 1e-3)[..., None]*al2*(al > 1e-3)[..., None]
if __name__ == '__main__':
    S = '/private/tmp/claude-501/s/148420935558/scratchpad/'; layer(); o = []
    for n in ('master', 'lean', 'left', 'both', 'open', 'clear', 'low'): r = put(C.load(f'out/s53s-{n}.png'), UP if n == 'master' else LEAN, OLD.get(n, (-.0589, 530.7))); o.append(r[690:1400, 400:640])
    C.save(np.hstack(o), S+'a.png')
