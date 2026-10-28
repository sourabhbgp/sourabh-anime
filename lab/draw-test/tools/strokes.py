"""Shared stroke helpers: curves, resampling, tapered width, interpolation."""
import numpy as np

def catmull(points, n=80, closed=False):
    P = np.asarray(points, float)
    if closed:
        P = np.vstack([P[-1], P, P[0], P[1]])
    else:
        P = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]])
    out = []
    segs = len(P) - 3
    per = max(2, n // segs)
    for i in range(segs):
        p0, p1, p2, p3 = P[i:i + 4]
        for t in np.linspace(0, 1, per, endpoint=False):
            t2, t3 = t * t, t * t * t
            out.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t2 + (-p0 + 3 * p1 - 3 * p2 + p3) * t3))
    if not closed:
        out.append(P[-2])
    return resample(np.array(out), n, closed)

def quad(a, c, b, n=12):
    t = np.linspace(0, 1, n)[:, None]
    a, c, b = map(np.asarray, (a, c, b))
    return (1 - t) ** 2 * a + 2 * (1 - t) * t * c + t * t * b

def spiky(tips, bow, center, n=200, closed=True):
    """Hair-style outline: concave arcs between tip points (bow>0 pulls arc toward center)."""
    tips = [np.asarray(t, float) for t in tips]
    center = np.asarray(center, float)
    pts = []
    m = len(tips) if closed else len(tips) - 1
    for i in range(m):
        a, b = tips[i], tips[(i + 1) % len(tips)]
        mid = (a + b) / 2
        d = center - mid
        d = d / (np.linalg.norm(d) + 1e-9)
        bw = bow[i] if hasattr(bow, "__len__") else bow
        seg = quad(a, mid + d * bw, b, 16)
        pts.extend(seg[:-1])
    if not closed:
        pts.append(tips[-1])
    return resample(np.array(pts), n, closed)

def ellipse(c, rx, ry, n=48, rot=0.0):
    t = np.linspace(0, 2 * np.pi, n, endpoint=False)
    x, y = rx * np.cos(t), ry * np.sin(t)
    cr, sr = np.cos(rot), np.sin(rot)
    return np.stack([c[0] + x * cr - y * sr, c[1] + x * sr + y * cr], 1)

def resample(P, n, closed=False):
    P = np.asarray(P, float)
    Q = np.vstack([P, P[:1]]) if closed else P
    d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]
    if d[-1] == 0:
        return np.repeat(P[:1], n, 0)
    s = np.linspace(0, d[-1], n, endpoint=not closed)
    return np.stack([np.interp(s, d, Q[:, 0]), np.interp(s, d, Q[:, 1])], 1)

def taper(n, rmax, rmin=0.3, power=0.7, bias=0.5):
    t = np.linspace(0, 1, n)
    # bias moves the thickest point along the stroke (ink-pen feel)
    tt = np.where(t < bias, 0.5 * t / bias, 0.5 + 0.5 * (t - bias) / (1 - bias))
    return rmin + (rmax - rmin) * np.sin(np.pi * tt) ** power

def S(pts, r, color, kind="line", layer="line", cyclic=None, tag=""):
    pts = np.asarray(pts, float)
    r = np.broadcast_to(np.asarray(r, float), (len(pts),)).copy()
    return {"pts": pts, "r": r, "color": list(color), "kind": kind, "layer": layer,
            "cyclic": (kind == "fill") if cyclic is None else cyclic, "tag": tag}

def lerp_drawing(A, B, t):
    out = []
    for a, b in zip(A, B):
        assert len(a["pts"]) == len(b["pts"]), (a["tag"], len(a["pts"]), len(b["pts"]))
        s = dict(a)
        s["pts"] = a["pts"] * (1 - t) + b["pts"] * t
        s["r"] = a["r"] * (1 - t) + b["r"] * t
        out.append(s)
    return out

def to_json(drawing):
    return [{"pts": np.round(s["pts"], 2).tolist(), "r": np.round(s["r"], 3).tolist(), "color": s["color"],
             "kind": s["kind"], "layer": s["layer"], "cyclic": bool(s["cyclic"])} for s in drawing]
