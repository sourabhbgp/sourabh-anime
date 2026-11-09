"""Flicker gate for the opening: every frame 0 to 3.4 s at full size.
Per consecutive pair: mean abs diff, mean brightness, similarity registration (ECC affine -> scale, dx, dy) and the
residual after registration. Flags: residual spike (> 1.6x the local median and > 4), brightness step > 1.5,
scale or offset reversal / second-difference spike.
Run with an OpenCV python:  ~/Desktop/blender-experiments/.venv/bin/python gate.py <mp4> <outdir>"""
import sys, os, subprocess, glob, json, numpy as np, cv2
mp4, od = sys.argv[1], sys.argv[2]
MK = np.load(sys.argv[3]) if len(sys.argv) > 3 else None   # masks.py output: per-layer registration
os.makedirs(od, exist_ok=True)
for f in glob.glob(f"{od}/f*.png"): os.remove(f)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp4, "-t", "3.4", "-start_number", "0", f"{od}/f%03d.png"], check=True)
fs = sorted(glob.glob(f"{od}/f*.png"))
G = [cv2.cvtColor(cv2.imread(f), cv2.COLOR_BGR2GRAY).astype(np.float32) for f in fs]
rows = []
for i in range(1, len(G)):
    a, b = G[i - 1], G[i]
    mad = float(np.abs(a - b).mean())
    sa, sb = cv2.resize(a, None, fx=0.5, fy=0.5), cv2.resize(b, None, fx=0.5, fy=0.5)
    M = np.eye(2, 3, dtype=np.float32)
    try:
        _, M = cv2.findTransformECC(sa, sb, M, cv2.MOTION_AFFINE, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-6), None, 5)
    except cv2.error:
        pass
    sc = float(np.sqrt(abs(np.linalg.det(M[:, :2]))))
    # translation of the frame centre, full-res px
    c = np.array([sa.shape[1] / 2, sa.shape[0] / 2]); d = (M[:, :2] @ c + M[:, 2] - c) * 2
    # ECC: sb(W(x)) ~ sa(x); bring sb back onto sa and compare
    w = cv2.warpAffine(sb, M, (sa.shape[1], sa.shape[0]), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP)
    m = np.zeros_like(sa); m[20:-20, 20:-20] = 1
    resid = float((np.abs(w - sa) * m).sum() / m.sum())
    lay = {}
    if MK is not None and i < len(MK["wall"]):
        for name in ("room", "wall"):
            wa, la = MK["wall"][i - 1].astype(np.float32) / 255, MK["leaves"][i - 1].astype(np.float32) / 255
            wb, lb = MK["wall"][i].astype(np.float32) / 255, MK["leaves"][i].astype(np.float32) / 255
            mk = ((wa < 0.02) & (wb < 0.02)) if name == "room" else ((wa > 0.98) & (wb > 0.98))
            mk = mk & (la < 0.02) & (lb < 0.02); mk = cv2.erode(mk.astype(np.uint8), np.ones((9, 9), np.uint8))
            if mk.sum() < 4000: continue
            Ml = M.copy() if name == "room" and sc < 1.03 else np.eye(2, 3, dtype=np.float32)
            try:
                _, Ml = cv2.findTransformECC(sa, sb, Ml, cv2.MOTION_AFFINE, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 300, 1e-7), mk, 5)
            except cv2.error:
                continue
            wl = cv2.warpAffine(sb, Ml, (sa.shape[1], sa.shape[0]), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP)
            mm = mk.astype(np.float32)
            lay[name] = (round(float(np.sqrt(abs(np.linalg.det(Ml[:, :2])))), 5), round(float((np.abs(wl - sa) * mm).sum() / mm.sum()), 2))
    rows.append(dict(room=lay.get("room"), wall=lay.get("wall"), f=i, t=round(i / 30, 3), mad=round(mad, 2), bright=round(float(b.mean()), 2), dbright=round(float(b.mean() - a.mean()), 2),
                     scale=round(sc, 5), dx=round(float(d[0]), 2), dy=round(float(d[1]), 2), resid=round(resid, 2)))
r = np.array([x["resid"] for x in rows]); ls = np.log([x["scale"] for x in rows]); db = np.array([x["dbright"] for x in rows])
flags = []
for k, x in enumerate(rows):
    lo, hi = max(0, k - 4), min(len(rows), k + 5)
    med = np.median(np.r_[r[lo:k], r[k + 1:hi]])
    if x["resid"] > 4 and x["resid"] > 1.6 * med: flags.append((x["t"], "resid spike %.2f vs local median %.2f" % (x["resid"], med)))
    if abs(x["dbright"]) > 1.5: flags.append((x["t"], "brightness step %.2f" % x["dbright"]))
    if 1 <= k < len(rows) - 1:
        d2 = ls[k + 1] - 2 * ls[k] + ls[k - 1]
        if abs(d2) > 0.02: flags.append((x["t"], "log-scale 2nd diff %.4f" % d2))
json.dump(dict(rows=rows, flags=flags), open(f"{od}/gate.json", "w"), indent=0)
# per-layer scale curves: 2nd difference spikes = a jerk in that layer
for name in ("room", "wall"):
    seq = [(k, x[name][0]) for k, x in enumerate(rows) if x.get(name)]
    for j in range(1, len(seq) - 1):
        (k0, a0), (k1, a1), (k2, a2) = seq[j - 1], seq[j], seq[j + 1]
        if k2 - k0 == 2:
            d2 = np.log(a2) - 2 * np.log(a1) + np.log(a0)
            if abs(d2) > 0.006: flags.append((rows[k1]["t"], "%s log-scale 2nd diff %.4f" % (name, d2)))
json.dump(dict(rows=rows, flags=flags), open(f"{od}/gate.json", "w"), indent=0)
print(" t     mad  bright  dB    scale    dx     dy    resid | room scale,resid | wall scale,resid")
for x in rows: print("%.3f %5.2f %6.2f %5.2f %.5f %6.2f %6.2f %5.2f | %s | %s" % (x["t"], x["mad"], x["bright"], x["dbright"], x["scale"], x["dx"], x["dy"], x["resid"], x.get("room"), x.get("wall")))
print("FLAGS:", flags if flags else "none")
