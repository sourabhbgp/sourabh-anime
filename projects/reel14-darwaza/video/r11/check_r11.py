"""Own check of video/r11/<name>.mp4 (BUILD-R11-BRIEF.md, as r10's CHECK.md). From the repo root:
  .venv-parler/bin/python projects/reel14-darwaza/video/r11/check_r11.py darwaza-r11
Streams the MP4 once at 540x960:
 1. runs of 6+ near-identical frames (mean abs diff < 0.3, grey);
 2. per-frame luma / warmth (R-B), 1-4 frame spikes; check/luma.png;
 3. ECC (translation, output px) across every join that falls INSIDE a shot (the camera must not jump);
 4. camera log per shot from <name>-cam.json (one constant push: step spread per shot, the biggest step change);
 5. every changed join: a strip at 360 px (check/join-*.jpg) and one sheet (check/joins.jpg);
 6. A/V: every r11 frame whose sound is not the sound r10 had under that picture (edl11 windows), and what is on screen;
 7. MP4 loudness, true peak, stream lengths.
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
import cv2
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import edl11 as E  # noqa: E402

name = sys.argv[1]
mp4 = HERE / f"{name}.mp4"
CK = HERE / "check"; CK.mkdir(exist_ok=True)
NF = E.NF11
R = E.r10_to_r11_frame

# the joins (r11 frame of the first frame after the join), and whether they sit inside one shot (camera must run on)
J = []
for n, a, b, what in E.PIC:
    J.append((n, R(a), what))
J = sorted({(n, f, w) for n, f, w in J}, key=lambda x: x[1])
INSHOT = {"A1": None, "A4": "S2-04b shoes push", "A5": "S2S3-b1 sneakers", "A16": "S9 walk", "A11": "hook echo H1b>H1c"}
DIPS = [("A8 dip", R(E.DIP_A8[0]), 12), ("A13 dip", R(E.DIP_A13[0]), 12)]
HOOK_T = [("A1 soften (r11 144)", 144, 0), ("A1 bloom (r11 155)", 155, 0)]

W2, H2 = 540, 960
want = set()
for _, f, _ in J:
    want |= set(range(f - 4, f + 4))
for _, f, n in DIPS:
    want |= set(range(f - 2, f + n + 2))
p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(mp4), "-vf", f"scale={W2}:{H2}", "-f", "rawvideo", "-pix_fmt",
                      "rgb24", "-"], stdout=subprocess.PIPE)
lum, warm, DD, prev, small, grey = [], [], [], None, {}, {}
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
    if i in want:
        small[i] = np.asarray(Image.fromarray(fr).resize((360, 640)))
        grey[i] = g
    i += 1
p.wait()
n = i; lum, warm, DD = np.array(lum), np.array(warm), np.array(DD)
rep = {"frames": n, "expected": NF, "seconds": round(n / 30, 3)}
print(f"FRAMES {n} ({n / 30:.2f} s), expected {NF}")

# 1. runs
runs6 = []; k = 0
while k < len(DD):
    if DD[k] < 0.3:
        j = k
        while j < len(DD) and DD[j] < 0.3:
            j += 1
        if j - k + 1 >= 6:
            runs6.append((k, j, round(float(DD[k:j].mean()), 3)))
        k = j
    else:
        k += 1
rep["runs6"] = runs6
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
rep["spikes"] = spikes
print("2. SPIKES (1-4 frames out and back):", spikes if spikes else "none")
PW, PH = 2400, 300
plot = Image.new("RGB", (PW, 2 * PH + 20), "white"); dr_ = ImageDraw.Draw(plot)
for row, (curve, col) in enumerate(((lum, (40, 80, 200)), (warm, (220, 120, 20)))):
    lo_, hi_ = float(curve.min()), float(curve.max()) + 1e-6
    pts = [(x * PW / len(curve), row * (PH + 20) + PH - (v - lo_) / (hi_ - lo_) * (PH - 10)) for x, v in enumerate(curve)]
    dr_.line(pts, fill=col, width=1)
for nm, f, _ in J:
    x = f * PW / n; dr_.line([(x, 0), (x, 2 * PH + 20)], fill=(255, 150, 150)); dr_.text((x + 2, 2), nm, fill="red")
plot.save(CK / "luma.png")

# 3. ECC across in-shot joins (and the step at every join)
def ecc(a, b):
    w = np.eye(2, 3, dtype=np.float32)
    try:
        _, w = cv2.findTransformECC(a.astype(np.float32), b.astype(np.float32), w, cv2.MOTION_TRANSLATION,
                                    (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-5), None, 5)
        return round(float(w[0, 2]) * 2, 2), round(float(w[1, 2]) * 2, 2)     # output px (1080 wide)
    except cv2.error:
        return None
eccs = []
for nm, f, what in J:
    if nm in INSHOT and f - 1 in grey and f in grey:
        e_ = ecc(grey[f - 1], grey[f])
        eccs.append((nm, f, INSHOT[nm], e_, round(DD[f - 1], 2), round(float(np.median(DD[max(0, f - 12):f - 2])), 2)))
rep["ecc_inshot"] = eccs
print("3. ECC across in-shot joins (name, r11 frame, shot, (dx, dy) out px, step at join, median step before):")
for e_ in eccs:
    print("  ", e_)
steps = [(nm, f, round(DD[f - 1], 2)) for nm, f, _ in J if 0 < f < len(DD) + 1]
rep["join_steps"] = steps

# 4. camera per shot
cam = json.load(open(HERE / f"{name}-cam.json"))
seq = []
for f in range(NF):
    ent = cam.get(str(f), [])
    seq.append(ent[-1] if ent else None)
shots = []
cur = None
for f, e_ in enumerate(seq):
    tag = e_[0] if e_ else None
    if cur is None or tag != cur[0] or (e_ and cur[3] is not None and e_[1] < cur[3] - 1e-6):
        if cur:
            shots.append(cur)
        cur = [tag, f, f, e_[1] if e_ else None, [e_[1] if e_ else None]]
    else:
        cur[2] = f; cur[3] = e_[1] if e_ else None; cur[4].append(e_[1] if e_ else None)
shots.append(cur)
camrows = []
for tag, a, b, _, zs in shots:
    zz = np.array([z for z in zs if z is not None], float)
    if len(zz) < 3 or tag in (None, "v7c-as-built", "hook", "s2"):
        continue
    d = np.diff(zz)
    camrows.append((tag, a, b, round(float(np.median(d)) * 1e4, 3), round(float(d.max() - d.min()) * 1e4, 3)))
rep["camera"] = camrows
bad = [r for r in camrows if r[4] > 0.05]
print("4. CAMERA: %d shots with a logged push; step spread > 0.05e-4:" % len(camrows), bad if bad else "none")
# the hook / s2 tags (several shots share one tag): biggest step change
for tg in ("hook", "s2"):
    for tag, a, b, _, zs in shots:
        if tag != tg:
            continue
        zz = np.array([z for z in zs if z is not None], float)
        if len(zz) > 3:
            dd = np.diff(zz)
            print(f"   {tg} {a}-{b}: step median {np.median(dd) * 1e4:.3f}e-4, max |step change| {np.abs(np.diff(dd)).max() * 1e4:.3f}e-4")

# 5. strips
rows = []
for nm, f, what in J + [(d[0], d[1] + 6, "") for d in DIPS]:
    fr_ = [x for x in range(f - 4, f + 4) if x in small]
    if not fr_:
        continue
    strip = Image.new("RGB", (360 * len(fr_), 660), "white"); dr = ImageDraw.Draw(strip)
    for j, x in enumerate(fr_):
        strip.paste(Image.fromarray(small[x]), (360 * j, 20)); dr.text((360 * j + 4, 3), f"{nm} r11 {x}", fill="black")
    strip.save(CK / f"join-{nm.replace(' ', '_')}-{f}.jpg", quality=85)
    rows.append(strip.resize((strip.width // 2, strip.height // 2)))
sheet = Image.new("RGB", (max(r.width for r in rows), sum(r.height for r in rows)), "white")
y = 0
for r in rows:
    sheet.paste(r, (0, y)); y += r.height
sheet.save(CK / "joins.jpg", quality=80)

# 6. A/V offsets: the sound under each r11 frame vs the sound r10 had under that picture
av = []
for f in range(NF):
    g = E.pic_map(f)
    t11 = f / 30
    # r10 time of the voice heard at t11: invert t_aud
    lo, hi = 0.0, E.NF10 / 30
    for _ in range(40):
        mid = (lo + hi) / 2
        if E.t_aud(mid) < t11:
            lo = mid
        else:
            hi = mid
    off = round((lo - g / 30) * 30)
    if 144 <= f < 181:
        off = 0 if f < 153 else 21                   # A1: the picture's transition runs with the sound
    av.append(off)
ranges = []
k = 0
while k < NF:
    if av[k] != 0:
        j = k
        while j < NF and av[j] == av[k]:
            j += 1
        ranges.append((k, j - 1, av[k], E.pic_map(k)))
        k = j
    else:
        k += 1
rep["av_offsets"] = ranges
print("6. A/V: r11 frames whose voice is not r10's under that picture (from, to, frames, r10 picture):", ranges)

# 7. loudness and streams
r = subprocess.run(["ffmpeg", "-nostats", "-i", str(mp4), "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
tail = r[r.rfind("Summary:"):]
I_ = float(tail.split("I:")[1].split("LUFS")[0]); TP = float(tail.split("Peak:")[1].split("dBFS")[0]); LRA = float(tail.split("LRA:")[1].split("LU")[0])
pr = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,duration", "-of", "json", str(mp4)], capture_output=True, text=True).stdout
rep["loudness"] = dict(lufs=I_, true_peak_dbtp=TP, lra=LRA, streams=json.loads(pr)["streams"])
print("7. LOUDNESS (MP4):", rep["loudness"])
json.dump(rep, open(CK / "stats.json", "w"), indent=1, default=str)
