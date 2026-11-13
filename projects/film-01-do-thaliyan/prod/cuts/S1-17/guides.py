"""S1-17 GIF approach, step 2: turn the 32 ChatGPT GIF frames (217 px, motion guide only) into pose guides in OUR framing:
figure cut from each GIF frame (difference from the GIF's own still background), scaled to our figure size about its
feet, pasted on the gen-W plate. Image 2 of every Codex edit."""
import numpy as np, cv2, sys
from PIL import Image
from scipy import ndimage as ndi
D='prod/cuts/S1-17/'
g=Image.open(D+'gif/guide2.gif'); F=[]
for i in range(g.n_frames): g.seek(i); F.append(np.asarray(g.convert('RGB'),np.float32))
F=np.stack(F)
W=np.asarray(Image.open('prod/cuts/g2/plates/gen-W.png').convert('RGB'),np.float32); K=np.asarray(Image.open(D+'K17.png').convert('RGB').resize((1672,941)),np.float32)
# where does the GIF crop sit in our frame? match GIF frame 1 against K17 (same picture it was made from) over scale
gray=lambda a: cv2.cvtColor(np.clip(a,0,255).astype(np.uint8),cv2.COLOR_RGB2GRAY)
best=None
for s in np.arange(3.6,4.8,0.02):
    t=cv2.resize(gray(F[0]),None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC)
    if t.shape[0]>941 or t.shape[1]>1672: continue
    r=cv2.matchTemplate(gray(K),t,cv2.TM_CCOEFF_NORMED); _,v,_,loc=cv2.minMaxLoc(r)
    if best is None or v>best[0]: best=(v,s,loc)
v,S,(OX,OY)=best; print('gif->frame scale %.2f offset %d,%d score %.3f'%(S,OX,OY,v))
# still background of the GIF: she never leaves her spot long enough for a plain median, so take, per pixel, whichever of
# four moments (seated, crouched, standing, at the door) is nearest to our own plate seen through the same crop
ref=cv2.resize(W[OY:OY+int(round(216*S)),OX:OX+int(round(217*S))],(217,216),interpolation=cv2.INTER_AREA)
RNG=((0,5),(10,12),(18,22),(29,32)); cands=np.stack([np.median(F[a:b],0) for a,b in RNG])
gb=lambda a: ndi.gaussian_filter(a,(2,2,0))
adj=[]
for c in cands:
    c2=c+(np.median(ref.reshape(-1,3),0)-np.median(c.reshape(-1,3),0)); adj.append(np.abs(gb(c2)-gb(ref)).sum(2))
idx=np.argmin(np.stack(adj),0); bg=np.take_along_axis(cands,idx[None,...,None],0)[0]
Image.fromarray(np.clip(bg,0,255).astype(np.uint8)).resize((868,864)).save(D+'gif/bg.png')
FIG=float(sys.argv[1]) if len(sys.argv)>1 else 0.82          # our figure size / GIF figure size (standing = 0.92 door, as K19)
out=[]
for i in range(len(F)):
    m=np.ones(F[i].shape[:2],bool)          # figure = differs from every OTHER moment's picture (seated, crouched, standing, at the door)
    for (a,b),c in zip(RNG,cands):
        if a-5<=i<b+5: continue
        m&=np.abs(ndi.gaussian_filter(F[i],(1,1,0))-ndi.gaussian_filter(c,(1,1,0))).max(2)>22
    m=ndi.binary_closing(m,iterations=2); lab,k=ndi.label(m); sz=ndi.sum(m,lab,range(1,k+1)); m=np.isin(lab,1+np.where(sz>120)[0])
    m=ndi.binary_closing(m,iterations=5); lab,k=ndi.label(m); sz=ndi.sum(m,lab,range(1,k+1)); m=ndi.binary_fill_holes(lab==1+int(np.argmax(sz))); ys,xs=np.where(m)
    y1=ys.max(); foot=xs[ys>y1-8]; fx=(foot.min()+foot.max())/2.0
    # figure cel at our resolution
    sc=S*FIG; x0,x1,y0=xs.min(),xs.max()+1,ys.min()
    cel=cv2.resize(np.clip(F[i][y0:y1+1,x0:x1],0,255).astype(np.uint8),None,fx=sc,fy=sc,interpolation=cv2.INTER_CUBIC).astype(np.float32)
    a=cv2.resize(m[y0:y1+1,x0:x1].astype(np.float32),None,fx=sc,fy=sc,interpolation=cv2.INTER_LINEAR); a=ndi.gaussian_filter(a,1.5)
    # feet stay where the GIF has them (x), on the same floor line (y)
    X=OX+fx*S; Y=OY+(y1+1)*S
    px=int(round(X-(fx-x0)*sc)); py=int(round(Y-cel.shape[0]))
    o=W.copy(); h,w=cel.shape[:2]; xa,ya=max(px,0),max(py,0); xb,yb=min(px+w,1672),min(py+h,941)
    aa=a[ya-py:yb-py,xa-px:xb-px,None]; o[ya:yb,xa:xb]=o[ya:yb,xa:xb]*(1-aa)+cel[ya-py:yb-py,xa-px:xb-px]*aa
    Image.fromarray(np.clip(o,0,255).astype(np.uint8)).save(D+'gif/G%02d.png'%(i+1)); out.append((i+1,px,py,w,h))
    print(i+1,'fig box',px,py,w,h)
import json; json.dump({'S':S,'OX':OX,'OY':OY,'FIG':FIG,'boxes':out},open(D+'gif/guides.json','w'))
sh=Image.new('RGB',(8*418,4*235))
for i in range(32): sh.paste(Image.open(D+'gif/G%02d.png'%(i+1)).resize((418,235)),((i%8)*418,(i//8)*235))
sh.save(D+'gif/guides-sheet.jpg',quality=88)
