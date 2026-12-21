"""prep.py: the three key drawings ready for the build -> c/P5.png P6.png PD.png (BGR + 'head' as the 4th channel, 2508 px) and neck.png.
- pupils on one spot in all three (his eyes never travel), white eye lights small and dim as in the end of S6-4a
- 4th channel: 1 = head (all above the outline of the jaw), 0 = neck, collar, shoulder
- neck.png: the neck layer of S6-4a + D's two soft cords, run on upward behind the jaw. Run in board/work-s6-4b"""
import cv2,numpy as np
from scipy import ndimage as N
L='../work-s6-4/layers-r2/'; H=2508; YY,XX=np.mgrid[0:H,0:H].astype(np.float32)
hm=cv2.imread(L+'head-mask.png',0)>127
EYE={'5':((1221,928),(1497,915)),'6':((1217,934.5),(1498,912)),'D':((1221,931),(1494.5,918))}; TO=((1221,931),(1496,915))
LIGHT={'5':((1203,916,11,12.5),(1486,903,9,11)),'6':((1198,928,10,10.5),(1483,909,9,9.5)),'D':((1200.5,918,10,11.5),(1480,908,9,10.5))}
STUB={'5':[(1050,962,1066,982)],'6':[(1050,948,1071,990)],'D':[]}
FOLD=((.5,[(560,258),(600,236),(700,236),(738,270),(752,330),(712,336),(640,336),(600,356),(535,368),(535,320)]),(.5,[(553,494),(630,493),(648,485),(651,500),(641,511),(600,516),(560,513)]),(.5,[(718,489),(765,489),(777,488),(770,499),(735,501),(724,497)]),
      (.4,[(630,536),(640,546),(606,582),(590,600),(581,615),(580,645),(592,660),(592,706),(560,706),(560,640),(575,600)]))
for k,src in (('5','K5'),('6','K6'),('D','KD')):
    a=cv2.imread(f'c/{src}.png').astype(np.float32); skin=np.median(a[1120:1320,960:1024].reshape(-1,3),0)
    for x0,y0,x1,y1 in STUB[k]: a[y0:y1,x0:x1]=skin
    for i,((x,y,rx,ry),(px,py)) in enumerate(zip(LIGHT[k],EYE[k])):       # the light goes, the iris goes on under it: brown, or the pupil's black
        e=lambda cx,cy,p,q,s=.7:np.clip((1-np.sqrt(((XX-cx)/p)**2+((YY-cy)/q)**2))*min(p,q)/s+.5,0,1)[...,None]
        r=a[int(py)-34:int(py)-22,int(px)-6:int(px)+6].reshape(-1,3); brown=np.float32([16,24,42]); pup=e(px,py,14 if i==0 else 11.5,17 if i==0 else 15); fill=brown*(1-pup)+np.float32([4,4,6])*pup
        dot=e(x,y,5 if i==0 else 4,5.5 if i==0 else 4.6); fill=fill*(1-dot)+np.float32([30,46,70])*dot; m=e(x,y,rx,ry); a=a*(1-m)+fill*m
    for (px,py),(tx,ty),(rx,ry) in zip(EYE[k],TO,((46,46),(38,46))):       # iris moved by at most 4 px, fading out toward the lids
        w=np.clip(1.6-np.sqrt(((XX-tx)/rx)**2+((YY-ty)/ry)**2)*1.0,0,1); w=w*w*(3-2*w); a=cv2.remap(a,XX-(tx-px)*w,YY-(ty-py)*w,cv2.INTER_LANCZOS4)
    a=a.clip(0,255)                                                      # round 2: strangers saw him "age": the folds keep their place, their ink gets paler (colour only). Brows and the fold between them stay
    hat=np.clip(cv2.morphologyEx(a.astype(np.float32),cv2.MORPH_CLOSE,np.ones((31,31)))-a,0,255); z=np.zeros((H,H),np.float32)
    for v,q in FOLD: t=np.zeros((H,H),np.float32); cv2.fillPoly(t,[np.int32(np.float64(q)*2)],v); z=np.maximum(z,cv2.GaussianBlur(t,(0,0),4))
    a=a+hat*z[...,None]
    ink=a.max(2)<88; z=np.zeros((H,H),bool); z[1190:1560,900:1600]=1; l,n=N.label(~ink&z); c=l==l[1240,1010]; c[1190:1370,1200:1480]|=(YY[1190:1370,1200:1480]<1250)|ink[1190:1370,1200:1480]; c=N.binary_fill_holes(c)      # his face inside the ink of the jaw
    c=N.binary_closing(c,iterations=1); g=N.binary_dilation(c,N.generate_binary_structure(2,2),iterations=15,mask=ink|c); g=N.binary_opening(N.binary_fill_holes(g),np.ones((13,13)))
    low=(YY>=1283)&(XX>905); m=np.where(low,g,hm).astype(np.float32); print(k,'chin bottom',np.where(g.any(1))[0].max(),'face px',int(c.sum()))
    m=cv2.GaussianBlur(m,(0,0),.7); cv2.imwrite(f'c/P{k}.png',np.dstack([a,m*255]).round().clip(0,255).astype(np.uint8))
n=cv2.imread(L+'neck.png',-1).astype(np.float32); c,al=n[...,:3],n[...,3]; d=cv2.imread('c/KD.png').astype(np.float32); z=np.zeros((H,H),np.float32)
cv2.fillPoly(z,[np.int32([(882,1350),(905,1350),(986,1568),(962,1572)]),np.int32([(1000,1446),(1026,1446),(1102,1612),(1076,1622)])],1); z=cv2.GaussianBlur(z,(0,0),3)[...,None]
hat=cv2.morphologyEx(d,cv2.MORPH_CLOSE,np.ones((25,25))); q=np.clip(d/np.maximum(cv2.GaussianBlur(hat,(0,0),4),1),0,1); q=np.where(q>.97,1,q); c[:H]*=1-(1-q)*z
i=N.distance_transform_edt(al<250,return_distances=False,return_indices=True); near=c[i[0],i[1]]; ds=N.distance_transform_edt(al<250); yy=np.arange(al.shape[0])[:,None]; xx=np.arange(al.shape[1])[None]
up=(ds<60)&(al<250)&(yy<1500)&(xx>930)&(xx<1318-(yy<1470)*8)&(yy<1200+(xx-905)*.80+130)
c=np.where(up[...,None],near,c); al=np.where(up,255,al); cv2.imwrite('neck.png',np.dstack([c,al]).round().clip(0,255).astype(np.uint8))
o=[]
for k in '56D':
    p=cv2.imread(f'c/P{k}.png',-1).astype(np.float32); m=p[...,3:]/255; o.append((p[...,:3]*m+np.float32([200,120,200])*(1-m))[400:1650,850:1650])
A=(al/255)[...,None]; o.append((c*A+np.float32([200,120,200])*(1-A))[400:1650,850:1650]); cv2.imwrite('c/look-prep.png',cv2.resize(np.hstack(o),None,fx=.7,fy=.7,interpolation=cv2.INTER_AREA))
