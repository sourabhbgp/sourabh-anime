"""S1-15 and S1-22 (P2, nobody): plate = P2-N 2x; cold food = P2-COLD pasted through ONE fixed feathered mask over the thali.
cwd = projects/film-01-do-thaliyan"""
import sys, os, shutil, numpy as np; sys.path.insert(0,'prod/cuts/G1'); from g1lib import *
N=load('prod/masters/P2-N.png'); STATIC=[(0,0,560,420),(1100,60,1650,470),(250,770,660,890),(590,0,680,480)]
C=prep(N,'prod/cuts/S1-15/P2-COLD.png',STATIC,'cold')
d=dm(C,N); print('diff outside the plate: mean %.2f, p99 %.1f'%(d[:560].mean(),np.percentile(d[:560],99)))
M=shape('e',(676,588,1246,832),5)          # the thali with its rim (lota excluded)
save(d*6,'prod/cuts/S1-15/work-diff.png'); print('diff inside mask mean %.1f; outside mask max(blur) %.1f'%((d*M).sum()/M.sum(),(d*(1-shape("e",(650,570,1270,850)))).max()))
F=mix(N,C,M); os.makedirs('prod/cuts/S1-15/work',exist_ok=True)
save(N,'prod/cuts/S1-15/work/hot-1x.png'); save(F,'prod/cuts/S1-15/work/cold-1x.png')
up2('prod/cuts/S1-15/work/hot-1x.png','prod/cuts/S1-15/work/hot-2x.png'); up2('prod/cuts/S1-15/work/cold-1x.png','prod/cuts/S1-15/work/cold-2x.png')
box=bbox(M); json.dump({'box':box},open('prod/cuts/S1-15/work/boxes.json','w'))
for cut in ('s1-15','s1-22','s1-04'):
    A='video/s1-prod/%s/assets'%cut; os.makedirs(A,exist_ok=True)
    for k in range(4): shutil.copy('video/s1-prod/s1-06/assets/steam-%d.png'%k,A)
jpg('prod/cuts/S1-15/work/hot-2x.png','video/s1-prod/s1-15/assets/plate.jpg'); jpg('prod/cuts/S1-15/work/hot-2x.png','video/s1-prod/s1-04/assets/plate.jpg')
rgba('prod/cuts/S1-15/work/cold-2x.png',M,box,'video/s1-prod/s1-15/assets/cold.png')
jpg('prod/cuts/S1-15/work/cold-2x.png','video/s1-prod/s1-22/assets/plate.jpg')
print('box',box)
