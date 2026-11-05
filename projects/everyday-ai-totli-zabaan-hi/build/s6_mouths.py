"""Scene 6 G1: mouth state plates. Warps the 4 sheet cells onto each plate (build/s6/align.json), soft mask on mouth+chin only,
colour matched on a ring. Writes build/s6/state-<K>-<i>.png (2x plate with state i) and dbg-<K>.png."""
import cv2, numpy as np, json
U='build/up-s6/'; OUT='build/s6/'
AL=json.load(open(OUT+'align.json'))
# plate name, mouth centre (2x px), limit ellipse (axes, angle), states that use the plate's own mouth
PL={'T3':('T3-toddler',(890,1590),(150,120),0,[]),
    'T4':('T4-mummy',(1000,1790),(190,140),-12,[]),
    'T7':('T7-lean',(1030,1927),(170,120),-10,[0]),
    'T5':('T5-sits',(1085,1481),(80,58),-15,[])}   # T5 borrows T4's sheet (same woman, similar angle)
SRC={'T5':'T4'}
def make(K):
    pn,(mx,my),ax,ang,own=PL[K]
    P=cv2.imread(U+pn+'.png').astype(np.float32); H,W=P.shape[:2]
    lim=np.zeros((H,W),np.uint8); cv2.ellipse(lim,(mx,my),ax,ang,0,360,255,-1)
    cells=[]
    for i in range(4):
        C=cv2.imread(U+'m%s-%d.png'%(SRC.get(K,K),i)).astype(np.float32)
        cells.append(cv2.warpAffine(C,np.float32(AL[K][i]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE))
    # mouth pixels = where the drawn mouths differ (plate vs each used cell, cells vs each other), inside the limit
    use=[i for i in range(4) if i not in own]
    d=np.zeros((H,W),np.float32)
    lum=lambda a: cv2.GaussianBlur(cv2.cvtColor(a,cv2.COLOR_BGR2GRAY),(0,0),2)
    for i in use:
        d=np.maximum(d,np.abs(lum(cells[i])-lum(P)))
        for j in use: d=np.maximum(d,np.abs(lum(cells[i])-lum(cells[j])))
    m=((d>28)&(lim>0)).astype(np.uint8)
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(41,41) if K!='T5' else (17,17)))
    # keep the biggest blob (the mouth)
    n,lab,st,_=cv2.connectedComponentsWithStats(m); 
    if n>1: m=(lab==1+np.argmax(st[1:,cv2.CC_STAT_AREA])).astype(np.uint8)
    m=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(45,45) if K!='T5' else (21,21)))
    m=np.minimum(m*255,lim).astype(np.float32)/255
    a=cv2.GaussianBlur(m,(0,0),9 if K!='T5' else 4)
    ring=(cv2.dilate((a>.01).astype(np.uint8),np.ones((41,41),np.uint8))>0)&(a<.01)
    outs=[]
    for i in range(4):
        if i in own: S=P.copy()
        else:
            c=cells[i].copy()
            # low-frequency colour match: smooth (plate - cell) measured on the ring, filled inward
            diff=(P-c)*ring[...,None]; wgt=ring.astype(np.float32)
            num=cv2.GaussianBlur(diff,(0,0),60); den=cv2.GaussianBlur(wgt,(0,0),60)[...,None]
            c+=num/np.maximum(den,1e-4)
            S=P*(1-a[...,None])+c*a[...,None]
        S=np.clip(S,0,255).astype(np.uint8); outs.append(S)
        cv2.imwrite(OUT+'state-%s-%d.png'%(K,i),S)
    cv2.imwrite(OUT+'mask-%s.png'%K,(a*255).astype(np.uint8))
    R=230 if K!='T5' else 110; x0,y0=mx-R,my-R
    crop=lambda im: im[y0:my+R,x0:mx+R]
    dm=crop(P.astype(np.uint8)).copy(); dm[...,2]=np.maximum(dm[...,2],crop((a*255).astype(np.uint8)))
    cv2.imwrite(OUT+'dbg-%s.png'%K,np.hstack([dm]+[crop(o) for o in outs]))
import sys
for K in (sys.argv[1:] or PL): make(K)
