"""leaf shadows on the wall, drifting: a soft multiply map cut from the plate's own sun patches (kit, code). No image."""
import sys; sys.path.insert(0,'prod/cuts/S1-29'); from s29 import *
P=L.load(A+'plate.png'); BOX=[700,230,2470,1210]                 # wall, plate px (between the post and the door frame)
x0,y0,x1,y1=BOX; l=L.lum(P[y0:y1,x0:x1]); band=ndi.gaussian_filter(l,14)-ndi.gaussian_filter(l,90)
p=np.clip((band-np.percentile(band,20))/(np.percentile(band,95)-np.percentile(band,20)),0,1)   # 1 = sun patch
S=1-0.085*p                                                    # the drifting copy darkens where a patch is: patches seem to slide
w=np.ones_like(S); f=110
ry=np.clip(np.minimum(np.arange(S.shape[0]),S.shape[0]-1-np.arange(S.shape[0]))/f,0,1); rx=np.clip(np.minimum(np.arange(S.shape[1]),S.shape[1]-1-np.arange(S.shape[1]))/f,0,1)
w=np.outer(ry*ry*(3-2*ry),rx*rx*(3-2*rx)); S=1-(1-S)*w
L.save_shadow(S,[0,0,S.shape[1],S.shape[0]],A+'dapple.png'); print('dapple',BOX,S.min())
