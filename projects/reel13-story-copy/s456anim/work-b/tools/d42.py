import sys; sys.path.insert(0,'.')
from s42 import *
cv = Image.new("RGB", (4 * 314, 558))
for i, (n, A) in enumerate([("a0", A2), ("i1", edit("i1.png")), ("i2", edit("i2.png"))]):
    d = np.abs(ndi.gaussian_filter(A, (3, 3, 0)) - ndi.gaussian_filter(CL, (3, 3, 0))).max(2)
    cv.paste(Image.fromarray(np.clip(d * 3, 0, 255).astype(np.uint8)).convert("RGB").resize((314, 558)), (i * 314, 0))
cv.paste(Image.fromarray(np.clip(CL + .5, 0, 255).astype(np.uint8)).resize((314, 558)), (3 * 314, 0))
cv.save(WB / "chk/d42b.png")
