"""thumb.py: his left thumb on the book, one smooth shape, drawn in S5-1b pixels and mapped back into S5-1a (1.45 x)."""
import numpy as np, cv2
O = np.float32([230, 890]); Q = lambda P: np.float32(P)/4+O
TOP = Q([(236, 193), (205, 203), (165, 213), (120, 222), (75, 232), (38, 250), (18, 280), (20, 315), (42, 340), (78, 350), (112, 347), (134, 338)])
CLOSE = Q([(150, 325), (176, 280), (205, 235), (232, 200)]); PATCH = Q([(236, 186), (160, 190), (60, 222), (6, 250), (4, 330), (40, 362), (124, 372), (146, 330), (232, 200)])
K, T = 1.45, np.float32([.31*941-1.45*339, .30*1672-1.45*468+1])
def spline(P, n=14):
    P = np.vstack([2*P[0]-P[1], P, 2*P[-1]-P[-2]]); o = []
    for i in range(1, len(P)-2):
        for t in np.linspace(0, 1, n, endpoint=False): a, b, c, d = P[i-1:i+3]; o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return np.float32(o+[P[-2]])
def draw(img, clean, to1a=False):
    """clean = the picture without any thumb (what lies under it)"""
    f = (lambda P: (P-T)/K) if to1a else (lambda P: P); w = 3.0/(K if to1a else 1)**.7; z = 8; pts = f(spline(TOP)); x0, y0 = np.int32(np.floor(pts.min(0)))-14; x1, y1 = np.int32(np.ceil(np.vstack([pts, f(CLOSE)]).max(0)))+14
    pm = np.zeros(img.shape[:2], np.float32); cv2.fillPoly(pm, [np.int32(np.round(f(PATCH)))], 1); pm = cv2.GaussianBlur(pm, (0, 0), .6)[..., None]; img = img*(1-pm)+clean*pm
    r = cv2.resize(img[y0:y1, x0:x1], None, fx=z, fy=z, interpolation=cv2.INTER_CUBIC); g = lambda P: np.int32(np.round((P-[x0, y0])*z)); sx, sy = np.int32(f(Q([(560, 230)]))[0]); sk = np.median(clean[sy-4:sy+4, sx-6:sx+6].reshape(-1, 3), 0); ink = (20, 14, 14)
    cv2.fillPoly(r, [g(np.vstack([pts, f(CLOSE)]))], sk.tolist(), cv2.LINE_AA); sh = f(spline(Q([(132, 338), (100, 345), (62, 342), (40, 328), (70, 330), (110, 322), (150, 300), (168, 290)]))); cv2.fillPoly(r, [g(sh)], (sk*[.9, .8, .74]).tolist(), cv2.LINE_AA)
    cv2.polylines(r, [g(pts)], False, ink, int(round(w*z)), cv2.LINE_AA); cv2.polylines(r, [g(f(Q([(238, 192), (205, 240), (172, 292), (140, 350), (126, 372)])))], False, ink, int(round(w*z)), cv2.LINE_AA)
    out = img.copy(); s = cv2.resize(r, (x1-x0, y1-y0), interpolation=cv2.INTER_AREA); m = np.zeros((y1-y0, x1-x0), np.uint8); q = lambda P: np.int32(np.round(P-[x0, y0])); cv2.fillPoly(m, [q(np.vstack([pts, f(CLOSE)]))], 1); cv2.polylines(m, [q(np.vstack([pts, f(CLOSE)]))], True, 1, 5); out[y0:y1, x0:x1] = np.where(m[..., None] > 0, s, out[y0:y1, x0:x1]); return out
