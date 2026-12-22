import cv2,numpy as np,sys
S='/private/tmp/claude-501/s/809866425157/scratchpad/'
c=cv2.VideoCapture('video/hook-push/hook-push-v1.mp4'); V=[]
while True:
    r,f=c.read()
    if not r: break
    V.append(f)
print(len(V),'frames')
def sh(p,fs,c,h,q=None):
    r=[]
    for f in fs: a=cv2.resize(V[f],(h*9//16,h),interpolation=3); cv2.putText(a,'%.2f'%(f/30) if q else str(f),(5,18),0,.5,(255,255,255),1,cv2.LINE_AA); r.append(a)
    while len(r)%c: r.append(r[0]*0)
    cv2.imwrite(p,np.vstack([np.hstack(r[i:i+c]) for i in range(0,len(r),c)]),[1,88] if q else [])
sh('video/hook-push/strip-v1.jpg',[0,4,7,16,22,27,34,38,45,48,51,54,59,62,65,68,69,72,75,78,82,90,93,101,106,115,120,126,134,140,150,155,162,172,200,230,250,270,290,315],10,246,1)
sh(S+'cuts.png',[66,67,68,69,70,71,88,89,90,91,92,93,114,115,116,117,118,119,150,151,152,153,158,159,160,161],9,400)
sh(S+'tug.png',[0,2,4,6,9,13,16,18,20,22,24,26,30,34,36,37,41,44],9,400)
