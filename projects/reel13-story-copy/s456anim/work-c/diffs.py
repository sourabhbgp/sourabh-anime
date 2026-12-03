import numpy as np
from PIL import Image
from scipy import ndimage as ndi
B="board/frames/"
L=lambda n: np.asarray(Image.open(B+n+".png").convert("RGB"),np.int16)
for a,b in [("S4-01a","S4-01b"),("S4-01b","S4-01c"),("S4-01a","S4-01c"),("S4-03a","S4-03b")]:
    A,Bb=L(a),L(b); print(a,b,A.shape,Bb.shape)
    d=np.abs(A-Bb).max(2)>20
    d=ndi.binary_opening(d,iterations=1)
    lab,n=ndi.label(ndi.binary_dilation(d,iterations=8))
    for i,s in enumerate(ndi.find_objects(lab)):
        sz=(lab[s]==i+1).sum()
        if sz>1500: print("  box x",s[1].start,s[1].stop,"y",s[0].start,s[0].stop,"px",sz)
    print("  total maxdiff px >20:",d.sum(), " >3 anywhere:", (np.abs(A-Bb).max(2)>3).sum())
