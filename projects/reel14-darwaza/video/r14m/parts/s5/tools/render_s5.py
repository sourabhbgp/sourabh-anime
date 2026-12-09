#!/usr/bin/env python3
"""r14m package s5: scene 5 office shots (r14l frames [1138, 1231) wide, [1231, 1364) close), rebuilt on locked plates.

The r14l chain (video/r14/render_r14l.py) renders everything (camera push, snow on the glass, cuts); only the office
plates change (R9.plate5 for "s5-2" and "s5-3"):
  close: ONE plate (S5-03b) for the whole shot. Layers (art/r14m-s5/layers, Codex in-place edits registered to it):
         arm A1 cheek / A2 chest / A3 low (thumb on the screen) on twos (replaces the 03b > 03i > 03c dissolves, M6);
         eyes F-half / F-blink / F-glance / F-down; mouth: closed = plate, mid = F-mid, open = S5-03a's mouth, charted
         per frame on stems-r14k-voice.wav (CHART); colleague: watch taps (K-tap), turn (K-turn), walk away (K-walk1/2
         sliding right over K-empty's glass, only where the man was).
  wide:  the chain's plate (S5-02b, the walk-in w1..w3, S5-02c) + W-half / W-blink / W-glance at the knock, W-mouse,
         the colleague's knocks (W-knock on the two knock sounds) and watch taps (W-tap).
  both:  monitor light on him (slow content changes, eased), then the per-channel match grade to r14l (step 0: the
         chain renders the office about 3.6 levels brighter than r14l's frames; this affine brings it to codec level).
Usage (repo root): .venv-parler/bin/python projects/reel14-darwaza/video/r14m/parts/s5/tools/render_s5.py <outdir> <a> <b>
       renders r14l frames [a, b) as f<r14l>.png   [--plain: the chain unchanged + match grade, for step 0]
"""
import importlib.util
import json
import sys
from pathlib import Path

import cv2
import numpy as np
import scipy.ndimage as nd
from PIL import Image

HERE = Path(__file__).resolve().parent
PRJ = HERE.parents[4]
R14 = PRJ / "video/r14"
LAY = PRJ / "art/r14m-s5/layers"
args = sys.argv[1:]
outdir, A, B = Path(args[0]), int(args[1]), int(args[2])
PLAIN = "--plain" in args
OFF = 479                                          # r14l frame + 479 = the chain's (r14f) frame, office range
sys.argv = [sys.argv[0], str(outdir), "0", "0"]
spec = importlib.util.spec_from_file_location("render_r14l", R14 / "render_r14l.py")
L = importlib.util.module_from_spec(spec)
spec.loader.exec_module(L)
R8, R13 = L.R8, L.R13
R9 = R13.R9
CUR = [0]                                          # r14l frame being rendered

# ---------------- match grade (step 0 fit, r14l = a * chain + b per channel) ----------------
GRADE = {"wide": [(0.9957, -4.0509), (0.9976, -3.1959), (0.9887, -2.4967)],
         "close": [(0.9933, -3.7324), (1.0009, -3.1725), (0.9896, -2.3575)]}
WIDE, CLOSE = (1138, 1231), (1231, 1364)


def shot_of(f):
    return "wide" if WIDE[0] <= f < WIDE[1] else "close" if CLOSE[0] <= f < CLOSE[1] else None


# ---------------- layers ----------------
META = json.load(open(LAY / "layers.json"))
_LC = {}


def layer(i):
    if i not in _LC:
        a = np.asarray(Image.open(LAY / f"{i}.png").convert("RGBA"), np.float32)
        m = META[i]
        _LC[i] = (a[..., :3], a[..., 3:] / 255.0, m["x"], m["y"])
    return _LC[i]


def paste(p, rgb, al, x, y, dx=0):
    h, w = al.shape[:2]
    if dx:
        M = np.float32([[1, 0, dx], [0, 1, 0]])
        rgb = cv2.warpAffine(rgb, M, (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        al = cv2.warpAffine(al[..., 0], M, (w, h), flags=cv2.INTER_LINEAR, borderValue=0)[..., None]
    sub = p[y:y + h, x:x + w]
    p[y:y + h, x:x + w] = sub * (1 - al) + rgb * al
    return p


def lay(p, i, dx=0):
    rgb, al, x, y = layer(i)
    return paste(p, rgb, al, x, y, dx)


_X = {}


def mouth_open():
    """S5-03a's open mouth (same drawing as 03b outside the mouth and chin): its own changed pixels only"""
    if "O" not in _X:
        a, b = R8.load("S5-03a"), R8.load("S5-03b")
        x0, y0, x1, y1 = 380, 900, 680, 1120
        d = cv2.GaussianBlur(np.abs(a - b)[y0:y1, x0:x1].mean(2), (0, 0), 1.5) > 8
        d = nd.binary_dilation(nd.binary_closing(d, iterations=3), iterations=5)
        al = cv2.GaussianBlur(d.astype(np.float32), (0, 0), 2.5)[..., None]
        _X["O"] = (a[y0:y1, x0:x1].copy(), al, x0, y0)
    return _X["O"]


def colleague_parts():
    """K-empty only where a man stands in any drawing; the man alone (vs K-empty) for the turn and the walk"""
    if "K" not in _X:
        e_rgb, _, x, y = layer("K-empty")
        p = R8.load("S5-03b")[y:y + e_rgb.shape[0], x:x + e_rgb.shape[1]]

        def man(src):
            d = cv2.GaussianBlur(np.abs(src - e_rgb).mean(2), (0, 0), 2.5) > 14
            d = nd.binary_opening(d, iterations=3)
            lab, n = nd.label(d)
            if n:
                sz = nd.sum(d, lab, range(1, n + 1))
                d = lab == 1 + int(np.argmax(sz))
            return nd.binary_fill_holes(nd.binary_closing(d, iterations=6))

        men = {"plate": man(p)}
        for k in ("K-turn", "K-walk1", "K-walk2"):
            men[k] = man(layer(k)[0])
        allm = men["plate"] | men["K-turn"] | men["K-walk1"] | men["K-walk2"]
        bg = cv2.GaussianBlur(nd.binary_dilation(allm, iterations=14).astype(np.float32), (0, 0), 6)[..., None]
        cut = {k: cv2.GaussianBlur(nd.binary_dilation(men[k], iterations=2).astype(np.float32), (0, 0), 1.6)[..., None]
               for k in ("K-turn", "K-walk1", "K-walk2")}
        _X["K"] = (e_rgb, bg, cut, x, y)
    return _X["K"]


# ---------------- schedules (r14l frames) ----------------
def runs(*spans):
    d = {}
    for a, b, v in spans:
        for f in range(a, b + 1):
            d[f] = v
    return d


# his line "Dekhta hoon, Mummy... meeting shuru ho rahi hai, kal karta hoon." charted on stems-r14k-voice.wav
# (energy + spectral shape per half frame): C closed (m, pauses, hum), M mid (e, ee, oo, o, n, sh), O open (a, ai)
CHART = runs((1236, 1244, "C"), (1245, 1249, "M"), (1250, 1250, "C"), (1251, 1251, "M"), (1252, 1254, "O"),
             (1255, 1261, "M"), (1262, 1269, "C"), (1270, 1271, "M"), (1272, 1273, "C"), (1274, 1278, "M"),
             (1279, 1286, "C"), (1287, 1295, "M"), (1296, 1296, "C"), (1297, 1301, "M"),
             (1302, 1302, "C"), (1303, 1308, "M"), (1309, 1309, "C"), (1310, 1310, "M"), (1311, 1311, "O"), (1312, 1312, "M"), (1313, 1314, "O"),
             (1315, 1318, "M"), (1319, 1320, "O"), (1321, 1321, "M"), (1322, 1329, "C"), (1330, 1330, "M"),
             (1331, 1333, "O"), (1334, 1336, "M"), (1337, 1338, "O"), (1339, 1340, "M"), (1341, 1342, "O"),
             (1343, 1347, "M"), (1348, 1363, "C"))
EYES_C = runs((1263, 1263, "F-half"), (1264, 1265, "F-blink"), (1266, 1266, "F-half"),
              (1282, 1300, "F-glance"), (1301, 1301, "F-half"), (1302, 1302, "F-blink"), (1303, 1303, "F-half"),
              (1347, 1348, "F-half"), (1349, 1363, "F-down"))
ARM_C = runs((1346, 1347, "A1-cheek"), (1348, 1349, "A2-chest"), (1350, 1363, "A3-low"))
TAP_C = runs((1236, 1237, "K-tap"), (1240, 1241, "K-tap"), (1288, 1289, "K-tap"), (1292, 1293, "K-tap"),
             (1316, 1317, "K-tap"), (1320, 1321, "K-tap"))
WALK0 = 1339
COLL_C = runs((1334, 1338, "K-turn"), (1339, 1346, "K-walk1"), (1347, 1354, "K-walk2"), (1355, 1362, "K-walk1"),
              (1363, 1363, "K-walk2"))
EYES_W = runs((1158, 1158, "W-half"), (1159, 1160, "W-blink"), (1161, 1161, "W-half"),
              (1213, 1222, "W-glance"), (1223, 1223, "W-half"), (1224, 1225, "W-blink"), (1226, 1226, "W-half"))
COLL_W = runs((1210, 1211, "W-knock"), (1215, 1216, "W-knock"), (1219, 1220, "W-tap"), (1223, 1224, "W-tap"),
              (1227, 1228, "W-tap"))
MOUSE_W = 1184
# monitor light: (frame, level) steps eased over 6 frames (content on his screen changing)
LIGHT = {"wide": [(1138, 0.0), (1170, 1.0), (1196, -0.5), (1219, 0.6)],
         "close": [(1231, 0.0), (1252, 1.0), (1290, -0.6), (1318, 0.4), (1341, -1.0)]}
LAMP = 0.045


def light_level(shot, f):
    st = LIGHT[shot]
    v = st[0][1]
    for (fa, va), (fb, vb) in zip(st, st[1:]):
        u = min(1.0, max(0.0, (f - (fb - 6)) / 6.0))
        v += (vb - va) * u * u * (3 - 2 * u)
    return v


def lightmask(shot, shape):
    k = "lm-" + shot
    if k not in _X:
        h, w = shape[:2]
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        if shot == "close":          # monitor off frame left: his face, hair edge, chest, from the left
            m = np.exp(-(((xx - 420) / 520) ** 2 + ((yy - 1150) / 900) ** 2)) * np.clip(1.15 - xx / 1300, 0, 1)
        else:                        # monitor at the left edge: his face, hand and shirt front
            m = np.exp(-(((xx - 520) / 420) ** 2 + ((yy - 1200) / 800) ** 2)) * np.clip(1.2 - xx / 1100, 0, 1)
        _X[k] = (m / m.max()).astype(np.float32)[..., None]
    return _X[k]


def screen_light(p, shot, f):
    v = light_level(shot, f)
    if abs(v) < 1e-4:
        return p
    m = lightmask(shot, p.shape) * (LAMP * v)
    tint = np.array([0.85, 0.95, 1.15], np.float32)
    return p * (1 + m * tint)


# ---------------- the plates ----------------
_plate5 = R9.plate5


def plate_close(f):
    p = R8.load("S5-03b").copy()
    c = COLL_C.get(f)
    if c:
        e_rgb, bg, cut, x, y = colleague_parts()
        p = paste(p, e_rgb, bg, x, y)
        dx = 2.2 * (f - WALK0) if f >= WALK0 else 0
        p = paste(p, layer(c)[0], cut[c], x, y, dx)
    elif TAP_C.get(f):
        p = lay(p, "K-tap")
    a = ARM_C.get(f)
    if a:
        p = lay(p, a)
    m = CHART.get(f, "C")
    e = EYES_C.get(f)
    if e != "F-down":
        if m == "M":
            p = lay(p, "F-mid")
        elif m == "O":
            p = paste(p, *mouth_open())
    if e:
        p = lay(p, e)
    return screen_light(p, "close", f)


def plate_wide(f, k):
    p = _plate5("s5-2", k).copy()
    if f >= 1210:                                  # S5-02c on screen (the colleague at the glass)
        c = COLL_W.get(f)
        if c:
            p = lay(p, c)
    if f >= MOUSE_W:
        p = lay(p, "W-mouse")
    e = EYES_W.get(f)
    if e:
        p = lay(p, e)
    return screen_light(p, "wide", f)


def plate5_s5(name, k):
    f = CUR[0]
    if not PLAIN and name == "s5-3" and CLOSE[0] <= f < CLOSE[1]:
        return plate_close(f)
    if not PLAIN and name == "s5-2" and WIDE[0] <= f < WIDE[1]:
        return plate_wide(f, k)
    return _plate5(name, k)


R9.plate5 = plate5_s5


def grade(img, shot):
    a = np.asarray(img, np.float32)
    g = GRADE[shot]
    o = np.stack([a[..., c] * g[c][0] + g[c][1] for c in range(3)], -1)
    return Image.fromarray(np.clip(o + 0.5, 0, 255).astype(np.uint8))


if __name__ == "__main__":
    outdir.mkdir(parents=True, exist_ok=True)
    for f in range(A, B):
        sh = shot_of(f)
        assert sh, f"{f} is outside the office shots"
        CUR[0] = f
        fr = f + OFF
        L.R14F.R14E.BR.clear()
        L.R14F.R14E.CUR[0] = L.R14F.R14E.R14D.CUR13[0] = fr
        grade(R13.out(fr), sh).save(outdir / f"f{f:04d}.png")
    print("rendered r14l", A, B, "->", outdir, "(plain)" if PLAIN else "(s5 office)")
