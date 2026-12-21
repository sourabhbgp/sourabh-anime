"""layers.py: out/*.png -> layers/ (2x of the master, 1882x3344; film window = middle 1/1.10) and out/plate.png (S6-1-01)."""
from lib import *; import os
os.makedirs('layers',exist_ok=True); T='/private/tmp/claude-501/s/254018834301/scratchpad/'
b=C.load('out/base.png'); pl=C.load('p2x.png')
g=cv2.bilateralFilter(b.clip(0,255).astype(np.uint8),7,25,5); m=np.zeros((H+2,W+2),np.uint8)
FAR=833*2
for x,y in [(600,200),(20,400),(520,500),(900,560),(20,560),(520,630),(900,632),(520,700),(520,800),(910,700),(910,800),(20,640),(20,700),(20,800),(362,760),(362,820),(480,632),(480,700),(480,800),(545,820),(60,800),(50,632),(500,740),(925,632)]:
    if not m[y*2+1,x*2+1]: cv2.floodFill(g.copy(),m,(x*2,y*2),0,(5,)*3,(5,)*3,4|cv2.FLOODFILL_MASK_ONLY|(255<<8))
bg=m[1:-1,1:-1]>0; bg[FAR:]=False; fg=(~bg).astype(np.uint8); fg[FAR:]=0
line=np.zeros_like(fg); line[616*2:650*2]=1; line[730*2:742*2]=1                   # skirting and tile lines left over between the people
op=cv2.morphologyEx(fg,cv2.MORPH_OPEN,np.ones((13,13),np.uint8)); n,l,st,_=cv2.connectedComponentsWithStats(op); keep=np.isin(l,[i for i in range(1,n) if st[i,4]>20000]).astype(np.uint8); near=cv2.dilate(keep,np.ones((25,25),np.uint8)); fg=fg*near; fg[line>0]=(fg*cv2.dilate(op*keep,np.ones((5,5),np.uint8)))[line>0]
body=np.zeros((H,W),np.uint8); cv2.fillPoly(body,[np.int32(np.float32([(670,498),(700,478),(722,497),(780,492),(822,515),(850,540),(872,610),(886,700),(884,835),(566,835),(566,690),(587,630),(605,575),(640,522)])*2)],1); fg|=body; fg[FAR:]=0
fg[:, :]=cv2.morphologyEx(fg,cv2.MORPH_CLOSE,np.ones((3,3),np.uint8))
hair=np.zeros((H,W),np.uint8); cv2.fillPoly(hair,[np.int32(np.float32([(600,860),(606,835),(622,812),(650,795),(690,785),(730,782),(770,788),(800,802),(820,826),(832,850),(832,870),(600,870)])*2)],1)
dk=((b.max(2)<98)&(hair>0)).astype(np.uint8); dk[1700:]=hair[1700:]; dk=cv2.morphologyEx(dk,cv2.MORPH_CLOSE,np.ones((11,11),np.uint8)); dk=cv2.morphologyEx(dk,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); n,l,st,_=cv2.connectedComponentsWithStats(dk); hair=(l==1+np.argmax(st[1:,4])).astype(np.uint8)
xs=np.arange(W)[None].repeat(H,0); fg[FAR:FAR+8]=fg[FAR-1]; papa=fg*(xs<520*2)*(1-hair); mum=fg*(xs>=520*2)*(1-hair)
bed=np.zeros((H,W),np.uint8); bed[FAR+4:]=1; bed|=hair&fg
# hand and ball: skin and ball colours, ink edge with them
r,gg,bb=b[...,0],b[...,1],b[...,2]; z=np.zeros((H,W),np.uint8); cv2.fillPoly(z,[np.int32(np.float32([(214,850),(222,812),(262,796),(300,800),(330,845),(340,885),(328,930),(312,950),(290,972),(262,975),(232,965),(212,935),(208,890)])*2)],1)
warm=((r-bb>45)&(z>0)).astype(np.uint8); warm=cv2.morphologyEx(warm,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8)); n,l,st,_=cv2.connectedComponentsWithStats(warm); warm=(l==1+np.argmax(st[1:,4])).astype(np.uint8); hand=cv2.dilate(warm,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)))
arm=np.zeros((H,W),np.uint8); cv2.fillPoly(arm,[np.int32(np.float32([(150,826),(212,858),(222,858),(236,822),(262,800),(290,808),(300,812),(300,826)])*2)],1); arm=arm*(xs<296*2); papa|=arm
sm=lambda a:cv2.GaussianBlur(a.astype(np.float32),(0,0),.9)
def put(n,im,a): cv2.imwrite(f'layers/{n}.png',np.dstack([im[...,::-1].clip(0,255),sm(a)*255]).astype(np.uint8),[cv2.IMWRITE_PNG_COMPRESSION,3])
# empty room: the master's own wall where nobody stands, the clean drawing behind the people, the clean quilt
free=(1-cv2.dilate(papa|mum|bed,np.ones((31,31),np.uint8))).astype(np.float32); free[1345*2:]=1; k=lambda i:cv2.GaussianBlur(i,(0,0),60,borderType=cv2.BORDER_REPLICATE)
d=k((b-pl)*free[...,None])/(k(free)[...,None]+2e-2); plate=pl+d; print('room against master, free places: median %.1f, 95%% %.1f'%tuple(np.percentile(np.abs(plate-b).max(2)[free>0],[50,95]))); C.save(plate,'out/plate.png')
for y0,y1 in ((600,660),(820,850),(1335,1362),(1412,1430)):                          # do the long edges meet? shift in master pixels at the free right side
    c0,c1=(900,935) if y0<800 else (905,935); r=[np.abs(np.diff(i[y0*2:y1*2,c0*2:c1*2].mean((1,2)))) for i in (b,plate)]; print('edge',y0,'shift',(int(r[0].argmax())-int(r[1].argmax()))/2)
under=b.copy(); hm=cv2.GaussianBlur(cv2.dilate((hand|arm)*(np.arange(H)[:,None]>=FAR+10).astype(np.uint8),np.ones((9,9),np.uint8)).astype(np.float32),(0,0),2)[...,None]; under=under*(1-hm)+pl*hm
put('papa',b,papa); put('mummy',b,mum); put('hand-ball',b,hand); put('bed-girl',under,bed)
# proof: layers back over the plate = the master
o=plate.copy()
for n in ('mummy','papa','bed-girl','hand-ball'): i=cv2.imread(f'layers/{n}.png',-1).astype(np.float32); a=i[...,3:]/255; o=o*(1-a)+i[...,2::-1]*a
e=np.abs(o-b).max(2); print('rebuilt against master: over 40 of 255 in %.3f %% of the picture'%(100*(e>40).mean()))
v=[plate]+[np.full_like(b,(255,0,255))*(1-cv2.imread(f'layers/{n}.png',-1)[...,3:]/255.)+cv2.imread(f'layers/{n}.png',-1)[...,2::-1]*(cv2.imread(f'layers/{n}.png',-1)[...,3:]/255.) for n in ('papa','mummy','bed-girl','hand-ball')]
C.save(np.hstack([cv2.resize(i[1100//2:2800],(640,int(640*(2800-550)/W)),interpolation=cv2.INTER_AREA) for i in v]),T+'l.png')
