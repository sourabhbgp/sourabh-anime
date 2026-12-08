import sys; sys.path.insert(0,'.')
from reg import *
F='../../board/frames/'
o=load(F+'S3-03a.png'); ra=load('03a-v2-al.png')
H,Wd=o.shape[:2]
d=np.abs(ra-o).max(2); ds=cv2.GaussianBlur(d,(0,0),3)
box=np.zeros((H,Wd),np.uint8); box[166:1228,186:772]=255   # inner door opening (jambs, sill)
low=((ds<22)).astype(np.uint8)*255
low=cv2.morphologyEx(low,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
n,lab=cv2.connectedComponents(low)
her=np.zeros_like(low)
for sx,sy in [(300,700),(250,600),(700,900),(560,1000),(400,880)]:
    if lab[sy,sx]>0: her[lab==lab[sy,sx]]=255
her=cv2.morphologyEx(her,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8))
out=cv2.bitwise_and(box,255-her)
out=cv2.morphologyEx(out,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
cv2.imwrite('v2mask.png',out)
vis=o.copy(); vis[out>0]=vis[out>0]*0.4+np.array([0,255,0])*0.6
save(vis,'/private/tmp/claude-501/s/921023477763/scratchpad/v2mask_vis.png')
gm=cv2.bitwise_and(box,cv2.erode(her,np.ones((3,3),np.uint8)))
comp=paste(o,ra,out,r=1.2)
save(comp,'S3-03a-v2.png')
