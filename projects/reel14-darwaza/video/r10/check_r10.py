"""Own check of video/r10/<name>.mp4 (BUILD-R10-BRIEF.md, as video/r8/CHECK.md). From the repo root:
  .venv-parler/bin/python projects/reel14-darwaza/video/r10/check_r10.py darwaza-r10
Streams the MP4 once at 540x960 (never holds the whole reel in memory):
 1. runs of 6+ near-identical frames (mean abs diff < 0.3, grey) over the whole reel, each named;
 2. per-frame luma / warmth (R-B) curve, 1-4 frame spikes (> 0.5 luma, > 0.8 warmth that come back), check/luma.png;
 3. ECC (translation) on every in-shot swap of scenes 8 to 10 (output px);
 4. camera log per shot (start, end, speed range, max step) for the new shots;
 5. joins (cut steps, dissolve evenness) of the new joins;
 6. strips of every new shot at 360 px (check/strip-*.jpg), mouth crops (check/mouths.jpg), safe-zone sheet;
 7. MP4 loudness, true peak, stream lengths.
"""
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
import cv2
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
name = sys.argv[1]
mp4 = HERE / f"{name}.mp4"
CK = HERE / "check"; CK.mkdir(exist_ok=True)
sys.argv = [sys.argv[0]]
spec = importlib.util.spec_from_file_location("b10", HERE / "build_r10.py")
B = importlib.util.module_from_spec(spec)
spec.loader.exec_module(B)
NF = B.NF

# ---------- swaps and joins of the new scenes (reel frames) ----------
F8, F9, F10 = B.F_S8, B.F_S9, B.F_S10
F5, F6 = F8, F9                                  # (the luma plot marks)
F7 = F10
S = B.SW10
SWAPS = [("S8 01a>01i", F8 + 30), ("S8 01i>01b", F8 + 36), ("S8 03a>03i", F8 + 146), ("S8 03i>03b", F8 + 152),
         ("S8 05a>05i", F8 + 246), ("S8 05i>05b", F8 + 252), ("S8 06i>06a", F8 + 351), ("S8 06a>06b run", F8 + 399),
         ("S9 walk a>b", F9 + 7), ("S9 walk b>c", F9 + 14), ("S9 walk c>d", F9 + 21), ("S9 03a>03b", F9 + 261), ("S9 03b>03c", F9 + 329),
         ("S9 04a>c dis", F9 + 394), ("S9 04c>d dis", F9 + 534),
         ("S10 02a>02b", F10 + S["b02"]), ("S10 05a>05b", F10 + S["b05"]), ("S10 06a>06b", F10 + S["b06"]), ("S10 06b>06c", F10 + S["c06"]),
         ("S10 09a>09i", F10 + S["i09"]), ("S10 09i>09b", F10 + S["b09"]), ("S10 10a>10b dis", F10 + S["b10"]),
         ("S10 11a>11b", F10 + S["b11"]), ("S10 12a>12b", F10 + S["b12"]), ("S10 13a>13b", F10 + S["b13"]), ("S10 13b>13c", F10 + S["c13"]),
         ("S10 14a>14b", F10 + S["b14"]), ("S10 16a>16b", F10 + S["b16"])]
def flips(states, a, b, off, lab, n=3, cap=2):
    o = [min(B.st(states, k), cap) for k in range(a, b)]
    return [(lab, off + a + k + 1) for k in range(len(o) - 1) if o[k] != o[k + 1]][:n]
SWAPS += flips(B.LIP8M, 204, 233, F8, "S8 04 mouth") + flips(B.LIP8B, 351, 398, F8, "S8 06a mouth")
SWAPS += flips(B.LIP9B, 55, 118, F9, "S9 walk mouth") + flips(B.LIP9M, 119, 200, F9, "S9 02 mouth") + flips(B.LIP9B, 372, 393, F9, "S9 04 mouth")
for nm, a_, b_, L in (("04", 204, 292, B.LIP10M), ("08", 443, 529, B.LIP10B), ("09b", 544, 633, B.LIP10M), ("10", 634, 789, B.LIP10B),
                      ("11b", 800, 930, B.LIP10M), ("12", 931, 1078, B.LIP10M), ("15", 1229, 1379, B.LIP10M)):
    SWAPS += flips(L, a_, b_, F10, f"S10 {nm} mouth")
JOINS = [("dis", F8, 21, "S7>S8 TIME (trunk)"), ("cut", F8 + 60, 0, "S8 1>2 face"), ("cut", F8 + 120, 0, "S8 2>3 door"),
         ("cut", F8 + 204, 0, "S8 3>4 gate"), ("cut", F8 + 234, 0, "S8 4>5 boys"), ("cut", F8 + 285, 0, "S8 5>4'"),
         ("cut", F8 + 345, 0, "S8 4'>6"), ("cut", F8 + 417, 0, "S8 6>7 hold"), ("dis", F9, 30, "S8>S9 PLACE"),
         ("cut", F9 + 119, 0, "S9 1>2 her"), ("cut", F9 + 201, 0, "S9 2>3"), ("cut", F9 + 354, 0, "S9 3>4 CU"),
         ("cut", F9 + 558, 0, "S9 4>5 door"), ("dis", F10, 21, "S9>S10 match")] + \
        [("cut", F10 + a_, 0, f"S10 >{nm}") for nm, a_, _, _ in [(s_[0], s_[1], 0, 0) for s_ in B.SH10[1:]]] + \
        [("dis", B.NF - 30, 30, "to black")]
SHOTS = [(nm.upper(), F8 + a_, F8 + min(b_, B.S8_N + 29)) for nm, a_, b_, _ in B.SH8] + \
        [(nm.upper(), F9 + a_, F9 + b_) for nm, a_, b_, _ in B.SH9] + \
        [(nm.upper(), F10 + a_, min(F10 + b_, B.NF - 1)) for nm, a_, b_, _ in B.SH10]
KEEP = set()
for _, f in SWAPS:
    KEEP |= {f - 1, f}

# ---------- stream ----------
W2, H2 = 540, 960
p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(mp4), "-vf", f"scale={W2}:{H2}", "-f", "rawvideo", "-pix_fmt",
                      "rgb24", "-"], stdout=subprocess.PIPE)
lum, warm, DD, Gk, prev = [], [], [], {}, None
strip_idx = {}
for lab, a, b in SHOTS:
    strip_idx[lab] = [int(x) for x in np.linspace(a, b, 8)]
want = {f for v in strip_idx.values() for f in v}
for _, f, n, _ in JOINS:
    want |= set(range(f - 2, f + max(n, 1) + 2, max(1, n // 6) if n else 1))
small = {}
i = 0
while True:
    buf = p.stdout.read(W2 * H2 * 3)
    if len(buf) < W2 * H2 * 3:
        break
    fr = np.frombuffer(buf, np.uint8).reshape(H2, W2, 3)
    f32 = fr.astype(np.float32); g = f32.mean(2)
    lum.append(float(g.mean())); warm.append(float(f32[..., 0].mean() - f32[..., 2].mean()))
    if prev is not None:
        DD.append(float(np.abs(g - prev).mean()))
    prev = g
    if i in KEEP:
        Gk[i] = g
    if i in want:
        small[i] = np.asarray(Image.fromarray(fr).resize((360, 640)))
    i += 1
p.wait()
n = i; lum, warm, DD = np.array(lum), np.array(warm), np.array(DD)
print(f"FRAMES {n} ({n / 30:.2f} s), expected {NF}")

# 1. runs
runs6 = []; i = 0
while i < len(DD):
    if DD[i] < 0.3:
        j = i
        while j < len(DD) and DD[j] < 0.3:
            j += 1
        if j - i + 1 >= 6:
            runs6.append((i, j, round(float(DD[i:j].mean()), 3)))
        i = j
    else:
        i += 1
print("1. RUNS of 6+ near-identical frames:", runs6 if runs6 else "none")
# 2. spikes
spikes = []
for curve, thr, nm in ((lum, 0.5, "luma"), (warm, 0.8, "warmth")):
    for k in range(1, len(curve) - 5):
        if abs(curve[k] - curve[k - 1]) > thr:
            for j in range(1, 5):
                if abs(curve[k + j] - curve[k - 1]) < thr / 3 and abs(curve[k + j] - curve[k + j - 1]) > thr:
                    spikes.append((nm, k, j, round(float(curve[k] - curve[k - 1]), 2)))
                    break
print("2. LUMA/WARMTH spikes:", spikes if spikes else "none")
for lab, a, b in SHOTS:
    seg = lum[a:b + 1]
    print(f"   {lab:8s} {a}-{b}: luma max frame step {np.abs(np.diff(seg)).max():.2f}, warmth max step {np.abs(np.diff(warm[a:b + 1])).max():.2f}")
PW_, RH = 2400, 260
img = Image.new("RGB", (PW_, 3 * RH + 40), "white"); dr = ImageDraw.Draw(img)
def plot(curve, row, col, lo, hi, lab_):
    y0_ = row * RH + 20
    dr.rectangle([0, y0_, PW_ - 1, y0_ + RH - 20], outline=(200, 200, 200))
    pts = [(i * PW_ / len(curve), y0_ + (RH - 20) * (1 - (min(max(c, lo), hi) - lo) / (hi - lo))) for i, c in enumerate(curve)]
    dr.line(pts, fill=col, width=1); dr.text((4, y0_ + 2), f"{lab_} ({lo:.1f}..{hi:.1f})", fill="black")
plot(lum, 0, (40, 80, 200), float(lum.min()), float(lum.max()), "luma")
plot(warm, 1, (220, 120, 20), float(warm.min()), float(warm.max()), "warmth R-B")
plot(np.log10(np.maximum(DD, 0.01)), 2, (30, 150, 60), -2, 2, "log10 mean abs diff (red = 0.3)")
yt = 2 * RH + 20 + (RH - 20) * (1 - (np.log10(0.3) + 2) / 4); dr.line([(0, yt), (PW_, yt)], fill=(255, 0, 0))
for f_, lab_ in [(F8, "S8"), (F9, "S9"), (F10, "S10")]:
    x_ = f_ * PW_ / len(lum); dr.line([(x_, 20), (x_, 3 * RH)], fill=(160, 160, 160)); dr.text((x_ + 2, 3 * RH + 6), lab_, fill="black")
img.save(CK / "luma.png")

# 3. ECC
def ecc_t(a, b):
    w_ = np.eye(2, 3, dtype=np.float32)
    try:
        _, w_ = cv2.findTransformECC(Gk[a], Gk[b], w_, cv2.MOTION_TRANSLATION,
                                     (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-5), None, 5)
    except cv2.error:
        return None
    return round(float(w_[0, 2] * 2), 2), round(float(w_[1, 2] * 2), 2)
print("3. ECC on in-shot swaps (output px):")
eccs = []
for lab, f in SWAPS:
    e = ecc_t(f - 1, f); eccs.append((lab, f, e)); print(f"   {lab:20s} {f:5d} {e}")

# 4. camera log
cam = {int(k): v for k, v in json.load(open(HERE / f"{name}-cam.json")).items()}
runs = {}
for f, ents in sorted(cam.items()):
    if f < F8 - 1:
        continue
    seen = set()
    for tag, s in ents:
        if tag in seen:
            continue
        seen.add(tag)
        if tag == "hook":
            tag = "S6 echo hook"
        runs.setdefault(tag, []).append((f, s))
print("4. CAMERA (scale; speed per frame 1e-4)")
for tag, v in runs.items():
    fr = np.array([a for a, _ in v]); sc = np.array([b for _, b in v]); sp = np.diff(sc)
    acc = np.abs(np.diff(sp)) if len(sp) > 1 else np.zeros(1)
    gap = "" if len(fr) < 2 or np.diff(fr).max() == 1 else "  (gaps: shot cut away and back / log per sub-shot)"
    print(f"   {tag:14s} {fr[0]:5d}-{fr[-1]:5d} {sc[0]:7.4f} > {sc[-1]:7.4f}  speed {sp.min() * 1e4 if len(sp) else 0:6.2f} .. "
          f"{sp.max() * 1e4 if len(sp) else 0:6.2f}  max step {acc.max() * 1e4:6.3f}{gap}")

# 5. joins
print("5. JOINS (cut: step vs max of 3 around; dissolve: per-frame diffs inside, max/median)")
for kind, f, nn, lab in JOINS:
    if kind == "cut":
        around = [DD[k - 1] for k in list(range(f - 3, f)) + list(range(f + 1, f + 4))]
        print(f"   {f:5d} cut      {lab:28s} step {DD[f - 1]:5.1f}  around max {max(around):4.1f}")
    else:
        inside = DD[f - 1:f + nn]
        print(f"   {f:5d} dis {nn:2d}   {lab:28s} inside {inside.min():4.1f}..{inside.max():4.1f} (max/median {inside.max() / max(np.median(inside), 1e-6):3.1f})")

# 6. strips at 360 px
for lab, idx in strip_idx.items():
    tiles = [small[k] for k in idx]
    s = Image.fromarray(np.concatenate(tiles, 1)); d = ImageDraw.Draw(s)
    for j, k in enumerate(idx):
        d.text((360 * j + 4, 4), str(k), fill=(255, 255, 0))
    s.save(CK / f"strip-{lab.replace(' ', '_')}.jpg", quality=82)
jt = []
for kind, f, nn, lab in JOINS:
    idx = sorted(k for k in small if f - 2 <= k < f + max(nn, 1) + 2)[:9]
    t = Image.fromarray(np.concatenate([small[k] for k in idx], 1)).resize((180 * len(idx), 320)); d = ImageDraw.Draw(t)
    d.text((4, 4), f"{f} {lab}", fill=(255, 255, 0)); jt.append(t)
js = Image.new("RGB", (max(t.size[0] for t in jt), 320 * len(jt)))
for j, t in enumerate(jt):
    js.paste(t, (0, 320 * j))
js.save(CK / "joins.jpg", quality=80)
subprocess.run(["bash", str(ROOT / ".claude/skills/reel/scripts/safe_zone_sheet.sh"), str(mp4), str(CK / "safezone.png")], check=True)

# 7. loudness
r = subprocess.run(["ffmpeg", "-nostats", "-i", str(mp4), "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
summ = " ".join(r[r.rfind("Summary:"):].split())
print("7. MP4 loudness:", summ)
print("   streams:", subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,duration", "-of", "csv=p=0",
                                     str(mp4)], capture_output=True, text=True).stdout.split())
json.dump(dict(runs6=runs6, spikes=spikes, ecc=eccs, loudness=summ, luma=[round(float(x), 3) for x in lum],
               warmth=[round(float(x), 3) for x in warm], diff=[round(float(x), 3) for x in DD]), open(CK / "stats.json", "w"))
