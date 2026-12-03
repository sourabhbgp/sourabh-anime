"""Shot 06: head locked (plate head and hair); only the eye changes (Codex face-crop edits pasted in one eye zone,
brow, hair, nose and lips stay the plate): eyes down -> up to the rain, a slow blink, the eye wells in two stages
(wet line, then the plate's held-back tear) with the second inside a slow blink. python s06.py check|build"""
import sys, numpy as np
from PIL import Image
from scipy import ndimage as ndi
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); from a import *
O = WA / "out06"
P6 = plate("S2-06a")
CB = (300, 820, 600, 1120)
EZ = ell(430, 943, 54, 33) | ell(398, 968, 20, 20)      # eye + the plate tear bead under it
RING = box(320, 980, 560, 1100) & ~ndi.binary_dilation(EZ, iterations=6)     # cheek, nose, ear below the eye
D = {}
for s in ("down", "mid", "dry", "closed", "wet1", "wet2closed"):
    F, info = crop_edit(P6, O / f"{s}.png", CB, RING, 8); print(s, info)
    D["06-" + s] = blend(P6, F, EZ, 2.0)
D["06-plate"] = P6.copy()
TL = [("06-down", 19.53), ("06-mid", 19.9), ("06-dry", 20.233),
      ("06-mid", 21.767), ("06-closed", 21.867), ("06-mid", 22.033), ("06-dry", 22.133),
      ("06-wet1", 23.3), ("06-wet2closed", 24.533), ("06-plate", 24.767)]
if sys.argv[1] == "check":
    tiles = [Image.fromarray(np.clip(D[n], 0, 255).astype(np.uint8)).crop((360, 870, 510, 1000)).resize((450, 390), Image.LANCZOS)
             for n in ("06-down", "06-mid", "06-dry", "06-closed", "06-wet1", "06-wet2closed", "06-plate")]
    c = Image.new("RGB", (456 * len(tiles), 390), "red")
    for i, t in enumerate(tiles): c.paste(t, (i * 456, 0))
    c.save(WA / "c06.png")
else:
    seq = write_shot("06", D, TL); print(len(seq), "entries")
