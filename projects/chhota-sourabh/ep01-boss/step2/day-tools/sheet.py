import sys
from PIL import Image
out, files = sys.argv[1], sys.argv[2:]
ims = [Image.open(f).convert("RGB") for f in files]
W = max(i.width for i in ims)
ims = [i.resize((W, round(i.height * W / i.width))) if i.width != W else i for i in ims]
sh = Image.new("RGB", (W, sum(i.height for i in ims) + 4 * len(ims)), "white")
y = 0
for i in ims:
    sh.paste(i, (0, y)); y += i.height + 4
sh.thumbnail((1500, 2000)); sh.save(out)
