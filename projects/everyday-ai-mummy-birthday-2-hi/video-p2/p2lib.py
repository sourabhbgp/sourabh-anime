# Shared helpers for the part 2 silent scenes (S2, S3): panel fit, panel px -> frame px, a quad homography for
# overlays drawn onto the art (box labels), glow gradients, base CSS. Plain python3 (no numpy), so make_s2.py and
# make_s3.py run like S1's make_s1.py. S1 does not use this file.

FW, FH = 1080, 1920

def fit(h, w=1440):
    """object-fit: cover of a w x h panel into 1080 x 1920: (scale, x crop, y crop)"""
    s = max(FW / w, FH / h)
    return s, (w * s - FW) / 2, (h * s - FH) / 2

def to_frame(h, x, y):
    s, ox, oy = fit(h)
    return x * s - ox, y * s - oy

def ell(h, cx, cy, rx, ry):
    """panel px ellipse -> frame px ellipse"""
    s, ox, oy = fit(h)
    return cx * s - ox, cy * s - oy, rx * s, ry * s

def glow(h, spots):
    """spots: list of (cx, cy, rx, ry, rgb, alpha, ring) in panel px. ring=True leaves the middle dark (light leaking
    round the edges of something lying face down). Returns a CSS background for a screen-blend layer."""
    out = []
    for cx, cy, rx, ry, rgb, a, ring in spots:
        X, Y, RX, RY = ell(h, cx, cy, rx, ry)
        c = f"rgba({rgb},"
        if ring:
            out.append(f"radial-gradient(ellipse {RX:.0f}px {RY:.0f}px at {X:.0f}px {Y:.0f}px, {c}0) 0%, {c}0) 50%, {c}{a}) 66%, {c}{a * .45:.3f}) 80%, {c}0) 100%)")
        else:
            out.append(f"radial-gradient(ellipse {RX:.0f}px {RY:.0f}px at {X:.0f}px {Y:.0f}px, {c}{a}) 0%, {c}{a * .45:.3f}) 40%, {c}{a * .12:.3f}) 72%, {c}0) 100%)")
    return ", ".join(out)

def _solve(A, b):
    n = len(b); M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(M[r][c])); M[c], M[p] = M[p], M[c]
        for r in range(n):
            if r != c:
                f = M[r][c] / M[c][c]
                M[r] = [M[r][k] - f * M[c][k] for k in range(n + 1)]
    return [M[i][n] / M[i][i] for i in range(n)]

def matrix3d(w, h, quad):
    """CSS matrix3d that maps a w x h element (transform-origin 0 0) onto quad = [TL, TR, BR, BL] in frame px."""
    src = [(0, 0), (w, 0), (w, h), (0, h)]
    A, b = [], []
    for (x, y), (X, Y) in zip(src, quad):
        A.append([x, y, 1, 0, 0, 0, -x * X, -y * X]); b.append(X)
        A.append([0, 0, 0, x, y, 1, -x * Y, -y * Y]); b.append(Y)
    a, bb, c, d, e, f, g, hh = _solve(A, b)
    # X = (a x + bb y + c) / (g x + hh y + 1); Y = (d x + e y + f) / (...): CSS matrix3d is column-major
    v = [a, d, 0, g, bb, e, 0, hh, 0, 0, 1, 0, c, f, 0, 1]
    return "matrix3d(" + ",".join(f"{n:.9g}" for n in v) + ")"

def quad_frame(h, quad):
    return [to_frame(h, x, y) for x, y in quad]

# Gaegu 700 metrics, measured with PIL at 100 px: advance width per word, cap height ratio
GAEGU_W = {"Neha": 2.038, "Sourabh": 3.222}
GAEGU_CAP = 0.61

BASE_CSS = '''@font-face { font-family: "Baloo 2"; font-weight: 800; src: url("assets/fonts/baloo2-latin-800.woff2") format("woff2"); }
@font-face { font-family: "Gaegu"; font-weight: 700; src: url("assets/fonts/gaegu-700.ttf") format("truetype"); }
.stage { position: absolute; inset: 0; overflow: hidden; background: #05060C; }
.shot { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; overflow: hidden; }
.kb { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }
.kb img.panel { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; display: block; }
.glow { position: absolute; inset: 0; mix-blend-mode: screen; }
.cool { position: absolute; inset: 0; background: #6E7FB8; mix-blend-mode: multiply; }
.vig { position: absolute; inset: 0; background: radial-gradient(ellipse 760px 1150px at 50% 52%, rgba(6,8,20,0) 58%, rgba(6,8,20,.42) 100%); }
.dark { position: absolute; inset: 0; background: #000; }
.hdsp { position: absolute; left: 0; top: 0; transform-origin: 0 0; }
.mwrap { position: absolute; inset: 0; -webkit-mask-size: 100% 100%; mask-size: 100% 100%; }
.mfill { position: absolute; inset: 0; background: radial-gradient(ellipse 60% 55% at 50% 45%, #B4CBF0 0%, #9DB8E8 55%, #8AA6DA 100%); }
.mnoise { position: absolute; inset: 0; opacity: .07; mix-blend-mode: overlay;
  background: url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='240' height='240'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' seed='7'/></filter><rect width='240' height='240' filter='url(%23n)'/></svg>"); }
.moff { position: absolute; inset: 0; background: #05070C; }
.lbl { position: absolute; left: 0; top: 0; transform-origin: 0 0; mix-blend-mode: multiply; display: flex; align-items: center;
  justify-content: center; font-family: "Gaegu", sans-serif; font-weight: 700; color: #23367A; white-space: nowrap; }
.stamp { position: absolute; left: 80px; font-family: "Baloo 2", sans-serif; font-weight: 800; font-size: 64px; line-height: 72px;
  color: #FFC46B; background: rgba(20,14,30,.55); border-radius: 22px; padding: 14px 24px 8px; text-shadow: 0 3px 14px rgba(0,0,0,.5); }'''

LABEL_BOX = (600, 200)   # label element units (mapped onto the slip quad)

def label_html(sid, key, word, quad_px, fs):
    w, h = LABEL_BOX
    return (f'<div class="lbl" id="{sid}-{key}" style="width:{w}px;height:{h}px;font-size:{fs:.1f}px;opacity:.92;'
            f'transform:{matrix3d(w, h, quad_px)}">{word}</div>')

def label_size(slips_frame, words):
    """One font size for all words (same hand, same pen): the longest word fills 75 percent of its slip, raised if
    the cap height would land under 46 frame px, but never so far that the longest word passes 88 percent of its slip
    (a word hanging off the paper reads as a sticker). Returns (font size in label units, report lines)."""
    w, h = LABEL_BOX
    fs = min(0.75 * w / GAEGU_W[wd] for wd in words)
    notes = []
    for wd, q in zip(words, slips_frame):
        qw = ((q[1][0] - q[0][0]) ** 2 + (q[1][1] - q[0][1]) ** 2) ** .5
        cap = fs * GAEGU_CAP * qw / w
        if cap < 46:
            need = 46 / (GAEGU_CAP * qw / w)
            notes.append(f"{wd}: slip {qw:.0f} px wide gives cap {cap:.0f} px < 46; font raised to {need:.0f} units")
            fs = max(fs, need)
    fmax = min(0.88 * w / GAEGU_W[wd] for wd in words)   # never past the slip: the longest word at most 88 percent wide
    if fs > fmax:
        notes.append(f"cap floor would overflow the slip: font held at {fmax:.0f} units (longest word 88% of its slip)")
        fs = fmax
    for wd, q in zip(words, slips_frame):
        qw = ((q[1][0] - q[0][0]) ** 2 + (q[1][1] - q[0][1]) ** 2) ** .5
        notes.append(f"{wd}: fills {fs * GAEGU_W[wd] / w * 100:.0f}% of its slip, cap {fs * GAEGU_CAP * qw / w:.0f} frame px")
    return fs, notes
