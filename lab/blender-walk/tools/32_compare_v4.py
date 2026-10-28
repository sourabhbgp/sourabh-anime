"""side_v4 compare sheet (layout of learning/side-walk-legs/diagnosis_sheet.png sections C and D):
C = our 24 cycle frames (video 25..48, near heel strike at cycle frame 1) with v4 near/far knee, thigh, toe and the
spec under it (red = knee more than 15 deg off spec); D = near knee, near thigh, near toe/heel height, hip: v3, v4, spec.
Run: ~/Desktop/blender-experiments/.venv/bin/python tools/32_compare_v4.py  -> render/side_v4_compare.png"""
import json, math
from PIL import Image, ImageDraw, ImageFont
SPECF = "/Users/sourabh/Desktop/blender-experiments/learning/side-walk-legs/spec_numbers.json"
LEGLEN = 634.0
X_C, Y_F = 860, 950


def ang(a, b):
    return math.degrees(math.atan2(b[0] - a[0], a[1] - b[1]))


def numbers(plan):
    p = json.load(open(plan)); LEG = p["leg"]; out = []
    for fr in p["frames"][24:48]:
        row = {}
        for s in ("near", "far"):
            d = fr[s]; hip = [fr["hip"][0] + LEG[s]["hip_off"][0], fr["hip"][1] + LEG[s]["hip_off"][1]]
            fl = LEG[s]["floor"]
            row[s] = dict(phase=d["phase"], thigh=ang(hip, d["knee"]), knee=d["knee_flex"],
                          heel=100 * (d["heel"][1] - fl) / LEGLEN, toe=100 * (d["toe"][1] - fl) / LEGLEN)
        row["hip"] = fr["hip"][1] - 52.0
        out.append(row)
    return out


v3 = numbers("parts2/plan.json"); v4 = numbers("parts4/plan.json")
sp = json.load(open(SPECF))["rows"]
SK = [r["kn"] for r in sp]; STH = [r["th"] for r in sp]
STOE = [100 * max(r["toe"], 0) / LEGLEN for r in sp]; SHEEL = [100 * max(r["heel"], 0) / LEGLEN for r in sp]
SHIP = [r["hip"] for r in sp]
try:
    F = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 20); FS = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 16)
except Exception:
    F = FS = None
W = 2400; cw, ch = 400, 231
grid = Image.new("RGB", (W, 4 * (ch + 62) + 50), "white"); d = ImageDraw.Draw(grid)
d.text((10, 8), "C. side_v4, one cycle (near strikes at 1, far at 13). N/F = near/far: phase, knee, thigh, toe; green = spec; red = knee off spec by > 15", fill="black", font=F)
key = {1: "CONTACT", 4: "down", 7: "passing", 10: "up", 13: "CONTACT", 16: "down", 19: "passing", 22: "up"}
for i in range(24):
    im = Image.open(f"render/side_v4/comp/c_{i + 25:04d}.png").crop((X_C - 260, Y_F - 270, X_C + 260, Y_F + 30)).resize((cw, ch))
    x = (i % 6) * cw; y = 45 + (i // 6) * (ch + 62)
    grid.paste(im, (x, y)); d.rectangle([x, y, x + cw - 1, y + ch - 1], outline="grey")
    d.text((x + 6, y + 4), "f%d %s" % (i + 1, key.get(i + 1, "")), fill="red", font=F)
    n, f_ = v4[i]["near"], v4[i]["far"]; jn, jf = i, (i + 12) % 24
    cn = "red" if abs(n["knee"] - SK[jn]) > 15 else "black"; cf = "red" if abs(f_["knee"] - SK[jf]) > 15 else "black"
    d.text((x + 6, y + ch + 4), "N %s k%.0f th%.0f toe%.0f%%" % (n["phase"], n["knee"], n["thigh"], n["toe"]), fill=cn, font=FS)
    d.text((x + 6, y + ch + 22), "F %s k%.0f th%.0f toe%.0f%%" % (f_["phase"], f_["knee"], f_["thigh"], f_["toe"]), fill=cf, font=FS)
    d.text((x + 6, y + ch + 40), "spec N k%.0f th%.0f | F k%.0f th%.0f" % (SK[jn], STH[jn], SK[jf], STH[jf]), fill=(0, 110, 0), font=FS)


def chart(title, series, ymin, ymax, w=780, h=330):
    im = Image.new("RGB", (w, h), "white"); d = ImageDraw.Draw(im)
    L, R, T, B = 50, 15, 34, 30
    d.text((8, 6), title, fill="black", font=FS); d.rectangle([L, T, w - R, h - B], outline="grey")
    X = lambda k: L + (w - L - R) * k / 23
    Y = lambda v: h - B - (h - B - T) * (v - ymin) / (ymax - ymin)
    for k in (0, 3, 6, 9, 12, 15, 18, 21):
        d.line([X(k), T, X(k), h - B], fill=(225, 225, 225)); d.text((X(k) - 6, h - B + 4), str(k + 1), fill="black", font=FS)
    for v in range(int(ymin), int(ymax) + 1, int((ymax - ymin) / 5) or 1):
        d.text((4, Y(v) - 8), str(v), fill="grey", font=FS)
    lx = L + 10
    for name, vals, col in series:
        d.line([(X(k), Y(v)) for k, v in enumerate(vals)], fill=col, width=3)
        d.text((lx, T + 4), name, fill=col, font=FS); lx += 120
    return im


G3, G4, GS = (170, 170, 170), (200, 30, 30), (0, 130, 0)
nk = lambda o: [r["near"]["knee"] for r in o]; nt = lambda o: [r["near"]["thigh"] for r in o]
c1 = chart("Near knee flex (deg)", [("v3", nk(v3), G3), ("v4", nk(v4), G4), ("spec", SK, GS)], 0, 80)
c2 = chart("Near thigh (deg, + forward)", [("v3", nt(v3), G3), ("v4", nt(v4), G4), ("spec", STH, GS)], -30, 45)
c3 = chart("Near toe / heel height (% leg)", [("v3 toe", [r["near"]["toe"] for r in v3], G3), ("v4 toe", [r["near"]["toe"] for r in v4], G4),
                                              ("spec toe", STOE, GS), ("v4 heel", [r["near"]["heel"] for r in v4], (230, 140, 40)),
                                              ("spec heel", SHEEL, (40, 90, 220))], 0, 35)
c4 = chart("Hip above floor (src px)", [("v3", [r["hip"] for r in v3], G3), ("v4", [r["hip"] for r in v4], G4), ("spec", SHIP, GS)], 580, 660)
cr = Image.new("RGB", (W, 2 * 330 + 60), "white"); d = ImageDraw.Draw(cr)
d.text((10, 8), "D. v3 (grey) vs v4 (red) vs LEG_SPEC (green), frame 1 = near heel strike", fill="black", font=F)
cr.paste(c1, (10, 45)); cr.paste(c2, (810, 45)); cr.paste(c3, (1610, 45)); cr.paste(c4, (10, 385))
k4, ks = nk(v4), SK
dk = max(abs(a - b) for a, b in zip(k4, ks)); dth = max(abs(a - b) for a, b in zip(nt(v4), STH))
h4 = [r["hip"] for r in v4]
txt = ("v4 vs spec, near leg: max knee diff %.0f deg, max thigh diff %.0f deg.\nKnee at contact %.0f (spec 2), back knee at the other contact %.0f (spec 26),\n"
       "swing knee peak %.0f (spec 63), toe max in the last 4 swing frames %.1f %% (spec 10.9).\nHip %.0f to %.0f px, bob %.0f px (spec 619 to 650, 31)."
       % (dk, dth, k4[0], k4[12], max(k4[15:]), max(r["near"]["toe"] for r in v4[20:24]), min(h4), max(h4), max(h4) - min(h4)))
d.multiline_text((830, 420), txt, fill="black", font=F, spacing=10)
S = Image.new("RGB", (W, grid.height + cr.height), "white"); S.paste(grid, (0, 0)); S.paste(cr, (0, grid.height))
S.save("render/side_v4_compare.png"); print(txt)
