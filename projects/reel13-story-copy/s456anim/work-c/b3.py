"""Shot 43: B3 = S4-03b's bully on the 03a base, with 03a's tiffin stack (rigid, same size) slid 47 px left and 03b's
picture-right hand laid back over it. python b3.py"""
import sys
sys.path.insert(0, "projects/reel13-story-copy/s456anim/work-c")
from cw import *
PA, PB3 = load(FR("03a")), load(FR("03b"))
BOXM = np.load(WC / "p/boxmask.npy")
DX = -47
UZ = boxm(420, 560, 941, 1050)


def skin(E, zone):
    r, g, b = E[..., 0], E[..., 1], E[..., 2]
    s = (r > 170) & (g > 105) & (g < 215) & (b > 50) & (b < 170) & (r - b > 70) & zone
    s = ndi.binary_opening(s, iterations=1); s = ndi.binary_closing(s, iterations=3); s = ndi.binary_fill_holes(s)
    lab, n = ndi.label(s)
    if n:
        sz = ndi.sum(s, lab, range(1, n + 1)); s = np.isin(lab, 1 + np.where(sz > 300)[0])
    return ndi.binary_dilation(s, iterations=2) & zone   # include the ink outline


def put_box(A, dx, hand_src=None, hand_zone=None):
    """the 03a box moved whole by dx (no warp, no scale); hand_src skin laid back over it"""
    Bx = comp.shift(PA, -dx, 0)
    M = comp.shift(BOXM.astype(np.float32)[..., None], -dx, 0)[..., 0] > 0.5
    out = blend(A, Bx, M, 1.0)
    if hand_src is not None:
        hm = skin(hand_src, hand_zone) & ndi.binary_dilation(M, iterations=3)
        out = blend(out, hand_src, hm, 1.0)
    return out, M


def make_b3():
    M = diffm(PA, PB3, UZ, thr=18, grow=10, close=8, minsz=400)
    M = ndi.binary_fill_holes(M)
    A = blend(PA, PB3, M, 3.0)
    A, BM = put_box(A, DX, PB3, boxm(800, 900, 941, 1030))
    return A, M | BM


if __name__ == "__main__":
    A, M = make_b3()
    save(WC / "p/B3.png", A)
    np.save(WC / "p/B3mask.npy", M)
    c = np.concatenate([PB3[560:1120, 380:941], A[560:1120, 380:941], PA[560:1120, 380:941]], 1)
    save(WC / "chk/B3.png", c)
