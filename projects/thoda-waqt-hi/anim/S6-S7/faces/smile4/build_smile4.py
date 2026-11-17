"""v4 item d + e (build67b): S6-04b's warm open smile (features only, head locked) and the new lids.
Fits each Codex edit (raw/) onto its crop (faces/fit.py's fit/place), then pastes ONLY the changed features through a
fixed feathered mask inside feature ellipses (eyes + brows, mouth), tone-matched (composite.shade_match).
  smile : raw/him64b-smile-t1.png -> S6-04b-v4.png (the new plate) + crops him64b-v4.png / -1024.png
  lids  : raw/him64b-lid{half,closed}.png (from the NEW crop) -> states/him64b-{half,closed}.png (the a > b blink)
          raw/mumP5-{half,closed}.png -> states/mumP5-lid{half,closed}.png (her one slow blink on P5)
Run: .venv-parler/bin/python build_smile4.py [smile|lids]"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as nd
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import fit as F            # noqa: E402
import composite as CP     # noqa: E402
PL = HERE.parents[3] / "board" / "frames" / "S6-04b.png"
PICK = "him64b-smile-t1"


def fitted(crop_png, raw_png):
    crop = np.asarray(Image.open(crop_png).convert("RGB"), np.float32)
    raw = Image.open(raw_png).convert("RGB")
    e, sc, dx, dy = F.fit(crop, raw)
    print(Path(raw_png).stem, "fit err", round(e, 2), "scale", round(sc, 3), "shift", dx, dy)
    return crop, F.place(raw, crop.shape[0], sc, dx, dy)


def mask(crop, ed, ells, thr=14, grow=4, blur=2.2):
    s = crop.shape[0]
    yy, xx = np.mgrid[0:s, 0:s].astype(np.float32)
    reg = np.zeros((s, s), bool)
    for cx, cy, rx, ry in ells:
        reg |= ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2 <= 1
    dd = nd.gaussian_filter(np.abs(CP.gray(ed) - CP.gray(crop)), 1.2)
    core = (dd > thr) & reg
    lab, n = nd.label(core)
    if n:
        sz = nd.sum(np.ones_like(core, float), lab, range(1, n + 1))
        core = np.isin(lab, np.where(sz >= 10)[0] + 1)
    core = nd.binary_fill_holes(nd.binary_closing(core, np.ones((5, 5)), iterations=2))
    m = nd.binary_fill_holes(nd.binary_dilation(core, iterations=grow) & reg)
    return np.clip(nd.gaussian_filter(m.astype(np.float32), blur) * 1.15, 0, 1)


def paste(crop, ed, a):
    ed = CP.shade_match(crop, ed)
    return crop * (1 - a[..., None]) + ed * a[..., None]


def rgba(comp, a):
    return Image.fromarray(np.dstack([comp, a * 255]).clip(0, 255).astype(np.uint8), "RGBA")


def smile():
    crop, ed = fitted(HERE / "him64b.png", HERE / "raw" / f"{PICK}.png")
    # crop px (260): eyes + brows band, mouth
    a = mask(crop, ed, [(130, 72, 128, 42), (158, 170, 68, 34)])
    comp = paste(crop, ed, a)
    Image.fromarray((a * 255).astype(np.uint8)).save(HERE / "work" / "mask-smile.png")
    pl = np.asarray(Image.open(PL).convert("RGB"), np.float32).copy()
    pl[370:630, 270:530] = comp
    Image.fromarray(pl.clip(0, 255).astype(np.uint8)).save(HERE / "S6-04b-v4.png")
    c = Image.fromarray(comp.clip(0, 255).astype(np.uint8))
    c.save(HERE / "him64b-v4.png")
    c.resize((1024, 1024), Image.LANCZOS).save(HERE / "him64b-v4-1024.png")
    Image.fromarray(np.concatenate([crop, comp], 1).clip(0, 255).astype(np.uint8)).resize((1040, 520), Image.LANCZOS).save(
        HERE / "work" / "smile-before-after.png")
    print("S6-04b-v4.png written; mask px", int((a > 0.5).sum()))


def lids():
    for face, crop_png, ells, out in (
            ("him64b", HERE / "him64b-v4.png", [(130, 74, 128, 34)], "him64b-{}.png"),
            ("mumP5", HERE / "mumP5.png", [(110, 97, 42, 28), (44, 141, 34, 28)], "mumP5-lid{}.png")):
        for st in ("half", "closed"):
            raw = HERE / "raw" / (f"{face}-lid{st}.png" if face == "him64b" else f"{face}-{st}.png")
            if not raw.exists():
                print("missing", raw.name)
                continue
            crop, ed = fitted(crop_png, raw)
            a = mask(crop, ed, ells, thr=12, grow=5)
            comp = paste(crop, ed, a)
            rgba(comp, a).save(HERE / "states" / out.format(st))
            Image.fromarray(np.concatenate([crop, comp], 1).clip(0, 255).astype(np.uint8)).resize(
                (crop.shape[0] * 6, crop.shape[0] * 3), Image.LANCZOS).save(HERE / "work" / f"lids-{face}-{st}.png")
            print("states/" + out.format(st), "mask px", int((a > 0.5).sum()))


if __name__ == "__main__":
    what = sys.argv[1:] or ["smile", "lids"]
    if "smile" in what:
        smile()
    if "lids" in what:
        lids()
