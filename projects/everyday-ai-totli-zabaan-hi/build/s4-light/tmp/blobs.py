import sys, os, numpy as np, cv2
H = "/Users/sourabh/Desktop/sourabh-anime/projects/everyday-ai-totli-zabaan-hi/build/s4-light"; sys.path.insert(0, f"{H}/../s1-light"); import reg
exec(open(f"{H}/diffcheck.py").read().split("pairs =")[0].replace("os.path.dirname(os.path.abspath(__file__))", repr(H)))
pairs=[("N-MASTER","N-MASTER-BL"),("STR","STR-BL"),("CRY-A","CRY-A-BL"),("CRY-A","CRY-B"),("LOOK-A2","LOOK-BL"),("LOOK-A2","LOOK-B"),("LOOK-A2","SWL-0"),("LOOK-A2","SWL-A"),("LOOK-A2","SWL-B"),("REACH-A","REACH-B"),("TIP-A2","TIP-B2"),("BELL-HAND-A","BELL-HAND-B"),("BELL-HAND-A","BELL-HAND-C")]
for a,b in pairs:
    A=load(a); Bm=load(b); M,_,_=reg.sift_sim(Bm,A); W=reg.warp(Bm,M,(941,1672))
    d=np.abs(cv2.GaussianBlur(W,(0,0),2).astype(np.float32)-cv2.GaussianBlur(A,(0,0),2).astype(np.float32)).mean(2)
    m=(d>18).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8))
    n,l,st,c=cv2.connectedComponentsWithStats(m)
    bl=sorted([tuple(s) for s in st[1:] if s[4]>150],key=lambda s:-s[4])[:6]
    print(a,b,[(x,y,x+w,y+h,ar) for x,y,w,h,ar in bl])
