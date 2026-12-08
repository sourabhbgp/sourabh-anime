import cv2,numpy as np,sys
plate,pasted,out=sys.argv[1:4]
P=cv2.imread(plate); O=cv2.imread(pasted)
hsv=cv2.cvtColor(P,cv2.COLOR_BGR2HSV)
# skin: orange-tan, fairly bright, moderately saturated (saree pink is redder hue ~170-180 / 0-5)
h,s,v=hsv[...,0],hsv[...,1],hsv[...,2]
skin=((h>=8)&(h<=22)&(s>60)&(v>150)).astype(np.uint8)
# bangle (gold) too
gold=((h>=18)&(h<=32)&(s>120)&(v>150)).astype(np.uint8)
m=np.clip(skin+gold,0,1)
m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((7,7),np.uint8))
# keep only large components (the arm/hand)
n,l,st,_=cv2.connectedComponentsWithStats(m)
keep=np.zeros_like(m)
for i in range(1,n):
    if st[i,4]>20000: keep[l==i]=1
keep=cv2.dilate(keep,np.ones((5,5),np.uint8))
F=cv2.GaussianBlur(keep.astype(np.float32),(0,0),1.5)[...,None]
R=(O*(1-F)+P*F).round().astype(np.uint8)
cv2.imwrite(out,R); cv2.imwrite(out.replace('.png','-arm.png'),keep*255)
