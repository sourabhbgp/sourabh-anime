"""Shot 41: the bully's blink and look change moved 0.3 s later (his Telugu line ends at 85.61 s, inside it)."""
import te, render
from shots import SETS
from PIL import Image
fc = next(f for f in SETS["s4-41"] if f["name"] == "a")
mk = render.mask("s4-41", fc)
D = te.HI / fc["dir"]
for out, eyes, mouth in (("41-ab-half", "41-aclosed-half-e0-p", "41-aee-o-e0-p"), ("41-ab-closed", "41-aclosed-closed-e0-p", "41-aslight-o-e0-p")):
    Image.composite(Image.open(D / f"{mouth}-hd.png").convert("RGB"), Image.open(D / f"{eyes}-hd.png").convert("RGB"), mk).save(te.VIDEO / f"made/{out}-hd.png")
