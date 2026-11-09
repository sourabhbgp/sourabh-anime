import cv2,numpy as np,sys
B='/Users/sourabh/Desktop/sourabh-anime/projects/everyday-ai-totli-zabaan-hi/board/chatgpt/s4-light/'
def g(n,x0,y0,x1,y1,s=1.0):
  import os
  p=B+'v2/'+n+'.png'
  if not os.path.exists(p): p=B+n+'.png'
  if not os.path.exists(p): p='/Users/sourabh/Desktop/sourabh-anime/projects/everyday-ai-totli-zabaan-hi/build/s4-light/new/'+n+'.png'
  if not os.path.exists(p): p='/Users/sourabh/Desktop/sourabh-anime/projects/everyday-ai-totli-zabaan-hi/build/s4-light/new/cry2/'+n+'.png'
  a=cv2.imread(p); a=cv2.resize(a,(941,1672)) if a.shape[:2]!=(1672,941) else a
  a=a[y0:y1,x0:x1].copy()
  for x in range((50-x0%50)%50,x1-x0,50): cv2.line(a,(x,0),(x,y1-y0),(0,255,0) if (x0+x)%100==0 else (0,110,0),1)
  for y in range((50-y0%50)%50,y1-y0,50): cv2.line(a,(0,y),(x1-x0,y),(0,255,0) if (y0+y)%100==0 else (0,110,0),1)
  cv2.putText(a,n,(5,20),0,0.6,(255,255,255),2)
  return cv2.resize(a,None,fx=s,fy=s)
args=sys.argv[1:]; out=args[0]; box=list(map(int,args[1].split(','))); s=float(args[2]); names=args[3:]
cv2.imwrite(out,np.hstack([g(n,*box,s) for n in names]))
