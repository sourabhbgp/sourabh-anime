"""Room layers from art/bedroom-night.png (941x1672), written at 2x film size (2160x3840) so zooms stay sharp.

  room.png       the room with the bed and the door leaf painted out (wall, skirting, floor lines continued)
  bed-back.png   the whole bed (headboard, pillow, mattress, footboard, its floor shadow)
  bed-front.png  only the footboard and its two posts (goes in front of the blanket)
  door.png       the door leaf, so it can swing a little on its hinge (right edge)
Run from showcase/video with the .venv-parler python.
"""
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi

SRC = "../art/bedroom-night.png"
W2, H2 = 2160, 3840
im = Image.open(SRC).convert("RGB")
a = np.array(im).astype(np.int16)
H, W = a.shape[:2]
yy, xx = np.mgrid[0:H, 0:W]

# ---- row fill colour: what the wall / skirting / floor looks like on each row away from the furniture
fill = np.zeros((H, 3), np.int16)
for y in range(H):
    cand = np.concatenate([a[y, 0:150], a[y, 905:936]])
    dark = cand[cand.max(axis=1) < 140]                                        # wall, skirting, floor, lines (not light)
    if y < 1215:                                                               # right strip is door / frame up there
        c2 = a[y, 0:150]
        dark = c2[c2.max(axis=1) < 140]
    fill[y] = np.median(dark, axis=0) if len(dark) > 8 else fill[y - 1]
fillimg = np.repeat(fill[:, None, :], W, axis=1)

# ---- bed mask: everything in the bed's box that is not the row's background colour
diff = np.abs(a - fillimg).max(axis=2)
box = (xx > 150) & (xx < np.where(yy < 1200, 700, 740)) & (yy > 940) & (yy < 1515)
m = (diff > 14) & box
lab, n = ndi.label(m)
sizes = ndi.sum(m, lab, range(1, n + 1))
bed = lab == (1 + int(np.argmax(sizes)))
bed = ndi.binary_fill_holes(bed)
bed = ndi.binary_dilation(bed, iterations=2)
bed_a = ndi.gaussian_filter(bed.astype(np.float32), 0.8)
bed_a = np.clip((bed_a - 0.25) / 0.5, 0, 1)

fin = ((xx - 197) ** 2 + (yy - 1305) ** 2 < 43 ** 2) | ((xx - 702) ** 2 + (yy - 1305) ** 2 < 43 ** 2)
front = bed & ((yy >= 1313) | fin)
front_a = bed_a * np.clip(ndi.gaussian_filter(front.astype(np.float32), 0.8) * 2 - 0.5, 0, 1)

# ---- door leaf: wood and outline right of the light gap
quad_top = 628 - (xx - 757) * (65 / 171)          # top edge slants up to the right
quad_bot = 1172 + (xx - 757) * (52 / 171)
inq = (xx >= 757) & (xx <= 929) & (yy >= quad_top - 6) & (yy <= quad_bot + 6)
r, g, b = a[..., 0], a[..., 1], a[..., 2]
woody = (r > b + 8) & (r < 235)                    # brown wood, dark brown outline, knob (not the yellow light)
darkline = (a.max(axis=2) < 60) & (r >= b)
dm = inq & (woody | darkline) & ~((r > 200) & (g > 170))
lab, n = ndi.label(dm)
sizes = ndi.sum(dm, lab, range(1, n + 1))
door = lab == (1 + int(np.argmax(sizes)))
door = ndi.binary_fill_holes(door)
door = ndi.binary_dilation(door, iterations=2) & (xx >= 755) & (xx <= 929)
door_a = np.clip((ndi.gaussian_filter(door.astype(np.float32), 0.8) - 0.25) / 0.5, 0, 1)
door_a[:, 929:] = 0

# ---- room with both painted out
room = a.copy()
hole = ndi.binary_dilation(bed, iterations=3)
room[hole] = fillimg[hole]
dh = ndi.binary_dilation(door, iterations=3) & (xx >= 755) & (xx <= 929)
gapcol = a[:, 751:755].mean(axis=1).astype(np.int16)        # the light in the gap, row by row
gaprow = np.repeat(gapcol[:, None, :], W, axis=1)
room[dh] = gaprow[dh]
# keep the door's hinge side solid: beyond ~45 px of opening nothing is ever revealed, so paint that part dark wood
far = dh & (xx > 815)
room[far] = (70, 38, 26)


def save(arr, alpha, name):
    rgb = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB")
    if alpha is None:
        out = rgb.resize((W2, H2), Image.LANCZOS)
    else:
        al = Image.fromarray((alpha * 255).astype(np.uint8), "L")
        out = Image.merge("RGBA", (*rgb.split(), al)).resize((W2, H2), Image.LANCZOS)
    out = out.filter(ImageFilter.UnsharpMask(radius=2.2, percent=60, threshold=2))
    out.save("assets/" + name, optimize=True)
    print(name, out.size)


save(room, None, "room.png")
save(a, bed_a, "bed-back.png")
save(a, front_a, "bed-front.png")
save(a, door_a, "door.png")
print("bed px", int(bed.sum()), "door px", int(door.sum()))
