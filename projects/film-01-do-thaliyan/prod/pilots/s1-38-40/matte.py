"""Character matte for FF-base: background = pixels that match the plate OR are soft like the blurred plate, joined to
the top/left/right borders; plus enclosed pockets that match the plate. Writes CHAR-base.png (RGBA, 3344x1882)."""
from PIL import Image
import numpy as np
from scipy import ndimage as ndi
A=np.asarray(Image.open('FF-base-x2.png').convert('RGB').resize((3344,1882),Image.LANCZOS),np.float32)
B=np.asarray(Image.open('BG-FF.png').convert('RGB'),np.float32)
d=ndi.gaussian_filter(np.abs(A-B).max(2),1.2)
hf=np.abs(A-ndi.gaussian_filter(A,(4,4,0))).max(2)
smooth=ndi.maximum_filter(hf,7)<9
cand=(d<26)|(smooth&(d<75))
lab,n=ndi.label(cand)
seed=np.zeros_like(cand); seed[0,:]=1; seed[:,0]=1; seed[:1480,-1]=1
ids=np.unique(lab[seed&cand]); ids=ids[ids>0]
bg=np.isin(lab,ids)
pk,m=ndi.label((d<18)&smooth&~bg)
sz=ndi.sum(np.ones_like(d),pk,np.arange(1,m+1))
com=np.array(ndi.center_of_mass(np.ones_like(d),pk,np.arange(1,m+1)))
ok=(sz>300)&(com[:,1]>2640)
bg|=np.isin(pk,np.arange(1,m+1)[ok])
# picture-left hair fringe: the edit redrew the soft jamb a little darker, so pockets of it between the loose strands
# do not match the plate. There, anything soft and not hair-dark is background (the solid bun core is protected).
L=A[...,0]*.3+A[...,1]*.59+A[...,2]*.11
core=ndi.binary_dilation(ndi.binary_opening(L<62,iterations=6),iterations=30)
box=np.zeros_like(bg); box[:1330,:1420]=True
bg|=box&~core&(ndi.maximum_filter(hf,5)<10)&(L>62)
char=~bg
char=ndi.binary_opening(char,iterations=1)
# shoulders: cut at the ink line. The soft-background test stops a few px short of a strong outline and leaves a
# strip of the edit's plate riding with her (CHECK Q10). From the background, step inward through anything that is
# not ink, at most 16 px: it stops on the outline. Body only (the hair edge keeps its own rule).
zone=np.zeros_like(char); zone[1440:,:]=True; zone[1440:1620,2560:3000]=False
ink=L<95
grow=~char
for _ in range(16):
    grow=grow|(ndi.binary_dilation(grow)&char&~ink&zone)
char=char&~(grow&zone)
al=np.clip((ndi.gaussian_filter(char.astype(np.float32),1.5)-0.15)/0.7,0,1)
Image.fromarray(np.dstack([A,al*255]).astype(np.uint8),'RGBA').save('CHAR-base.png')
Image.fromarray((al*255).astype(np.uint8)).save('CHAR-alpha.png')
M=np.zeros_like(A); M[...]=(255,0,255)
Image.fromarray((A*al[...,None]+M*(1-al[...,None])).astype(np.uint8)).resize((1672,941)).save('chk/onmagenta.png')
c=A*al[...,None]+B*(1-al[...,None])
Image.fromarray(c.astype(np.uint8)).save('chk/comp-plate.png')
print('char frac',char.mean(),'max comp-vs-edit diff outside char', np.abs(c-A)[~char].max())

q=Image.open('chk/onmagenta.png')
Im=Image.fromarray((A*al[...,None]+M*(1-al[...,None])).astype(np.uint8))
Im.crop((900,500,1900,1500)).save('chk/m-left.png'); Im.crop((900,1300,2000,1882)).save('chk/m-shL.png'); Im.crop((2300,1300,3344,1882)).save('chk/m-shR.png')
