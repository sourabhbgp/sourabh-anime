import sys, numpy as np
from PIL import Image
F="board/frames/"
for a,b in [("S1-02a","S1-02b"),("S1-03a","S1-03b"),("S1-06a","S1-06b"),("S1-07a","S1-07b"),("S1-07b","S1-07c"),("S1-08a","S1-08b")]:
    A=np.asarray(Image.open(F+a+".png").convert("L"),np.float32); B=np.asarray(Image.open(F+b+".png").convert("L"),np.float32)
    d=np.abs(A-B)>25
    ys,xs=np.nonzero(d)
    # coarse grid of diff fraction
    g=d[:1664,:936].reshape(13,128,9,104).mean((1,3))
    print(a,b,"frac",d.mean().round(3))
    for r in g: print(" ".join(f"{int(v*99):2d}" for v in r))
