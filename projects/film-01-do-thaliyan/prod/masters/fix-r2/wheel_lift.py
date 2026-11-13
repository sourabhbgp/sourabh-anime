# WHEEL: lift the lota 12 px with its own pixels so its base is on the mat (fix round 2, code only).
import sys; sys.path.insert(0,'.')
from fix_tools import *
from PIL import ImageDraw
from scipy import ndimage as ndi
cur=load('old-r2/WHEEL.png'); A=np.asarray(cur).astype(int)
pts=[(300,175),(457,158),(615,175),(627,205),(602,240),(592,275),(632,330),(652,420),(632,520),(582,592),(520,620),(360,620),(300,572),(266,480),(263,400),(288,320),(333,270),(323,240),(291,210)]
ss=4; big=Image.new('L',(1672*ss,941*ss),0)
ImageDraw.Draw(big).polygon([((840+x/6)*ss,(590+y/6)*ss) for x,y in pts],fill=255)
poly=np.asarray(big.resize((1672,941),Image.LANCZOS))>100
R,B=A[...,0],A[...,2]; lum=A.sum(2)/3
core=ndi.binary_dilation(poly,iterations=1)&((R-B>45)|(lum<75))
core=ndi.binary_fill_holes(ndi.binary_opening(core,iterations=1))
lab,n=ndi.label(core); core=lab==(np.bincount(lab.ravel())[1:].argmax()+1)
lota=ndi.binary_dilation(core,iterations=1)&ndi.binary_dilation(poly,iterations=2)   # keeps the outline
remove=ndi.binary_dilation(lota,iterations=2)
dy=12; cx=916
a=np.asarray(cur).copy(); C=np.asarray(cur)
yy,xx=np.where(remove)
for y,x in zip(yy,xx):
    if y>=677: a[y,x]=C[y,x+80]            # binding and cement: same rows, clean stretch to the right
    elif x<cx: a[y,x]=C[y,x-(x-878)-6- (x%10)] if False else C[y,max(x-78,0)]   # mat: same rows, clean mat to the left
    else: a[y,x]=C[y,x]                    # plate side: filled below
right=remove.copy(); right[677:]=False; right[:,:cx]=False
idx=ndi.distance_transform_edt(remove,return_distances=False,return_indices=True)
a[right]=C[idx[0][right],idx[1][right]]
a[677:689,878:956]=C[677:689,958:1036]   # front binding under the old base: one clean block from the right
blk=a.copy(); blk[689:700,870:964]=C[689:700,950:1044]   # cement under the old base, blended in softly
cm=np.zeros(remove.shape,bool); cm[689:700]=ndi.binary_dilation(remove,iterations=2)[689:700]
a=np.asarray(Image.composite(Image.fromarray(blk),Image.fromarray(a),Image.fromarray((cm*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.5)))).copy()
bg=Image.fromarray(a)
sm=bg.filter(ImageFilter.GaussianBlur(1.6))
bg=Image.composite(sm,bg,Image.fromarray((right*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1)))
new=np.roll(lota,-dy,0)
soft=Image.fromarray((new*255).astype('uint8')).filter(ImageFilter.GaussianBlur(0.5))
w=Image.composite(nudge(cur,0,-dy),bg,soft); w.save('WHEEL.png')
S=sys.argv[1]
w.crop((840,590,1080,710)).resize((1440,720),Image.LANCZOS).save(S+'e2.png')
w.crop((640,520,1140,760)).resize((1500,720),Image.LANCZOS).save(S+'e2w.png')
