import sys; sys.path.insert(0, '.')
from s44 import *
names = list(dict.fromkeys(n for n, _, _ in TL))
cols = 6
tw, th = 420, 400
cv = Image.new("RGB", (cols * tw, ((len(names) + cols - 1) // cols) * (th + 20)), "white")
from PIL import ImageDraw
dr = ImageDraw.Draw(cv)
for i, n in enumerate(names):
    im = Image.fromarray(np.clip(D[n] + .5, 0, 255).astype(np.uint8)).crop((200, 600, 620, 1000))
    x, y = (i % cols) * tw, (i // cols) * (th + 20)
    cv.paste(im, (x, y + 20)); dr.text((x + 4, y + 4), n, fill="black")
cv.save(WB / "chk/c44-all.png")
