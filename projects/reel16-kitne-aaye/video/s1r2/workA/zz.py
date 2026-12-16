import sys; a=sys.argv; sh=a[1]; sys.argv=[a[0],sh]; from build_r2 import *
t=[]
for f,x,y,w in [tuple(map(int,q.split(','))) for q in a[2:]]: t.append(cv2.resize(frame(f)[y:y+w,x:x+w],(620,620),interpolation=2))
while len(t)%4: t.append(t[0]*0)
cv2.imwrite(S+'zz.png',np.vstack([np.hstack(t[i:i+4]) for i in range(0,len(t),4)]))
