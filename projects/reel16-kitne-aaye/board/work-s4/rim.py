import cv2,numpy as np,shutil,os
p='work-s4/B1.png'; o='work-s4/jobs/B1-before-rim.png'
if not os.path.exists(o): shutil.copy(p,o)
a=cv2.imread(o); x0,y0,x1,y1=745,1455,941,1545; r=a[y0:y1,x0:x1].copy(); hsv=cv2.cvtColor(r,cv2.COLOR_BGR2HSV).astype(int)
ol=((hsv[...,0]>18)&(hsv[...,0]<30)&(hsv[...,1]>150)&(hsv[...,2]>90)&(hsv[...,2]<190)).astype(np.uint8); n,l,s,_=cv2.connectedComponentsWithStats(ol,8); i=1+np.argmax(s[1:,4]); core=(l==i).astype(np.uint8)
print('patch',s[i]); near=cv2.dilate(core,np.ones((7,7),np.uint8)); dark=(r.max(2)<105)&(near>0)&(core==0); g=np.zeros(core.shape,np.uint8); cv2.fillPoly(g,[np.array([[14,24],[18,24],[48,51],[84,73],[84,77],[74,77],[40,60],[14,36]],np.int32)],1); dark&=g>0; thick=cv2.morphologyEx((r.max(2)<105).astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
f=cv2.inpaint(r,cv2.dilate(dark.astype(np.uint8),np.ones((2,2),np.uint8)),3,cv2.INPAINT_TELEA); a[y0:y1,x0:x1]=f; cv2.imwrite(p,a)
z=lambda i:cv2.resize(i,None,fx=5,fy=5,interpolation=cv2.INTER_NEAREST); cv2.imwrite('/private/tmp/claude-501/s/297108560245/scratchpad/rim.png',cv2.vconcat([z(r),z(f)]))
