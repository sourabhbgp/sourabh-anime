"""faces5.py: face fixes after the fresh check, drawn or pasted in film pixels (941x1672). Heads stay locked; only what is named changes."""
import numpy as np, cv2, thumb as T; Z = 8
def ed(img, box, fn):                                                 # draw 8x larger inside box, back with area filtering
    x0, y0, x1, y1 = box; c = cv2.resize(img[y0:y1, x0:x1], None, fx=Z, fy=Z, interpolation=cv2.INTER_CUBIC); o = c.copy(); g = lambda P: np.int32(np.round((np.float32(P)-[x0, y0])*Z)); fn(c, g); d = np.abs(c-o).max(2) > 0
    m = cv2.resize(d.astype(np.float32), (x1-x0, y1-y0), interpolation=cv2.INTER_AREA)[..., None]; s = cv2.resize(c, (x1-x0, y1-y0), interpolation=cv2.INTER_AREA); r = img.copy(); r[y0:y1, x0:x1] = np.where(m > 0, s, r[y0:y1, x0:x1]); return r
def pen(c, g, P, w, ink, taper=(.35, .35)):                           # a line with thin ends, w in film pixels
    q = T.spline(np.float32(P), 40); t = np.linspace(0, 1, len(q)); k = np.minimum(1, np.minimum(taper[0]+(1-taper[0])*t/.3, taper[1]+(1-taper[1])*(1-t)/.3)); L = np.zeros(c.shape[:2], np.uint8)
    for p, v in zip(g(q), k): cv2.circle(L, tuple(int(a) for a in p), max(1, int(round(w*v*Z/2))), 255, -1, cv2.LINE_AA)
    a = (L/255.)[..., None]; c[:] = c*(1-a)+np.float32(ink)*a
def wipe(img, P, grow=0, clip=None):                                  # skin over old lines, filled from around them
    m = np.zeros(img.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32(np.round(P))], 1)
    if grow: m = cv2.dilate(m, np.ones((2*grow+1,)*2, np.uint8))
    if clip is not None: m &= clip
    x, y, w, h = cv2.boundingRect(m); s = np.s_[max(0, y-30):y+h+30, max(0, x-30):x+w+30]; r = img.copy(); f = cv2.inpaint(img[s].clip(0, 255).astype(np.uint8), m[s], 4, cv2.INPAINT_TELEA).astype(np.float32); a = cv2.GaussianBlur(m[s].astype(np.float32), (0, 0), .5)[..., None]*(cv2.dilate(m[s], np.ones((3, 3), np.uint8))[..., None]); r[s] = r[s]*(1-a)+f*a; return r
V = lambda o, k: (lambda P: [(o[0]+x/k, o[1]+y/k) for x, y in P])
# ---- S5-1a-4, 5: brows of the snap, inner ends down and together
def snap(p):
    v = V((270, 420), 1000/150); q = p.copy(); skin = lambda pts: np.median(np.concatenate([p[int(y)-2:int(y)+3, int(x)-2:int(x)+3].reshape(-1, 3) for x, y in v(pts)]), 0)
    A, B = skin([(560, 140), (700, 135), (800, 160)]), skin([(600, 262), (700, 250), (800, 240)]); LS = skin([(185, 262), (215, 270), (180, 175)])
    def f(c, g):
        mk = np.zeros(c.shape[:2], np.uint8); cv2.fillPoly(mk, [g(v([(476, 250), (496, 186), (560, 152), (700, 146), (800, 160), (854, 188), (850, 214), (760, 224), (640, 236), (560, 250), (500, 258)]))], 255); yy = np.mgrid[0:c.shape[0], 0:c.shape[1]][0]; t0, t1 = g(v([(0, 150)]))[0][1], g(v([(0, 250)]))[0][1]
        t = np.clip((yy-t0)/(t1-t0), 0, 1)[..., None]; a = cv2.GaussianBlur(mk, (0, 0), 5)[..., None]/255.*(mk[..., None] > 0); c[:] = c*(1-a)+(A*(1-t)+B*t)*a
        cv2.fillPoly(c, [g(v([(146, 186), (232, 190), (240, 215), (250, 252), (180, 246), (124, 240), (132, 212)]))], LS.tolist(), cv2.LINE_AA)
        cv2.fillPoly(c, [g(v([(82, 196), (97, 200), (99, 238), (80, 238)]))], LS.tolist(), cv2.LINE_AA)
    q = ed(q, (274, 430, 410, 470), f)
    free = q.copy(); INK = (18, 12, 14)
    def b(c, g):
        cv2.fillPoly(c, [g(np.vstack([T.spline(np.float32(v([(448, 224), (510, 218), (610, 196), (725, 172), (862, 164)]))), T.spline(np.float32(v([(862, 169), (740, 196), (620, 228), (520, 254), (448, 264)])))]))], INK, cv2.LINE_AA)
        cv2.fillPoly(c, [g(np.vstack([T.spline(np.float32(v([(70, 184), (130, 188), (200, 206), (275, 234)]))), T.spline(np.float32(v([(275, 274), (200, 244), (130, 216), (70, 206)])))]))], INK, cv2.LINE_AA)
        pen(c, g, v([(388, 236), (396, 252), (394, 276)]), .9, (120, 70, 50))
    r = ed(q, (274, 430, 410, 470), b); ok = cv2.GaussianBlur((free.max(2) > 120).astype(np.float32), (0, 0), .5)[..., None]; r = free*(1-ok)+r*ok; return r
# ---- S5-1b-1, 2, 3: her nose and mouth
def sis_flat(p, src):
    dx, dy = -32, 118; y0, y1, x0, x1 = 590, 624, 696, 727; s = src[y0:y1, x0:x1]; k = s/np.median(s.reshape(-1, 3), 0); k = cv2.GaussianBlur(k, (0, 0), .7); m = np.zeros(k.shape[:2], np.float32); m[3:-3, 3:-3] = 1; m = cv2.GaussianBlur(m, (0, 0), 1.2)[..., None]
    r = p.copy(); t = np.s_[y0+dy:y1+dy, x0+dx:x1+dx]; r[t] = r[t]*(1+(k-1)*m*1.0); return r
def sis_down(p):
    v = V((610, 680), 5.); INK = (112, 62, 48); f = lambda c, g: (pen(c, g, v([(341, 373), (352, 369.5), (362, 368.5), (373, 369.5), (383, 373)]), 1.4, INK), pen(c, g, v([(374, 306), (380, 313), (376, 320)]), 1.2, (196, 118, 84)))
    r = ed(p, (660, 735, 700, 765), f); s = np.s_[735:765, 660:700]; r[s] = cv2.GaussianBlur(r, (0, 0), .7)[s]; return r
# ---- S5-3: his eye patches 35 % toward his skin, the fine crease stays
def patches(p, amount=.35):
    v = V((200, 510), 622/180.); m = np.zeros(p.shape[:2], np.float32)
    for P in ([(88, 338), (120, 352), (180, 374), (228, 378), (274, 366), (294, 356), (286, 392), (240, 424), (200, 432), (150, 420), (110, 388)], [(434, 362), (470, 378), (512, 380), (552, 368), (556, 392), (520, 428), (490, 434), (456, 414)]): cv2.fillPoly(m, [np.int32(np.round(v(P)))], 1)
    sk = np.median(p[int(510+480/3.456):int(510+520/3.456), int(200+150/3.456):int(200+230/3.456)].reshape(-1, 3), 0); lum = p.mean(2); soft = np.clip((lum-88)/22, 0, 1)*np.clip((p[..., 0]-p[..., 2]-25)/20, 0, 1)*(p[..., 1] < sk[1]+8); a = cv2.GaussianBlur(m, (0, 0), 1.0)*soft*amount; return p*(1-a[..., None])+sk*a[..., None]
# ---- S5-3-07 to 11: a clear, closed smile; lower lids pushed up; eyes stay on the bat
def smile(p):
    v = V((620, 460), 622/140.); q = wipe(p, v([(236, 474), (370, 474), (370, 512), (236, 512)])); sk = lambda x, y: np.median(p[int(460+y/4.443)-2:int(460+y/4.443)+3, int(620+x/4.443)-2:int(620+x/4.443)+3].reshape(-1, 3), 0); INK = (24, 15, 15); s1, s2 = sk(520, 325), sk(196, 315)
    def f(c, g):
        cv2.fillPoly(c, [g(np.vstack([T.spline(np.float32(v([(409, 283), (440, 270), (490, 257), (545, 250), (603, 250)]))), v([(612, 262), (608, 306), (420, 312), (404, 300)])]))], s1.tolist(), cv2.LINE_AA)
        cv2.fillPoly(c, [g(np.vstack([T.spline(np.float32(v([(157, 270), (180, 262), (205, 261), (231, 266)]))), v([(236, 292), (226, 304), (160, 305), (152, 290)])]))], s2.tolist(), cv2.LINE_AA)
        pen(c, g, v([(411, 283), (440, 270), (490, 257), (545, 250), (601, 250)]), 1.5, INK, (.6, .5)); pen(c, g, v([(158, 270), (180, 262), (205, 261), (230, 266)]), 1.4, INK, (.6, .5))
        pen(c, g, v([(470, 283), (520, 274), (572, 274)]), .8, (150, 92, 66)); pen(c, g, v([(172, 281), (192, 278), (212, 280)]), .7, (150, 92, 66))
        pen(c, g, v([(216, 462), (232, 484), (262, 505), (302, 513), (342, 504), (376, 480), (392, 455)]), 2.1, INK, (.5, .5)); pen(c, g, v([(384, 449), (393, 453), (399, 462)]), 1.1, INK)
    q2 = ed(q, (640, 480, 765, 585), f); return wipe(q2, v([(158, 288), (232, 286), (232, 306), (156, 310)]))
# ---- C10: a nail on his left thumb (S5-1a, 1b)
def nail(p, a1):
    f = (lambda P: (np.float32(P)-T.T)/T.K) if a1 else np.float32; Pn = f(T.Q([(84, 256), (56, 262), (38, 280), (36, 304), (50, 320), (78, 322)])); x0, y0 = np.int32(Pn.min(0))-6; x1, y1 = np.int32(Pn.max(0))+7
    return ed(p, (x0, y0, x1, y1), lambda c, g: pen(c, g, Pn, .9 if a1 else 1.2, (150, 88, 62)))
# ---- S5-3-05, 05s: clean lower edge of her fist on the handle; S5-3-04b, 04bs: her sleeve's edge beside the plait
def fist(p):
    v = V((470, 740), 470/210.); nv = np.median(p[int(740+305/2.238):int(740+318/2.238), int(470+150/2.238):int(470+190/2.238)].reshape(-1, 3), 0); E = [(97, 262), (112, 271), (135, 273), (165, 267), (200, 273), (228, 281), (256, 283), (290, 291)]
    def f(c, g):
        cv2.fillPoly(c, [g(np.vstack([T.spline(np.float32(v([(135, 273), (165, 267), (200, 273), (250, 283)]))), v([(248, 293), (133, 291)])]))], nv.tolist(), cv2.LINE_AA); pen(c, g, v(E), 2.2, (18, 12, 14), (.7, .7))
    return ed(p, (505, 850, 610, 880), f)
def sleeve(p): return ed(p, (870, 785, 892, 868), lambda c, g: pen(c, g, [(878, 792), (880, 812), (881.5, 832), (881, 860)], 2.0, (22, 15, 16)))
