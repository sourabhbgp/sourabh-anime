"""Scene 5 r5 pictures. Desk: the six grains out of n1-half, n1-shut, n1-wide. Rice: the food of art/floor-out.png (one edit) pasted into e-open, e-shut, e-half, e-up; hand, body, floor, light stay. Writes video/s5r5/work/mid/."""
import cv2,numpy as np
A='video/s5r3/work/mid/'; O='video/s5r5/work/mid/'; f32=np.float32
wr=lambda n,i:cv2.imwrite(O+n+'.png',np.clip(i,0,255).round().astype(np.uint8),[16,1])
# desk: bare desk colour (smooth fit round the grains) plus the desk's own grain texture from a clean spot beside them
G=[(1305,1930),(1370,1915),(1337,1967),(1413,1943),(1450,1900),(1400,1996)]; x0,y0,x1,y1=1270,1870,1476,2030; yy,xx=np.mgrid[y0:y1,x0:x1]; m=np.zeros(yy.shape,f32)
for x,y in G: m=np.maximum(m,f32(((xx-x)/22.)**2+((yy-y)/15.)**2<1))
H=np.zeros(yy.shape,np.uint8); cv2.fillPoly(H,[cv2.convexHull(np.int32([(x+a-x0,y+b-y0) for x,y in G for a,b in((-24,-14),(-24,14),(22,-16),(20,16))]))],1); H[(xx-1476+(yy-1900)*.47)>-2]=0; hole=cv2.dilate(m,np.ones((5,5)))>0; edge=(xx-1476+(yy-1900)*.47)<-14
for n in ('n1-half','n1-shut','n1-wide'):
    i=cv2.imread(A+n+'.png').astype(f32); c=i[y0:y1,x0:x1]; ok=(~hole)&edge&(np.abs(c-np.median(c[:60,:60].reshape(-1,3),0)).max(2)<16); M=np.stack([xx,yy,xx*0+1],-1).astype(np.float64)
    fit=M@np.linalg.lstsq(M[ok],c[ok].astype(np.float64),rcond=None)[0]; t=i[y0+20:y1+20,x0-230:x1-230]; t=t-cv2.GaussianBlur(t,(0,0),9); s=cv2.GaussianBlur(H.astype(f32),(0,0),2)[...,None]; i[y0:y1,x0:x1]=c*(1-s)+(fit+t)*s; wr(n,i)
# rice
X,Y=782,1800; b=cv2.imread(A+'e-shut.png')[Y:Y+1100,X:X+1100].astype(f32); o=cv2.resize(cv2.imread('video/s5r5/work/art/floor-out.png'),(1100,1100),interpolation=cv2.INTER_AREA).astype(f32)
o=cv2.warpAffine(o,f32([[1,.00078,-.296],[0,1.00042,-.398]]),(1100,1100),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=1); yy,xx=np.mgrid[0:1100,0:1100]
d=np.abs(cv2.GaussianBlur(o-b,(0,0),1)).max(2)
GR=[(374,390),(475,377),(565,405),(448,440),(524,432),(415,612),(429,687),(238,703),(367,703),(490,732),(568,761),(240,787),(248,647),(328,674),(392,643),(410,778),(443,764)]   # loose grains (the last five: three old ones, two drops); the grain he takes stays; one at (412,483) left out, it would touch the open hand
k=np.zeros((1100,1100),np.uint8)
for x,y in GR: cv2.ellipse(k,(x,y),(23,14),0,0,360,1,-1)
for x0,y0,x1,y1 in ((525,275,785,400),(225,722,430,770)):                                                                      # the second roti; the smear
    q=np.zeros_like(k); q[y0:y1,x0:x1]=d[y0:y1,x0:x1]>26; q=cv2.morphologyEx(cv2.morphologyEx(q,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)),cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); k|=cv2.dilate(q,cv2.getStructuringElement(2,(7,7)))
pl=(((xx-673)/241.)**2+((yy-583)/157.)**2<1).astype(np.uint8)
free=((cv2.dilate(k|pl,np.ones((9,9),np.uint8))==0)&(d<20)).astype(f32)[...,None]; g=lambda i:cv2.GaussianBlur(i,(0,0),14).reshape(1100,1100,-1); o=o+g((b-o)*free)/(g(free)+1e-3)*(1-pl[...,None])      # the edit's floor colour brought to ours
w=np.maximum(cv2.GaussianBlur(k.astype(f32),(0,0),1.5),cv2.GaussianBlur(pl.astype(f32),(0,0),2))[...,None]
for n in ('e-open','e-shut','e-half','e-up'):
    i=cv2.imread(A+n+'.png').astype(f32); c=i[Y:Y+1100,X:X+1100]; i[Y:Y+1100,X:X+1100]=c*(1-w)+o*w; wr(n,i)
