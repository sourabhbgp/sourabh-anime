import cv2, numpy as np, subprocess, sys
src=sys.argv[1]
q=subprocess.Popen(['ffmpeg','-v','error','-i',src,'-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE); n=1080*1920*3
F=[]
while True:
    b=q.stdout.read(n)
    if len(b)<n: break
    F.append(np.frombuffer(b,np.uint8).reshape(1920,1080,3))
def strip(rng,box,name,cols=12,sc=2):
    x,y,w,h=box; ims=[]
    for f in rng:
        im=cv2.resize(F[f][y:y+h,x:x+w],None,fx=sc,fy=sc,interpolation=cv2.INTER_CUBIC); cv2.putText(im,str(f),(3,15),cv2.FONT_HERSHEY_SIMPLEX,0.5,(0,0,255),1); ims.append(im)
    while len(ims)%cols: ims.append(np.zeros_like(ims[0]))
    cv2.imwrite(name,np.vstack([np.hstack(ims[i:i+cols]) for i in range(0,len(ims),cols)]))
for a in sys.argv[2:]:
    r0,r1,x,y,w,h,name=a.split(','); strip(range(int(r0),int(r1)),(int(x),int(y),int(w),int(h)),'video/s2v5/work/'+name,cols=17)
