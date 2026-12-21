"""checks2.py CACHE a b: motion per frame, brightness steps, and the camera taken out: room, hands, bat must not move. Prints one block."""
import sys; sys.path.insert(0,'video/s6bed-r2/work'); import cv2,numpy as np; s=open('video/s6bed-r2/work/build.py').read(); exec(s[:s.index("if __name__")])
C,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); rd=lambda f:cv2.imread(f'{C}/{f:04d}.png'); base=S('02')
Z={'wall':(1000,900,1250,1100),'Papa hair':(300,480,700,640),'his hand+ball':(380,1650,640,1960),'her head':(1340,1600,1700,2000),'fists':(950,1960,1200,2110),'blade':(380,2110,820,2380),'fold':(150,2240,360,2540),'Mummy shawl':(1200,1150,1350,1600)}
def back(im,c): k=1080/c[2]; return cv2.warpAffine(im,np.float32([[k,0,-c[0]*k],[0,k,-c[1]*k]]),(W,H),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderValue=(0,0,0)).astype(np.int16)
mv=[];br_=[];w={k:(0,0) for k in Z}; p=rd(a-1) if a else None
for f in range(a,b):
    i=rd(f)
    if p is not None: mv.append((round(float((np.abs(i.astype(np.int16)-p).max(2)>4).mean()*100),2),f)); br_.append((round(abs(float(i.mean()-p.mean())),2),f))
    p=i
    if f%3==0:
        c=cam(f); k=back(i,c); hh=c[2]*16/9
        for n,(x0,y0,x1,y1) in Z.items():
            if x0>c[0]+4 and x1<c[0]+c[2]-4 and y0>c[1]+4 and y1<c[1]+hh-4: v=round(float((np.abs(k[y0:y1,x0:x1]-base[y0:y1,x0:x1]).max(2)>70).mean()*100),2); w[n]=max(w[n],(v,f))
print(f'{a}-{b}: least motion {sorted(mv)[:2]} biggest brightness step {sorted(br_)[-2:]} | worst %>70 off the still, camera out: {w}')
