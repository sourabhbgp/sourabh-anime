"""Shot 19 entry hands (fix round 2): Codex drew h0b/h01b at ~0.7x the h1 hand; cut the hand tightly against the
alone drawing, then scale the hand patch 1.35x about the bottom-left corner (where the arm comes from)."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import comp  # noqa: E402
D = HERE.parent / "shots/19"
K = 1.35


def scaled(raw, zone, out):
    comp.patch(D / "raw/alone-comp.png", D / f"raw/{raw}.png", zone, out, grow=5, feather=2, edge=True)
    from scipy import ndimage as ndi
    q = np.asarray(Image.open(out), np.float32)
    E = q[..., :3]
    skin = (E[..., 0] > 150) & (E[..., 0] > E[..., 2] + 45)
    skin = ndi.binary_fill_holes(ndi.binary_closing(skin, iterations=2))
    hand = ndi.binary_dilation(skin, iterations=3)          # + the dark outline
    q[..., 3] *= ndi.gaussian_filter(hand.astype(np.float32), 1.0)
    im = Image.fromarray(np.uint8(q), "RGBA")
    W, H = im.size
    # scale about (0, H): output (x, y) <- input (x / K, H - (H - y) / K)
    a = 1 / K
    im = im.transform((W, H), Image.AFFINE, (a, 0, 0, 0, a, H - H * a), Image.BICUBIC)
    im.save(out)


scaled("h0b", [[0, 1440, 300, 1672]], D / "p/h0.png")
scaled("h01b", [[0, 1420, 340, 1672]], D / "p/h01.png")
