"""guide.py: the 9:16 picture of S6-4 as a rough: the locked head in its place, flat blocks where the body is still missing. frame px (1080 wide) = (src + 40, src - 28) * .703 + (0, 288)"""
import numpy as np, cv2
SC,OX,OY=.703,40.,288/.703-28                      # frame = (src + (OX,OY)) * SC
def M(w): k=w/1080*SC; return np.float32([[k,0,OX*k],[0,k,OY*k]])
if __name__=='__main__':
    W,H=941,1672; f=W/1080; ref=cv2.imread('c/ref.png'); f0=cv2.imread('c/f0.png'); src=ref.copy(); src[:760]=f0[:760]   # head of step 0; shoulders of s1-t2 (same near side)
    bg=np.median(ref[5:60,900:1240].reshape(-1,3),0); g=np.full((H,W,3),bg,np.uint8); KU,DK,INK=(204,182,174),(150,128,122),(25,20,20)
    P=lambda L:np.int32([(x*f,y*f) for x,y in L])
    body=P([(105,1010),(95,1200),(80,1500),(70,1925),(700,1925),(640,1500),(620,1150)]); cv2.fillPoly(g,[body],KU); cv2.polylines(g,[body],True,INK,3,cv2.LINE_AA)
    m=cv2.warpAffine(src,M(W),(W,H),flags=cv2.INTER_AREA,borderValue=(0,0,0)); a=cv2.warpAffine(np.full(src.shape[:2],255,np.uint8),M(W),(W,H)); a[:, int(622*f):]*=(np.arange(H)[:,None]<830*f).astype(np.uint8); d=np.abs(m.astype(int)-bg).max(2)
    keep=(a>250); g[keep]=np.where((np.arange(H)[:,None,None]<1150*f)|(d[...,None]>14),m,g)[keep]
    cv2.line(g,(0,0),(0,0),INK)
    arm=P([(622,888),(700,893),(800,930),(905,985),(960,1010),(935,1215),(860,1190),(720,1130),(622,1090)]); cv2.fillPoly(g,[arm],KU); cv2.polylines(g,[arm],False,INK,3,cv2.LINE_AA)
    cuff=P([(905,975),(965,1000),(940,1225),(872,1205)]); cv2.fillPoly(g,[cuff],DK); cv2.polylines(g,[cuff],True,INK,3,cv2.LINE_AA)
    fo=P([(962,1025),(1085,1060),(1085,1215),(945,1190)]); cv2.fillPoly(g,[fo],(112,176,255)); cv2.polylines(g,[fo],True,INK,3,cv2.LINE_AA)
    cv2.line(g,tuple(P([(250,1100)])[0]),tuple(P([(262,1925)])[0]),INK,2,cv2.LINE_AA)
    cv2.imwrite('c/guide.png',g)
    d=cv2.imread('../frames/S6-3-06.png'); cv2.imwrite('c/ref-sleeve.png',cv2.resize(d[850:2400,150:1350],None,fx=.75,fy=.75,interpolation=cv2.INTER_AREA))
