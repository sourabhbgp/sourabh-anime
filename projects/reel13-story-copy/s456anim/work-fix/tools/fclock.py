"""Scene 5 clock reads 4:40 (before dawn), not the catalogue 10:10: the clock-hand disc pasted (registered crop
edit, changed pixels only) onto every 51 and 53 drawing; refuses if any drawing differs from the plate in the disc."""
import shutil
from PIL import Image
from fx import *
JOBS = {"51": ("clk51", (200, 790, 440, 1030), (337, 917), 86, 276),     # face disc inside the rim; x0: her thumb
        "53": ("clk53", (14, 1260, 254, 1500), (137, 1387), 100, 0)}
for sid, (name, cb, (cx, cy), r, x0) in JOBS.items():
    SH = S4 / "shots" / sid; ORIG = S4 / "work-fix" / f"orig{sid}"; ORIG.mkdir(exist_ok=True)
    files = sorted(p for p in SH.glob("*.png") if not any(k in p.name for k in ("c4a", "c4c", "c5b")))  # fix1 drawings: made on patched bases
    for p in files:
        if not (ORIG / p.name).exists():
            shutil.copy2(p, ORIG / p.name)
    A0 = load(ORIG / files[0].name); H, W = A0.shape[:2]
    yy, xx = np.mgrid[:H, :W]
    disc = (((xx - cx) ** 2 + (yy - cy) ** 2) <= r * r) & (xx >= x0)
    Ec = A0.copy()
    Ec[cb[1]:cb[3], cb[0]:cb[2]] = np.asarray(Image.open(RAW / f"{name}.png").convert("RGB").resize(
        (cb[2] - cb[0], cb[3] - cb[1]), Image.LANCZOS)).astype(np.float32)
    ring = box(H, W, cb[0] + 6, cb[1] + 6, cb[2] - 6, cb[3] - 6) & ~disc & ~ndi.binary_dilation(disc, iterations=10)
    d, dx, dy = comp.best_shift(A0, Ec, ring, 8); Ec = comp.shift(Ec, dx, dy); Ec += (A0[disc] - Ec[disc]).mean(0) * 0
    m = ndi.binary_erosion(disc, iterations=3)          # the whole clock face (old hands gone), rim line hides the edge
    print(sid, "reg", (dx, dy, round(float(d), 1)), "matte", int(m.sum()))
    zone = disc
    for p in files:
        A = load(ORIG / p.name)
        own = ndi.binary_dilation(np.abs(A - A0).max(2) > 8, iterations=3) & zone   # her arm passing the clock edge
        if own.sum() > 400:
            print("  SKIP (something over the clock):", p.name, int(own.sum())); shutil.copy2(ORIG / p.name, p); continue
        save(p, blend(A, Ec, m & ~own, 1.5))
        if own.any():
            print("  kept own pixels:", p.name, int(own.sum()))
    sheet([A0, blend(A0, Ec, m, 1.5)], cb, CHK / f"fclock{sid}.png", 1.5)
