"""Lean-smooth composite: the clean drawings C1..C6 (Codex clean-ups of rough/R1..R6) laid on the LOCKED plate P599.
Per drawing only two kinds of pixels are not P599's:
  limb     = his head/neck and her left forearm + hand (the rough's own sprite masks, grown 14 px)  -> drawing k
  revealed = what P599's head and forearm hide (rough/R-mask, H-mask)                                -> ONE source, drawing 1
             (where drawing 1's own limbs cover it: drawing k)
  .venv-parler/bin/python compose.py [pick]     pick = six letters, the candidate per drawing, e.g. aabaab (default a)
Out: comp/D1..D6.png (+ comp/D7.png from the chain), comp/lock.json, comp/sheet.jpg
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage as ndi

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import track                                   # noqa: E402
from chain import shift_of, HERFACE            # noqa: E402

GROW = 14
ARM_GROW = 34          # Codex draws her forearm a little thicker than the paste-up: take the whole arm from the drawing


def load(p):
    im = Image.open(p).convert("RGB")
    if im.size != (941, 1672):                 # Codex sometimes returns 941x1671
        im = im.resize((941, 1672), Image.LANCZOS)
    return np.asarray(im, np.float32)


def mask(p, thr=20):
    return np.asarray(Image.open(p).convert("L")) > thr


def soft(m, s=1.5):
    return np.clip(ndi.gaussian_filter(m.astype(np.float32), s), 0, 1)[..., None]


def limb(k):
    head = mask(HERE / "rough" / f"head-mask-{k}.png")
    spr = head
    m = ndi.binary_dilation(head, iterations=GROW)
    hf = np.zeros_like(m)
    hf[HERFACE[1]:HERFACE[3], HERFACE[0]:HERFACE[2]] = True
    return (m & ~hf) | (ndi.binary_dilation(spr, iterations=3) & hf)


def cloth(a):
    """His navy t-shirt or its yellow collar (not hair, not skin, not her maroon/pink)."""
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    navy = (b - r > 12) & (b > g) & (r < 110) & (b < 150)
    yellow = (r > 150) & (g > 105) & (b < 90) & (r - g < 95) & (g - b > 60)
    return navy | yellow


def keep_shirt(d, p599, lm):
    """Inside a limb matte, where the drawing shows his shirt or collar and the plate has shirt or collar there too,
    the plate's pixels win: the collar and shoulder line stay the locked plate's right up to his neck."""
    m = lm & cloth(d) & cloth(p599)
    m = ndi.binary_closing(ndi.binary_opening(m, iterations=1), iterations=2)
    return m


def skin(a):
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    sk = (r > 165) & (g > 95) & (g < 205) & (b > 40) & (b < 160) & (r > g) & (g > b) & (r - b > 55)
    gold = (r > 150) & (g > 105) & (b < 90) & (g - b > 60)                 # her bangles
    return sk | gold


def arm_zone(d, p599, k):
    """Her whole bare left arm, tight: its skin in the drawing and in the plate (the plate's forearm has to go)."""
    box = np.zeros(d.shape[:2], bool)
    box[560:1085, 560 if k > 3 else 380:900] = True
    box[440:800, 640:] = False                    # her face, neck and collarbone: always the plate's
    m = (skin(d) | skin(p599)) & box
    m = ndi.binary_closing(ndi.binary_opening(m, iterations=1), iterations=4)
    seed = ndi.binary_dilation(mask(HERE / "rough" / f"arm-mask-{k}.png"), iterations=10)
    p7 = ndi.binary_dilation(mask(HERE / "rough" / "arm-mask-6.png"), iterations=10)      # the plate's arm (as D7's)
    lab, n = ndi.label(m)
    keep = np.unique(lab[(seed | p7) & m])
    m = np.isin(lab, keep[keep > 0])
    return (ndi.binary_dilation(ndi.binary_fill_holes(m), iterations=7) | ndi.binary_dilation(seed, iterations=2)) & box


def main(pick):
    p599 = load(HERE / "P599.png")
    rev = ndi.binary_dilation(mask(HERE / "rough" / "R-mask.png") | mask(HERE / "rough" / "H-mask.png"), iterations=6)
    draws, limbs, info = {}, {}, {}
    for k in range(1, 7):
        d = load(HERE / "draw" / f"C{k}{pick[k - 1]}.png")
        r = load(HERE / "rough" / f"R{k}.png")
        dx, dy, peak = shift_of(r, d)
        if (dx, dy) != (0, 0) and abs(dx) < 12 and abs(dy) < 12:
            d = np.roll(d, (dy, dx), (0, 1))
        draws[k], limbs[k] = d, limb(k)
        tr, td = track.measure(Image.open(HERE / "rough" / f"R{k}.png")), track.measure(Image.fromarray(d.astype(np.uint8)))
        info[k] = dict(cand=pick[k - 1], shift=[dx, dy], head_vs_rough=[round(td["x"] - tr["x"], 1), round(td["y"] - tr["y"], 1)],
                       diff_vs_rough_outside=round(float(np.abs(d - r).max(2)[~(limbs[k] | rev)].mean()), 2))
    (HERE / "comp").mkdir(exist_ok=True)
    tiles = []
    rev0 = rev.copy()
    neck = np.zeros_like(rev)
    neck[655:885, 240:560] = True                 # his neck and the whole collar ring: one piece with the head
    hf = np.zeros_like(rev)
    hf[HERFACE[1]:HERFACE[3], HERFACE[0]:HERFACE[2]] = True
    for k in range(1, 7):
        d = draws[k]
        # ONE source per frame inside the zone (his head + neck, her forearm + hand, what the plate's head and arm
        # hide); everything outside is the plate. No third source: three sources left seams at the collar.
        rhead = mask(HERE / 'rough' / 'R-mask.png')
        zone = limbs[k] | ((ndi.binary_dilation(rhead, iterations=6) | neck) & ~hf) | arm_zone(d, p599, k)
        zone = ndi.binary_closing(zone, iterations=8)
        z = soft(ndi.binary_dilation(zone, iterations=2), 3.0)
        out = p599 * (1 - z) + d * z
        limbs[k] = zone
        im = Image.fromarray(np.clip(out + 0.5, 0, 255).astype(np.uint8))
        im.save(HERE / "comp" / f"D{k}.png")
        touched = ndi.binary_dilation(limbs[k], iterations=24)
        info[k]["max_diff_to_P599_outside"] = float(np.abs(out - p599).max(2)[~touched].max())
        info[k]["touched_pct"] = round(float(touched.mean() * 100), 2)
        Image.fromarray((touched * 255).astype(np.uint8)).save(HERE / "comp" / f"touched-D{k}.png")
        info[k]["head"] = track.measure(im)
        tiles.append(im.crop((150, 380, 790, 1100)))
    for n in ("D7",):
        tiles.append(Image.open(HERE / "comp" / "D7.png").convert("RGB").crop((150, 380, 790, 1100)))
    tiles.append(Image.open(HERE / "P599.png").convert("RGB").crop((150, 380, 790, 1100)))
    s = Image.new("RGB", (480 * 4, 540 * 2))
    for i, t in enumerate(tiles):
        s.paste(t.resize((480, 540), Image.LANCZOS), ((i % 4) * 480, (i // 4) * 540))
    s.save(HERE / "comp" / f"sheet-{pick}.jpg", quality=92)
    json.dump(info, open(HERE / "comp" / "lock.json", "w"), indent=1)
    for k, v in info.items():
        print(k, json.dumps(v))


if __name__ == "__main__":
    main((sys.argv[1] if len(sys.argv) > 1 else "aaaaaa").ljust(6, "a"))
