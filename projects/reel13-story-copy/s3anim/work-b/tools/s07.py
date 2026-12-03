"""Shot 07 (37.37-41.6), from the dark doorway: the boy's dark soft-focus head and shoulder with the backpack (one
Codex drawing from behind, darkened and blurred, moved as a whole figure on twos) crosses the foreground left to
right 37.4-38.9; the near door at the left swings a little inward on the squeak (door1 at 38.6, held; door2 drawn but unused: too big a swing and a second wood texture;
the plate with only the door region left of its new edge from the Codex door edit); her slow blink about 40.2 (eyes
only, crop edits). python s07.py check|build"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from b import *  # noqa
from PIL import ImageFilter

O = WB / "out07"
P = plate("S3-07a")
T = json.load(open(S3 / "timing-s3.json"))
SH = [s for s in T["shots"] if s["id"] == "07"][0]
T0 = SH["start"]

# ---- door: plate + the edit's door left of its new edge
def door(n, edge):
    E, info = align_full(P, load(O / f"{n}.png"), box(400, 300, 900, 1500), 10)
    print(f"  {n}: {info}")
    return blend(P, E, XX < edge, 1.2)
D1, D2 = door("door1", 215), door("door2", 266)

# ---- her blink (eyes only)
CB = (600, 680, 760, 840)
EZ = ell(669, 756, 31, 12)
RING = box(625, 765, 720, 800) & ~ndi.binary_dilation(EZ, iterations=4)
def eye(n, base):
    F, info = crop_edit(P, O / f"e-{n}.png", CB, RING, 6)
    print(f"  e-{n}: {info}")
    return blend(base, F, EZ, 1.2)

# ---- the silhouette: dark, backlit, soft focus
S = Image.open(O / "sil.png").convert("RGBA")
SCALE = 0.88
S = S.resize((int(S.width * SCALE), int(S.height * SCALE)), Image.LANCZOS)
rgb = np.asarray(S.convert("RGB"), np.float32)
al = np.asarray(S.split()[3], np.float32) / 255
lum = rgb.mean(2)
rim = np.clip((lum - 120) / 80, 0, 1)[..., None]                 # keep only the thin warm rim bright
dark = rgb * 0.22 + rgb * 0.45 * rim
pad = 30
big = np.zeros((S.height + 2 * pad, S.width + 2 * pad, 4), np.float32)
big[pad:-pad, pad:-pad, :3] = dark * al[..., None]
big[pad:-pad, pad:-pad, 3] = al
SIL = Image.fromarray(np.uint8(np.clip(np.dstack([big[..., :3], big[..., 3:] * 255]) + .5, 0, 255)), "RGBA")
SIL = SIL.filter(ImageFilter.GaussianBlur(7))                     # premultiplied blur (soft focus, close to the lens)
SA = np.asarray(SIL, np.float32)
SRGB, SAL = SA[..., :3], SA[..., 3] / 255
ys, xs = np.nonzero(SAL > 0.05)
FX0, FX1 = xs.min(), xs.max()                                     # figure's horizontal extent in its own canvas
TOP = 640                                                         # head top at about y 670 in the frame


def with_sil(base, x):
    """figure's left edge at frame x (whole figure moved, premultiplied over the base)"""
    out = base.copy()
    ox = int(round(x - FX0)); oy = TOP
    h, w = SAL.shape
    x0, y0 = max(0, ox), max(0, oy)
    x1, y1 = min(W, ox + w), min(H, oy + h)
    if x1 <= x0 or y1 <= y0:
        return out
    a = SAL[y0 - oy:y1 - oy, x0 - ox:x1 - ox][..., None]
    c = SRGB[y0 - oy:y1 - oy, x0 - ox:x1 - ox]
    out[y0:y1, x0:x1] = out[y0:y1, x0:x1] * (1 - a) + c
    return out


D = {"07-plate": P.copy(), "07-door1": D1, "07-door2": D2}
D["07-half"] = eye("half", D1); D["07-closed"] = eye("closed", D1)
FW = FX1 - FX0
X_START, X_END = 20, W + 10                                       # left edge: figure mostly in frame at the start, gone by 38.9
SQUEAK = [x["t"] for x in T["sfx"] if "door" in x["what"] and "close to camera" in x["what"]][0]
CROSS = (T0, round(T0 + 1.5, 3))                               # he is out of frame 1.5 s after the cut (the reference)
BLINK = round(T0 + 2.2, 3)
TL = []
n = int(round((CROSS[1] - CROSS[0]) * 15))                        # on twos
for i in range(n + 1):
    t = CROSS[0] + i * 2 / 30
    u = i / n
    x = X_START + (X_END - X_START) * (u ** 1.15)                 # a little faster as he passes the lens
    base = "07-plate" if t < SQUEAK - 1e-3 else "07-door1"
    name = f"07-s{i:02d}"
    D[name] = with_sil(D[base], x)
    TL.append((name, round(t, 3)))
last = TL[-1][1]
TL.append(("07-door1", round(max(last + 2 / 30, CROSS[1]), 3)))
# door changes inside the crossing are baked into the silhouette frames (base switches at 38.5 and 38.7)
TL += [("07-half", BLINK), ("07-closed", round(BLINK + .067, 3)), ("07-half", round(BLINK + .2, 3)), ("07-door1", round(BLINK + .3, 3))]
for k in ("07-door1", "07-door2"):
    assert_local(P, D[k], XX < 275, k)
assert_local(D1, D["07-half"], EZ, "07-half")

if __name__ == "__main__":
    if sys.argv[1] == "check":
        names = ["07-s00", "07-s06", "07-s12", "07-s18", "07-door2"]
        strip([D[k] for k in names], None, (0, 0, W, H), 0.3, WB / "c07s.png")
        strip([D[k] for k in ("07-door2", "07-half", "07-closed")], None, (620, 720, 720, 800), 5, WB / "c07e.png")
        strip([D[k] for k in ("07-plate", "07-door1", "07-door2")], None, (0, 0, 420, 1672), 0.5, WB / "c07d.png")
    else:
        seq = write_shot("07", D, TL); print(len(seq), "entries", len({k for k, _ in TL}), "drawings")
