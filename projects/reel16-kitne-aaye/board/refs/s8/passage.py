"""pass-t1 -> S8-passage-day: passage light x.92; the room's wall gets the passage wall's own tone, 4 % brighter;
the light patch on the floor is levelled out (lines kept). Decision 7 of DECISIONS-S6-S8.md."""
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d, median_filter
a=np.asarray(Image.open('pass-t1.png').convert('RGB')).astype(float); H,W,_=a.shape
o=a*.92
WALL=np.array([219,206,193.])*1.04
# room wall: keep lines and grain, set the slow tone to WALL
sub=a[317:1089,272:604]; tone=np.array([225.,214,208])
tone=np.stack([median_filter(a[317:1089,272:572][...,c],size=41,mode='nearest') for c in range(3)],-1); tone=np.concatenate([tone,np.repeat(tone[:,-1:],32,1)],1)
ratio=np.clip(sub/tone,0,1.012); light=np.zeros(sub.shape[:2],bool); light[:,:302]=True; light[:32,302:]=True
r=o[317:1089,272:604]; leaf=(sub[...,0]-sub[...,2]>45); r[light&~leaf]=(ratio*WALL)[light&~leaf]
# skirting of the room as the passage's, a bit brighter
o[1089:1116,271:574]=a[1089:1116,271:574]*.96
# floor in the doorway: one flat tile colour from the room to the passage floor
flo=a[1117:1232,195:600]*.92
med=np.stack([median_filter(flo[...,c],size=(9,41),mode='nearest') for c in range(3)],-1)
ref=np.median(o[1190:1228,640:800].reshape(-1,3),0); y=np.linspace(1.05,1.0,flo.shape[0])[:,None,None]
flat=(flo-med)+ref*y
M=np.zeros((H,W)); M[1117:1180,271:574]=1; M[1180:1232,196:600]=1
from scipy.ndimage import gaussian_filter
soft=np.zeros((H,W)); soft[1180:1232,196:600]=1; soft[1200:,:]*=np.clip((1232-np.arange(1200,H))/32,0,1)[:,None]
soft[1180:1232,196:236]*=np.linspace(0,1,40)[None]; 
M=np.where(M>0,np.where(np.arange(H)[:,None]<1180,1,soft),0)[...,None]
full=o.copy(); full[1117:1232,195:600]=flat
# leaf bottom covers part of the floor: leave everything brown alone
brown=(a[...,0]-a[...,2])>45
from scipy.ndimage import binary_dilation
M=M*(~binary_dilation(brown,iterations=2))[...,None]
o=o*(1-M)+full*M
Image.fromarray(o.round().clip(0,255).astype('uint8')).save('S8-passage-day.png')
