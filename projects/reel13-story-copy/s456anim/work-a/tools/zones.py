import numpy as np
from scipy import ndimage as ndi
from a61 import *
P = {c: plate(c) for c in "abcd"}
A, B, C, D = P["a"], P["b"], P["c"], P["d"]
def dm(a, b, thr=24):
    d = np.abs(P[a] - P[b]).max(2) > thr
    return ndi.binary_opening(d)
_u = dm("a", "b") | dm("a", "c") | dm("a", "d") | dm("b", "d") | dm("b", "c")
MZ = ell(455, 876, 40, 22)            # lower face zone: the whole plate mouth + skin margin
UP = ndi.binary_fill_holes(ndi.binary_closing(ndi.binary_dilation(_u, iterations=6), iterations=8)) & ~ndi.binary_dilation(MZ, iterations=4)
BROWZ = UP & (YY < 778)
EYEZ = UP & (YY >= 778)
