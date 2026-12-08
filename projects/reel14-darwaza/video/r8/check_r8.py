"""Own check of video/r8/<name>.mp4 (BUILD-R8-BRIEF.md; check_r7.py with the r8 joins + the r7 diagnosis measures:
6. runs of 6+ near-identical frames (mean abs diff < 0.3, 540x960 grey), 7. per-frame luma/warmth curve (check/luma.png)
and 1-4 frame spikes, 8. ECC (translation, 540x960) on every in-shot swap. From the repo root:
  .venv-parler/bin/python projects/reel14-darwaza/video/r8/check_r8.py hook-s4-r8
5. inbetweens.jpg: the new in-betweens and dissolves frame by frame at half size (head, hand, face, tear).
1. camera: per shot start/end scale and speed from the build's log (<name>-cam.json); camera.png plots the speed.
2. joins: frame diffs around every cut and dissolve; strips.jpg steps each one.
3. lip flap: open/closed counts per talking shot (the build's states) + mouth crops from the MP4 (mouths.jpg).
4. black / frozen frames, safe-zone sheet, loudness and length of the MP4 (after AAC).
"""
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
name = sys.argv[1]
mp4 = HERE / f"{name}.mp4"
OUT = HERE / "work" / f"check-{name}"
OUT.mkdir(parents=True, exist_ok=True)
sys.argv = [sys.argv[0]]
spec = importlib.util.spec_from_file_location("b8", HERE / "build_r8.py")
B = importlib.util.module_from_spec(spec)
spec.loader.exec_module(B)
S3, S4, FR = B.F_S3, B.F_S4, B.FR
NF = B.NF

# ---------- 1. camera ----------
cam = {int(k): v for k, v in json.load(open(HERE / f"{name}-cam.json")).items()}
HK_CUTS, HK_N = [0, 17, 38, 47, 95], ["H1", "H3", "H4 fall", "H5 thud", "H9f"]
S2_CUTS, S2_N = [202, 237, 343, 382], ["S2 A", "S2 02a/b", "S2 03a/b", "S2 02c/d"]
runs = {}
for f, ents in sorted(cam.items()):
    seen = set()
    for tag, s in ents:
        if tag in seen:
            continue                                   # the fall's smear frame logs sub-frames: keep the first
        seen.add(tag)
        if tag == "hook":
            tag = HK_N[max(k for k in range(5) if HK_CUTS[k] <= f)]
        elif tag == "s2":
            tag = S2_N[max(k for k in range(4) if S2_CUTS[k] <= f)]
        runs.setdefault(tag, []).append((f, s))
print("CAMERA (scale = full view / box width; speed = scale change per frame, 1e-4)")
print(f"{'shot':10s} {'frames':>11s} {'start':>7s} {'end':>7s} {'push':>6s} {'speed min..max':>16s} {'max step':>9s}")
rows = []
for tag, v in runs.items():
    fr = np.array([a for a, _ in v]); sc = np.array([b for _, b in v])
    sp = np.diff(sc); acc = np.abs(np.diff(sp)) if len(sp) > 1 else np.zeros(1)
    gap = "" if len(fr) < 2 or np.diff(fr).max() == 1 else "  GAP"
    rows.append((tag, fr, sc))
    print(f"{tag:10s} {fr[0]:5d}-{fr[-1]:5d} {sc[0]:7.4f} {sc[-1]:7.4f} {sc[-1] / sc[0]:6.3f} "
          f"{sp.min() * 1e4:7.2f} .. {sp.max() * 1e4:6.2f}   {acc.max() * 1e4:7.3f}{gap}")
pw, ph = 1900, 300
im = Image.new("RGB", (pw, ph), "white"); dr = ImageDraw.Draw(im)
cols = [(200, 40, 40), (40, 90, 200), (30, 150, 60), (160, 60, 170)]
y0 = 250
for lv in (0, 1, 2, 3, 4):
    dr.line([(0, y0 - lv * 50), (pw, y0 - lv * 50)], fill=(225, 225, 225)); dr.text((2, y0 - lv * 50 - 11), f"{lv}e-4", fill="grey")
dr.line([(0, y0 - 150), (pw, y0 - 150)], fill=(255, 170, 170))
for k, (tag, fr, sc) in enumerate(rows):
    c = cols[k % 4]
    sp = np.diff(sc) * 1e4
    if len(sp):
        dr.line([(x * pw / NF, y0 - min(max(s, -0.8), 4.8) * 50) for x, s in zip(fr[1:], sp)], fill=c, width=2)
    dr.text((fr[0] * pw / NF, 8 + 11 * (k % 4)), tag, fill=c)
dr.line([(0, y0 - 300), (pw, y0 - 300)], fill=(255, 120, 120))
dr.text((4, 270), "per-frame camera speed (scale/frame, 1e-4); red lines 3e-4 (hook) and 6e-4 (r8 rate, off top); H4/H5 off the chart "
        "(approved action)", fill="black")
im.save(OUT / "camera.png")

# ---------- 2. joins ----------
W, H = 270, 480
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(mp4), "-vf", f"scale={W}:{H}", "-f", "rawvideo", "-pix_fmt",
                      "rgb24", "-"], capture_output=True).stdout
v = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
g = v.astype(np.float32).mean(3); n = len(v)
d = np.abs(np.diff(g, axis=0)).mean((1, 2))
blk = [i for i in range(n) if g[i].mean() < 12]
print(f"\nFRAMES {n} ({n / 30:.2f} s); black {blk[:1]}..{blk[-1:]} ({len(blk)})")
print("frozen (diff<0.02, not black):", [i + 1 for i in range(len(d)) if d[i] < 0.02 and g[i + 1].mean() >= 12])
L = lambda key: S3 + FR[key]
T = [("cut", 17, "H1>H3"), ("cut", 38, "fall"), ("cut", 47, "THUD"), ("cut", 95, "H9f"),
     ("cut", 202, "bloom>S2 (bloom, 00a there)"),
     ("cut", 237, "S2 00a>02a (bolt)"), ("cut", 343, "S2 03a Ungli"), ("cut", 382, "S2 02c jump"),
     ("dis", B.J0, "hug>shoes"), ("dis", B.JF, "04b>b1 TIME"), ("cut", B.JB2, "b1>b2 foot"),
     ("cut", B.JB3, "b2>b3r step"), ("cut", B.JB4, "b3r>b4 lands"), ("cut", L("s01a"), "b4>w1 honk"),
     ("cut", L("s01a") + 10, "w1>w2"), ("cut", L("s01a") + 20, "w2>w3"), ("cut", L("s01a") + 30, "w3>01a"),
     ("cut", L("s02f"), "01a>02f"),
     ("cut", L("s02b"), "02f>feet"), ("cut", L("touch"), "02b>02c touch"), ("cut", L("touch") + 12, "02c>02b lift"),
     ("cut", L("s03a"), "02b>03a-v2"), ("cut", L("s03a") + 19, "v2>l1"), ("cut", L("s03a") + 37, "l1>l2"),
     ("cut", L("s03a") + 56, "l2>l3"),
     ("cut", L("cab_door"), "03a>03c-cu SLAM"), ("cut", L("L3"), "03c-cu>03b Aaoge"), ("cut", L("L4"), "03b>04f laugh"),
     ("cut", L("wide"), "04f>04c"), ("cut", L("ungli"), "04c>05a ungli"), ("cut", L("smile"), "05a>05b-cu"),
     ("dis", S3 + B.X05C, "05b-cu>05c-cu feat"), ("dis12", S4, "S3>S4 TIME"), ("dis", S4 + 50, "S4 1>1b"),
     ("cut", S4 + 110, "1b>2 gust"), ("cut", S4 + B.KL - 4, "02c>i1"), ("cut", S4 + B.KL - 2, "i1>i2"),
     ("cut", S4 + B.KL, "i2>02a Mummy!"), ("cut", S4 + 214, "2>3 her room"), ("cut", S4 + B.HAND0, "03c>h1"),
     ("cut", S4 + B.HAND0 + 2, "h1>h2"), ("cut", S4 + B.HAND0 + 4, "h2>h3"), ("dis12", S4 + B.FACE0, "h3>03a"),
     ("dis12", S4 + B.TEAR0, "03a>03b features"), ("dis30", S4 + B.S4_END, "to black")]
print("\nJOINS (cut: diff on the cut frame vs max of 3 around; dissolve: per-frame diffs inside)")
strips = []
for kind, f, lab in T:
    if kind == "cut":
        around = [d[k - 1] for k in list(range(f - 3, f)) + list(range(f + 1, f + 4))]
        print(f"{f:5d} cut       {lab:20s} step {d[f - 1]:5.1f}  around max {max(around):4.1f}")
        a, b, st = f - 3, f + 4, 1
    else:
        nn = {"dis": B.D, "dis7": 7, "dis12": 12, "dis30": 30}[kind]
        inside = d[f - 1:f + nn]
        print(f"{f:5d} dissolve {nn:2d} {lab:20s} inside {inside.min():4.1f}..{inside.max():4.1f} "
              f"(max/median {inside.max() / max(np.median(inside), 1e-6):3.1f})")
        a, b, st = f - 2, f + nn + 3, max(1, nn // 7)
    idx = list(range(max(0, a), min(n, b), st))
    strips.append((f"{f} {lab}", np.concatenate([v[k] for k in idx], 1)))
sw = max(s.shape[1] for _, s in strips)
sheet = Image.new("RGB", (sw // 2, len(strips) * (H // 2 + 14)), "white"); dr = ImageDraw.Draw(sheet)
for i, (lab, s) in enumerate(strips):
    sheet.paste(Image.fromarray(s).resize((s.shape[1] // 2, H // 2)), (0, i * (H // 2 + 14) + 14))
    dr.text((3, i * (H // 2 + 14)), lab, fill="black")
sheet.save(OUT / "strips.jpg", quality=80)

# ---------- 3. lip flap ----------
print("\nLIP FLAP (open / closed frames in each talking shot; flips = mouth changes)")
TALK = [("S3 03b tease (Mummy)", B.LIP_M, FR["L3"], FR["L4"] - 1, S3, (0.25, 0.42, 0.45, 0.55)),
        ("S3 04f/g laugh (Beta)", B.LIP_B, FR["L4"], FR["wide"] - 1, S3, (0.40, 0.30, 0.75, 0.55)),
        ("S4 02a/b Pahunch (Beta)", B.LIP_4, B.KL, B.KG, S4, (0.30, 0.30, 0.65, 0.45))]
mouths = []
for lab, states, a, b, off, box in TALK:
    o = [1 if B.st(states, k) >= 2 else 0 for k in range(a, b + 1)]
    print(f"  {lab:26s} frames {off + a}-{off + b}: open {sum(o)}, closed {len(o) - sum(o)}, flips {int(np.abs(np.diff(o)).sum())}")
    x0, y0, x1, y1 = int(box[0] * W), int(box[1] * H), int(box[2] * W), int(box[3] * H)
    mouths.append(np.concatenate([v[off + k, y0:y1, x0:x1] for k in range(a, min(b + 1, a + 24))], 1))
mw = max(m.shape[1] for m in mouths)
ms = Image.new("RGB", (mw, sum(m.shape[0] for m in mouths)), "white"); y = 0
for m in mouths:
    ms.paste(Image.fromarray(m), (0, y)); y += m.shape[0]
ms.save(OUT / "mouths.jpg", quality=85)

# ---------- 4. safe zone, loudness, length ----------
subprocess.run(["bash", str(ROOT / ".claude/skills/reel/scripts/safe_zone_sheet.sh"), str(mp4), str(OUT / "safezone.png")],
               check=True)
r = subprocess.run(["ffmpeg", "-nostats", "-i", str(mp4), "-af", "ebur128=peak=true", "-f", "null", "-"],
                   capture_output=True, text=True).stderr
print("\nMP4 loudness:", " ".join(r[r.rfind("Summary:"):].split()))
print("streams:", subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,duration", "-of", "csv=p=0",
                                  str(mp4)], capture_output=True, text=True).stdout.split())

# ---------- 5. the new in-betweens, frame by frame (half size from the MP4 decode at 270x480 is too small: decode full) ----------
def full(a, b):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(mp4), "-vf", f"select=between(n\\,{a}\\,{b}),scale=540:960",
                        "-vsync", "0", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    return np.frombuffer(r, np.uint8).reshape(-1, 960, 540, 3)
rows_ = [("head 02c>i1>i2>02a", S4 + B.KL - 6, S4 + B.KL + 2, (60, 180, 420, 560)),
         ("hand 03c>h1>h2>h3>03a", S4 + B.HAND0 - 1, S4 + B.FACE0 + 12, (0, 160, 480, 700)),
         ("tear 03a>03b", S4 + B.TEAR0 - 1, S4 + B.TEAR0 + 12, (100, 160, 420, 420)),
         ("S2 cut 00a>02a", 233, 240, (0, 0, 540, 960)),
         ("touch 02b>02c>02b", L("touch") - 1, L("touch") + 13, (0, 300, 540, 900)),
         ("foot b3r>b4", B.JB3 - 1, B.JB4 + 2, (0, 300, 540, 960))]
blocks = []
for lab, a, b, (x0, y0, x1, y1) in rows_:
    fr_ = full(a, b)
    tiles = [Image.fromarray(np.ascontiguousarray(f_[y0:y1, x0:x1])).resize((200, int(200 * (y1 - y0) / (x1 - x0)))) for f_ in fr_]
    th = tiles[0].size[1]
    row = Image.new("RGB", (200 * len(tiles), th + 14), "white"); dd = ImageDraw.Draw(row)
    for i, t_ in enumerate(tiles):
        row.paste(t_, (200 * i, 14)); dd.text((200 * i + 3, 1), f"{a + i}", fill="black")
    dd.text((200 * len(tiles) - 190, 1), lab, fill="red")
    blocks.append(row)
ib = Image.new("RGB", (max(r_.size[0] for r_ in blocks), sum(r_.size[1] for r_ in blocks)), "white"); y = 0
for r_ in blocks:
    ib.paste(r_, (0, y)); y += r_.size[1]
ib.save(OUT / "inbetweens.jpg", quality=85)
print("wrote", OUT)


# ---------- 6-8: the r7 diagnosis measures on r8 ----------
CK = HERE / "check"; CK.mkdir(exist_ok=True)
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(mp4), "-vf", "scale=540:960", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                     capture_output=True).stdout
V = np.frombuffer(raw, np.uint8).reshape(-1, 960, 540, 3)
G = np.empty((len(V), 960, 540), np.float32); lum = np.empty(len(V)); warm = np.empty(len(V))
for i, fr_ in enumerate(V):
    f32 = fr_.astype(np.float32); G[i] = f32.mean(2); lum[i] = G[i].mean(); warm[i] = f32[..., 0].mean() - f32[..., 2].mean()
DD = np.abs(np.diff(G, axis=0)).mean((1, 2))
print("\n6. RUNS of 6+ near-identical frames (mean abs diff < 0.3, 540x960):")
runs6 = []; i = 0
while i < len(DD):
    if DD[i] < 0.3:
        j = i
        while j < len(DD) and DD[j] < 0.3:
            j += 1
        if j - i + 1 >= 6:
            runs6.append((i, j, float(DD[i:j].mean())))
        i = j
    else:
        i += 1
for a, b, m in runs6:
    print(f"  {a}-{b} ({(b - a + 1) / 30:.2f} s, mean diff {m:.2f})")
print("  none" if not runs6 else "")
print("7. LUMA/WARMTH spikes (a 1-4 frame excursion > 0.5 luma or > 0.8 warmth that comes back):")
spikes = []
for curve, thr, nm in ((lum, 0.5, "luma"), (warm, 0.8, "warmth")):
    for k in range(1, len(curve) - 5):
        if abs(curve[k] - curve[k - 1]) > thr:
            for j in range(1, 5):
                if abs(curve[k + j] - curve[k - 1]) < thr / 3 and abs(curve[k + j] - curve[k + j - 1]) > thr:
                    spikes.append((nm, k, j, round(float(curve[k] - curve[k - 1]), 2)))
                    break
print("  ", spikes if spikes else "none")
# 03b and 04fg flatness (the lip flap shots)
for lab_, a, b in (("03b", S3 + FR["L3"] + 1, S3 + FR["L4"] - 1), ("04fg", S3 + FR["L4"] + 1, S3 + FR["wide"] - 1)):
    seg_ = lum[a:b + 1]; dl = np.abs(np.diff(seg_)); ws = warm[a:b + 1]
    print(f"   {lab_} {a}-{b}: luma max frame step {dl.max():.3f}, range {np.ptp(seg_):.2f} (push drift incl.), warmth max step {np.abs(np.diff(ws)).max():.3f}")
PW_, RH = 2400, 260                                                 # luma.png: luma, warmth, frame diff (PIL)
img = Image.new("RGB", (PW_, 3 * RH + 40), "white"); dr = ImageDraw.Draw(img)
def plot(curve, row, col, lo, hi, lab_):
    y0_ = row * RH + 20
    dr.rectangle([0, y0_, PW_ - 1, y0_ + RH - 20], outline=(200, 200, 200))
    pts = [(i * PW_ / len(curve), y0_ + (RH - 20) * (1 - (min(max(c, lo), hi) - lo) / (hi - lo))) for i, c in enumerate(curve)]
    dr.line(pts, fill=col, width=1); dr.text((4, y0_ + 2), f"{lab_} ({lo:.1f}..{hi:.1f})", fill="black")
plot(lum, 0, (40, 80, 200), float(lum.min()), float(lum.max()), "luma")
plot(warm, 1, (220, 120, 20), float(warm.min()), float(warm.max()), "warmth R-B")
ld = np.log10(np.maximum(DD, 0.01))
plot(ld, 2, (30, 150, 60), -2, 2, "log10 mean abs diff (red = 0.3)")
yt = 2 * RH + 20 + (RH - 20) * (1 - (np.log10(0.3) + 2) / 4); dr.line([(0, yt), (PW_, yt)], fill=(255, 0, 0))
for _, f_, lab_ in T:
    x_ = f_ * PW_ / len(lum); dr.line([(x_, 20), (x_, 3 * RH)], fill=(225, 225, 225)); dr.text((x_ + 1, 3 * RH + 4 + 12 * (f_ % 3)), lab_[:10], fill="grey")
img.save(CK / "luma.png")
import cv2
def ecc_t(a, b):
    w_ = np.eye(2, 3, dtype=np.float32)
    try:
        _, w_ = cv2.findTransformECC(G[a], G[b], w_, cv2.MOTION_TRANSLATION,
                                     (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-5), None, 5)
    except cv2.error:
        return None
    return round(float(w_[0, 2] * 2), 2), round(float(w_[1, 2] * 2), 2)         # in 1080x1920 px
SW = [("b3r>b4", B.JB4), ("w1>w2", L("s01a") + 10), ("w2>w3", L("s01a") + 20), ("w3>01a", L("s01a") + 30),
      ("02b>02c", L("touch")), ("02c>02b", L("touch") + 12), ("v2>l1", L("s03a") + 19), ("l1>l2", L("s03a") + 37),
      ("l2>l3", L("s03a") + 56), ("S4 02c>i1", S4 + B.KL - 4), ("i1>i2", S4 + B.KL - 2), ("i2>02a", S4 + B.KL),
      ("03c>h1", S4 + B.HAND0), ("h1>h2", S4 + B.HAND0 + 2), ("h2>h3", S4 + B.HAND0 + 4)]
o3 = [B.st(B.LIP_M, k) >= 2 for k in range(FR["L3"], FR["L4"])]
SW += [("03b mouth", S3 + FR["L3"] + k + 1) for k in range(len(o3) - 1) if o3[k] != o3[k + 1]][:4]
o4 = [B.st(B.LIP_B, k) >= 2 for k in range(FR["L4"], FR["wide"])]
SW += [("04fg mouth", S3 + FR["L4"] + k + 1) for k in range(len(o4) - 1) if o4[k] != o4[k + 1]][:3]
print("8. ECC on in-shot swaps (frame before > swap frame, output px):")
eccs = []
for lab_, f_ in SW:
    e_ = ecc_t(f_ - 1, f_); eccs.append((lab_, f_, e_))
    print(f"   {lab_:12s} {f_:5d} {e_}")
json.dump(dict(runs6=runs6, spikes=spikes, ecc=eccs, luma=[round(float(x), 3) for x in lum], warmth=[round(float(x), 3) for x in warm],
               diff=[round(float(x), 3) for x in DD]), open(CK / "stats.json", "w"))
