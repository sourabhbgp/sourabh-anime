"""Shot 06 on the NEW plate (Sourabh picked art/s3/touch/opt-b.png, 2026-12-02): her LEFT hand (the near arm, the
same hand as opt-b) searches its way from her side to his cheek in about 1 s, the palm settles, a small thumb stroke,
"Thank you, beta." on her locked head, his eyes close (dry, gold eye on the visible side) and hold 1.4 s to the cut.
Every drawing = a Codex in-place edit of the plate (touchb/raw), cut with tight zone mattes (comp.patch);
outside the mattes the plate is untouched (write_seq asserts max diff 1).
Old drawings: art/s3/edits/pre-touchb/shots06/. Usage (repo root):
  .venv-parler/bin/python projects/reel13-story-copy/s3anim/touchb/build06.py [sheet.png]"""
import json
import os
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage as ndi

sys.path.insert(0, "projects/reel13-story-copy/s1anim/tools-b")
import comp  # noqa: E402

PR = Path("projects/reel13-story-copy/s3anim")
TB = PR / "touchb"
SH = PR / "shots/06"
PLATE = TB / "plate.png"
BOX = json.load(open(TB / "boxes.json"))
TMP = Path(tempfile.mkdtemp(prefix="touchb-"))
PP = TB / "p"
PP.mkdir(exist_ok=True)

EYE = [262, 742, 350, 806]                       # the boy's visible (gold) eye
MOUTH = [488, 708, 562, 760]                     # Maa's mouth
# her left arm: the hand on his cheek (below his eye), the forearm and elbow between them, the hanging arm at her side
ARMZ = [[185, 806, 360, 985], [185, 770, 262, 806], [300, 930, 470, 1140], [470, 930, 780, 1240],
        [560, 1040, 800, 1560]]
CHEEK = [[185, 806, 350, 985], [185, 770, 262, 806]]   # his cheek and ear under her hand (skin on skin: full patch)
THUMB = [[250, 806, 350, 915]]


def uncrop(edit, key):
    x0, y0, x1, y1 = BOX[key]
    B = Image.open(PLATE).convert("RGB").copy()
    B.paste(Image.open(edit).convert("RGB").resize((x1 - x0, y1 - y0), Image.LANCZOS), (x0, y0))
    p = TMP / f"u-{Path(edit).stem}.png"
    B.save(p)
    return str(p)


def rgba(p):
    return np.asarray(Image.open(p).convert("RGBA"), np.float32)


def over(base, layers):
    B = base.copy()
    for L in layers:
        a = L[..., 3:4] / 255
        B = B * (1 - a) + L[..., :3] * a
    return B


plate = np.asarray(Image.open(PLATE).convert("RGB"), np.float32)
H, W = plate.shape[:2]
LUM = np.array([0.299, 0.587, 0.114], np.float32)
FACEZ = comp.zone_mask(plate.shape, [[185, 770, 385, 1012]])
NOFACE = [[325, 880, 480, 1245], [185, 985, 480, 1245], [460, 920, 780, 1245], [560, 1040, 800, 1560]]


def skin(a):
    return (a @ LUM > 95) & (a[..., 0] - a[..., 2] > 45)


def toned(src):
    """a whole-frame edit scaled per channel to the plate on the boy's skin just around the face zone."""
    ring = ndi.binary_dilation(FACEZ, iterations=40) & ~FACEZ
    ring[:, 380:] = False
    ok = ring & skin(plate) & skin(src) & (np.abs(src - plate).max(2) < 40)
    g = np.median(plate[ok], 0) / np.maximum(np.median(src[ok], 0), 1)
    sk = ndi.gaussian_filter((skin(src) & (np.arange(W)[None, :] < 380)).astype(np.float32), 2)[..., None]
    return np.clip(src * (1 + (g - 1) * sk), 0, 255), g      # only his skin is scaled, never the background


def save_layer(rgb, alpha, name):
    p = PP / f"{name}.png"
    Image.fromarray(np.dstack([rgb, alpha * 255]).astype(np.uint8), "RGBA").save(p)
    return str(p)


def mask_from_diff(A, B, zone, thr, grow, feather):
    d = ndi.gaussian_filter(np.abs(A - B).max(2), 1.2)
    m = (d > thr) & zone
    m = ndi.binary_closing(m, iterations=3)
    m = ndi.binary_fill_holes(m)
    m = ndi.binary_opening(m, iterations=2)
    lab, n = ndi.label(m)
    if n:
        sizes = ndi.sum(m, lab, range(1, n + 1))
        m = np.isin(lab, 1 + np.where(sizes >= 150)[0])
    m = ndi.binary_dilation(m, iterations=grow)
    a = ndi.gaussian_filter(m.astype(np.float32), feather)
    zs = ndi.gaussian_filter(ndi.binary_erosion(zone, iterations=6).astype(np.float32), 3)
    return np.minimum(a, zs)                                     # soft at the zone edge, never a hard cut


NZ = comp.zone_mask(plate.shape, NOFACE)


def arm_skin(a):
    """her arm (skin and the bangles) inside the arm zones: skin colour, filled, largest parts."""
    m = skin(a) | ((a[..., 0] > 120) & (a[..., 1] < 90)) | ((a[..., 1] > 90) & (a[..., 0] < 90))   # + red/green bangles
    m = ndi.binary_opening(m & NZ, iterations=2)
    m = ndi.binary_fill_holes(ndi.binary_closing(m, iterations=4))
    lab, n = ndi.label(m)
    if n:
        sizes = ndi.sum(m, lab, range(1, n + 1))
        m = np.isin(lab, 1 + np.where(sizes >= 400)[0])
    return m


PLATE_ARM = arm_skin(plate)


def arm_matte(E):
    """the edit's own arm plus where the plate's arm was (revealed: the edit's background there), soft edge."""
    m = ndi.binary_dilation(arm_skin(E), iterations=3) | ndi.binary_dilation(PLATE_ARM, iterations=7)
    wz = comp.zone_mask(plate.shape, [[335, 900, 440, 1040]])   # the plate's wrist and bangles: every leftover
    wd = (ndi.gaussian_filter(np.abs(E - plate).max(2), 1.2) > 22) & wz
    m |= ndi.binary_dilation(ndi.binary_fill_holes(ndi.binary_closing(wd, iterations=3)), iterations=7)
    a = ndi.gaussian_filter(m.astype(np.float32), 1.5)
    zs = ndi.gaussian_filter(ndi.binary_erosion(NZ, iterations=6).astype(np.float32), 3)
    return np.minimum(a, zs)


# ONE clean (hand-free) cheek for every state where her hand is off his face: L1's, tone-matched to the plate,
# laid only where the plate's hand is (the hand outline is the seam, so no box and no jaw wobble between drawings)
CLEAN, g = toned(np.asarray(Image.open(TB / "raw/L1.png").convert("RGB").resize((W, H), Image.LANCZOS),
                            np.float32))
print("clean cheek gain", np.round(g, 3))
HANDZ = FACEZ.copy()
HANDZ[:806, 262:] = False                            # never his eye
HANDZ[:, 365:] = False                               # the boy only; the arm patch does the rest
FM = mask_from_diff(plate, CLEAN, HANDZ, 26, 5, 2.5)
CLEAN_L = save_layer(CLEAN, FM, "clean-cheek")

ARM = {"cheek": plate}
LAYERS = [CLEAN_L]                                # every patch file, for the outside-matte check
for k in ["L1", "L1b", "L2", "L3", "L4", "L5", "thumb"]:
    src = TB / f"raw/{k}.png"
    if not src.exists():
        print("missing", src)
        continue
    if k in ("L1", "L1b", "L2", "L3"):
        E = np.asarray(Image.open(src).convert("RGB").resize((W, H), Image.LANCZOS), np.float32)
        ps = [save_layer(E, arm_matte(E), k)]      # her arm only: her blouse and saree stay the plate's
        ps.append(CLEAN_L)
        hm = mask_from_diff(E, CLEAN, FACEZ & ~(np.arange(W)[None, :] < 0), 30, 2, 1.2)   # this drawing's own hand
        if hm.max() > 0:
            ps.append(save_layer(E, hm, f"{k}-hand"))
        LAYERS += ps
        ARM[k] = over(plate, [rgba(p) for p in ps])
        continue
    if k == "thumb":
        ps = [comp.patch(str(PLATE), str(src), THUMB, str(PP / "thumb.png"), full=True, feather=3)]
    else:
        ps = [comp.patch(str(PLATE), str(src), ARMZ, str(PP / f"{k}.png"), thr=18, grow=6),
              comp.patch(str(PLATE), str(src), CHEEK, str(PP / f"{k}-cheek.png"), full=True, feather=4)]
    LAYERS += ps
    ARM[k] = over(plate, [rgba(p) for p in ps])
M = {}
for m in ["slight", "aa", "ee", "o"]:
    src = TB / f"raw/m{m}.png"
    if src.exists():
        M[m] = rgba(comp.patch(str(PLATE), uncrop(src, "maa"), [MOUTH], str(PP / f"m-{m}.png"), thr=14, grow=4,
                               feather=2))
        LAYERS.append(str(PP / f"m-{m}.png"))
E = {}
for e in ["half", "closed"]:
    src = TB / f"raw/b{e}.png"
    if src.exists():
        E[e] = rgba(comp.patch(str(PLATE), uncrop(src, "boy"), [EYE], str(PP / f"b-{e}.png"), thr=14, grow=4,
                               feather=2))
        LAYERS.append(str(PP / f"b-{e}.png"))

# (time, layer, state, beat). Shot 19.05-22.5 (timing-s3.json). "Thank you, beta" 19.6-20.26, bangles 19.30.
EV = [(19.05, "arm", "L1", "her left hand hangs at her side"), (19.05, "mouth", "closed", ""),
      (19.05, "eye", "open", ""),
      (19.217, "arm", "L1b", "elbow bends, the hand lifts (bangles 19.30)"),
      (19.383, "arm", "L2", "hand rising between them, palm up"),
      (19.543, "arm", "L3", "searching just in front of his jaw"),
      (19.717, "arm", "L4", "fingertips find his cheek"),
      (19.877, "arm", "L5", "palm settling"),
      (20.01, "arm", "cheek", "palm on his cheek (plate)"),
      (19.543, "mouth", "slight", "Th-"), (19.643, "mouth", "aa", "-a(nk)"), (19.81, "mouth", "slight", "-nk"),
      (19.877, "mouth", "o", "you"), (20.01, "mouth", "ee", "be-"), (20.143, "mouth", "slight", "-t-"),
      (20.21, "mouth", "aa", "-ta"), (20.343, "mouth", "slight", "tail"),
      (20.443, "mouth", "closed", "warm closed smile (plate), held"),
      (20.65, "arm", "thumb", "thumb strokes his cheek"), (20.917, "arm", "cheek", "thumb back"),
      (20.85, "eye", "half", "his eyes close into her hand"), (21.083, "eye", "closed", "closed to the cut (1.4 s)")]
END = 22.5
EV.sort(key=lambda e: e[0])
state, entries = {}, []
for t, layer, s, beat in EV:
    if (layer == "arm" and s not in ARM) or (layer == "mouth" and s != "closed" and s not in M) \
            or (layer == "eye" and s != "open" and s not in E):
        continue
    state[layer] = s
    key = (state.get("arm"), state.get("mouth"), state.get("eye"))
    if entries and abs(entries[-1][0] - t) < 1e-6:
        entries[-1] = (t, key, "; ".join(b for b in (entries[-1][2], beat) if b))
    else:
        entries.append((t, key, beat))

allowed = np.zeros(plate.shape[:2], bool)
for p in LAYERS:
    allowed |= rgba(p)[..., 3] > 0
for p in SH.glob("06-*.png"):
    p.unlink()
seq, made, imgs = [], set(), {}
for t, (arm, mouth, eye), beat in entries:
    name = f"06-{arm}-{mouth}-{eye}.png"
    if name not in made:
        L = ([M[mouth]] if mouth != "closed" else []) + ([E[eye]] if eye != "open" else [])
        im = np.uint8(np.clip(over(ARM[arm], L) + 0.5, 0, 255))
        bad = (np.abs(im.astype(np.int16) - plate.astype(np.int16)).max(2) > 1) & ~allowed
        assert not bad.any(), f"{name}: {int(bad.sum())} px changed outside the mattes"
        Image.fromarray(im).save(SH / name)
        imgs[name] = im
        made.add(name)
    seq.append({"img": name, "from": t, "beat": beat})
json.dump(seq, open(SH / "seq.json", "w"), indent=1)
ts = [e["from"] for e in seq] + [END]
print("drawings", len(made), "entries", len(seq), "min hold frames",
      min(round((b - a) * 30) for a, b in zip(ts, ts[1:])))
for e in seq:
    print(e["from"], e["img"], e["beat"])
if len(sys.argv) > 1:                             # contact sheet of the reach (crop around the arm and faces)
    names = list(dict.fromkeys(e["img"] for e in seq))
    crops = [Image.fromarray(imgs[n]).crop((150, 560, 820, 1560)).resize((335, 500)) for n in names]
    cols = 6
    sheet = Image.new("RGB", (335 * cols, 500 * ((len(crops) + cols - 1) // cols)))
    for i, c in enumerate(crops):
        sheet.paste(c, (335 * (i % cols), 500 * (i // cols)))
    sheet.save(sys.argv[1])
