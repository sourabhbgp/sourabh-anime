"""open-empty plate (crop space), base figure, and the 3x2 leaf sheet template."""
import sys; sys.path.insert(0,'prod/cuts/S1-29'); from s29 import *
from PIL import Image
P=L.load(T+'cplate.png'); X=L.load(T+'base-reg.png'); m=L.load(T+'base-m2.png')[...,0]/255
OPEN=[2146,123,3002,1612]
hole=ndi.binary_dilation(m>0.3,iterations=14); low=np.zeros_like(hole); low[1480:]=True
hole|=ndi.binary_dilation((m>0.3)&low,iterations=60)&low
E0=rowfill(X,hole); E1=E0.copy(); sm=ndi.gaussian_filter(E0,(5,0,0)); up_=hole&~low; E1[up_]=sm[up_]
EP=P.copy(); x0,y0,x1,y1=OPEN; EP[y0:y1,x0:x1]=E1[y0:y1,x0:x1]; L.save(EP,T+'openplate.png')
full=L.paste(EP,X,m); L.save(full,T+'base-full.png')
a,b,c,d=2080,1440,3060,1680; L.save(np.vstack([EP[b:d,a:c],full[b:d,a:c]]),T+'chk-bot2.png')
# ---- template: region of the MASTER around the door, 6 cells 417x626 (+2 px gaps), scale 626/560
R=(1228,160,1601,720)                                   # master px, 373x560
def cell(src):                                          # src in crop space -> cell image
    bx=cbox(*R); im=Image.fromarray(np.clip(src[bx[1]:bx[3],bx[0]:bx[2]],0,255).astype(np.uint8)); return im.resize((417,626),Image.LANCZOS)
S=Image.new('RGB',(1254,1254),'white'); e=cell(EP)
for i in range(6): S.paste(e,((i%3)*419-(1 if i%3==2 else 0),(i//3)*628))
S.save(D+'leaf-template.png'); cell(P).save(D+'ref-closed.png'); cell(full).save(D+'ref-open.png')
