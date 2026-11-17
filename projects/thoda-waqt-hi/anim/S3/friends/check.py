"""Check the FRIENDS patch on the real builder (build_slideshow_v5.py, faces patch + layers + walk on): every
talking/laughing frame of S3-06, S3-08a/b, S3-12, the friends' faces cropped from the FINAL frame (screen px) at 3x,
patched next to unpatched, with the time and the states printed. Also: nothing changes outside the friends' boxes.
Run (.venv-parler): python check.py [--fps 24|30]   -> work/strip-<fps>-<shot>.jpg, work/outside-<fps>.json"""
import importlib.util, json, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
fps = int(sys.argv[sys.argv.index("--fps") + 1]) if "--fps" in sys.argv else 24
sys.argv = ["build_slideshow_v5.py", "--fps", str(fps)]
spec = importlib.util.spec_from_file_location("bsv5", HERE.parent / "build_slideshow_v5.py")
B = importlib.util.module_from_spec(spec)
spec.loader.exec_module(B)
import friends as FR   # the same module object the builder installed (sys.path has HERE)

META = FR.META
RANGES = {"S3-06": (19.80, 22.78, ["B06", "A06"]), "S3-08": (29.40, 33.70, ["B08", "A08"]),
          "S3-12": (41.95, 45.45, ["B12"])}


def shot_of(t, plate0):
    for s in B.SHOTS:
        if s["plates"][0].startswith(plate0) and s["start"] - 0.4 <= t < s["end"] + 0.4:
            return s


def screen_box(s, t, face, pad):
    name = META[face]["plates"][0]
    ox, oy, bw, bh = B._inner(Image.open(B.FRAMES / f"{name}.png"))
    x, y, w, h = B.box_at(s, t)
    bx, by, S = META[face]["box"]
    def sc(px, py):
        return ((px - ox - bw * x / 100) / (bw * w / 100) * B.W, (py - oy - bh * y / 100) / (bh * h / 100) * B.H)
    x0, y0 = sc(bx - pad, by - pad)
    x1, y1 = sc(bx + S + pad, by + S + pad)
    return [int(round(v)) for v in (x0, y0, x1, y1)]


outside = {}
for key, (t0, t1, faces) in RANGES.items():
    rows = []
    for n in range(round(t0 * fps), round(t1 * fps)):
        t = n / fps
        s = shot_of(t, key)
        FR.ENABLED = True
        a = B.frame(t).astype(np.int16)
        FR.ENABLED = False
        b = B.frame(t).astype(np.int16)
        FR.ENABLED = True
        diff = np.abs(a - b).max(2) > 0
        allowed = np.zeros_like(diff)
        tiles = []
        for face in faces:
            pad = 14 if META[face]["box"][2] > 40 else 10
            x0, y0, x1, y1 = screen_box(s, t, face, pad)
            allowed[max(0, y0):y1, max(0, x0):x1] = True
            k = 3 if face.endswith("08") else 5
            ca = Image.fromarray(a[max(0, y0):y1, max(0, x0):x1].astype(np.uint8))
            cb = Image.fromarray(b[max(0, y0):y1, max(0, x0):x1].astype(np.uint8))
            ca = ca.resize((ca.width * k, ca.height * k), Image.LANCZOS)
            cb = cb.resize((cb.width * k, cb.height * k), Image.LANCZOS)
            t2 = Image.new("RGB", (ca.width + cb.width + 4, ca.height), "white")
            t2.paste(ca, (0, 0)); t2.paste(cb, (ca.width + 4, 0))
            ImageDraw.Draw(t2).text((4, 4), f"{t:.3f} {face} st={FR.state_at(face, t)}", fill=(255, 255, 0))
            tiles.append(t2)
        outside[f"{key}@{t:.3f}"] = int((diff & ~allowed).sum())
        H = max(x.height for x in tiles)
        row = Image.new("RGB", (sum(x.width for x in tiles) + 10 * len(tiles), H), "black")
        xx = 0
        for x in tiles:
            row.paste(x, (xx, 0)); xx += x.width + 10
        rows.append(row)
    # pages of 12 rows
    for p in range(0, len(rows), 12):
        page = rows[p:p + 12]
        Wd = max(r.width for r in page)
        im = Image.new("RGB", (Wd, sum(r.height + 4 for r in page)), "black")
        yy = 0
        for r in page:
            im.paste(r, (0, yy)); yy += r.height + 4
        im.save(HERE / "work" / f"strip-{fps}-{key}-{p // 12:02d}.jpg", quality=88)
    print(key, "frames", len(rows), flush=True)
bad = {k: v for k, v in outside.items() if v}
(HERE / "work" / f"outside-{fps}.json").write_text(json.dumps(dict(changed_outside=bad, frames=len(outside)), indent=1))
print("outside-box changes:", len(bad), "of", len(outside))
