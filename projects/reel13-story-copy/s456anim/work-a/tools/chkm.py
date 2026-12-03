import sys; sys.path.insert(0, 'tools')
from zones import *
from PIL import Image
RINGM = box(380, 840, 540, 930) & ~ndi.binary_dilation(MZ, iterations=5) & ~box(300, 880, 470, 1040)
names = [n for n in sys.argv[1:] if (WA / f"out/m-{n}.png").exists()]
tiles = []
for base in (B, D):
    row = []
    for n in ["plate"] + names:
        X = base.copy()
        if n != "plate":
            F, info = crop_edit(A, WA / f"out/m-{n}.png", FB, RINGM, 10); print(n, info)
            X = blend(X, F, MZ, 2.0)
        im = Image.fromarray(np.clip(X + .5, 0, 255).astype(np.uint8))
        z = im.crop((395, 845, 515, 905)).resize((360, 180), Image.LANCZOS)
        ph = im.resize((360, 640), Image.LANCZOS).crop((120, 270, 240, 360)).resize((240, 180), Image.NEAREST)
        t = Image.new("RGB", (600, 180)); t.paste(z, (0, 0)); t.paste(ph, (360, 0)); row.append(t)
    tiles.append(row)
out = Image.new("RGB", (600 * len(tiles[0]), 180 * 2), "red")
for r, row in enumerate(tiles):
    for k, t in enumerate(row):
        out.paste(t, (k * 600, r * 180))
out.save("chk/mouths.png"); print(names)
