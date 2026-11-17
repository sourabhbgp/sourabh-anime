"""fixq 2026-11-18: friend B's closed mouth in S3-08a/b (QA-FULL-FINAL #2) from a Codex features-only edit.
Codex redrew the jaw too, so only the mouth is taken: the pixels inside the old mouth area (friends B08_AREA, grown a
little) that lie inside the PLATE's face (right of the plate's own profile outline); in the lip-line rows the paste
reaches the profile itself so the line and the lip notch meet the outline (Codex's profile matches the plate's there
within 1 px). Head, eyes, outline below and above: the plate's pixels. Writes ../../mouths/B08-0-v5g.png (v5g points state 0 there; B08-0.png stays v5f)."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = Path(__file__).resolve().parent
S3 = HERE.parents[2]
sys.path.insert(0, str(S3 / "friends"))
import make_mouths as M                                       # noqa: E402

V = sys.argv[1] if len(sys.argv) > 1 else "v2"
CX, CY, CS = 690, 820, 260                                    # the crop sent to Codex (plate px), 1254 px square
BOX = (744, 980, 52)
plate = np.asarray(Image.open(S3 / "plates-qa23" / "S3-08a.png").convert("RGB"), np.float32)
cod = np.asarray(Image.open(HERE / f"B08-closed-codex-{V}.png").convert("RGB").resize((CS, CS), Image.LANCZOS),
                 np.float32)
x0, y0, s = BOX
reg_p = plate[y0:y0 + s, x0:x0 + s]
reg_c = cod[y0 - CY:y0 - CY + s, x0 - CX:x0 - CX + s]

# the plate's profile: first face column per row (skin or the outline just left of it)
prof = {}
for y in range(y0, y0 + s):
    row = plate[y, 720:800]
    skin = (row[:, 0] - row[:, 2] > 60) & (row.sum(1) > 380)
    i = np.argmax(skin) if skin.any() else 79
    prof[y] = 720 + int(i)
LINE_ROWS = range(992, 1005)                                  # the lip line and notch rows (Codex profile = plate's)

# mask: the old mouth area grown 3 px, right of the plate profile (+0 in the line rows, +2 below/above)
m = Image.new("L", (s, s), 0)
ImageDraw.Draw(m).polygon([(x - x0, y - y0) for x, y in M.B08_AREA], fill=255)
m = m.filter(ImageFilter.MaxFilter(7))
m = np.asarray(m, np.float32) / 255
for yy in range(s):
    y = y0 + yy
    lim = prof[y] - x0 + (-2 if y in LINE_ROWS else 2)
    m[yy, :max(0, lim)] = 0
m = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8)), np.float32)[..., None] / 255
# edge of the box: no change at the border so the patch blends
m[:1] = m[-1:] = 0
m[:, :1] = m[:, -1:] = 0
# colour: Codex's skin is a touch lighter; match it to the plate by the median offset on skin outside the mouth area
outside = np.asarray(Image.new("L", (s, s), 0), np.float32)
o = Image.new("L", (s, s), 0)
ImageDraw.Draw(o).polygon([(x - x0, y - y0) for x, y in M.B08_AREA], fill=255)
far = np.asarray(o.filter(ImageFilter.MaxFilter(11)), np.float32) == 0
skinp = (reg_p[..., 0] - reg_p[..., 2] > 60) & (reg_p.sum(-1) > 380) & far
off = np.median((reg_p - reg_c)[skinp], 0)
print("skin px", int(skinp.sum()), "offset", off)
reg_c = reg_c + off
rgba = np.concatenate([reg_c, m * 255], -1)
out = S3 / "friends" / "mouths" / "B08-0-v5g.png"
Image.fromarray(np.clip(rgba + 0.5, 0, 255).astype(np.uint8), "RGBA").save(out)
print("wrote", out, "mask px", int((m > 0.5).sum()))
