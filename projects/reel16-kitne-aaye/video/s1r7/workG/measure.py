import cv2,numpy as np,subprocess,sys
G='video/s1r7/workG/'; p=sys.argv[1]; FL='flags=lanczos+accurate_rnd+full_chroma_int+full_chroma_inp'
q=subprocess.run(['ffmpeg','-v','error','-i',p,'-vf',f'scale=in_color_matrix=bt709:in_range=tv:out_range=pc:{FL},format=bgr24','-f','rawvideo','-'],capture_output=True).stdout
v=np.frombuffer(q,np.uint8).reshape(-1,1920,1080,3); r=np.load('video/s1r5/workG/out/r4ref.npy'); print('frames',len(v),'| r4 117-118 %.2f  118-119 %.2f | r4 119 - new 120 %.2f | 120-121 %.2f 121-122 %.2f 122-123 %.2f'%tuple(abs(a.astype(float)-b).mean() for a,b in((r[0],r[1]),(r[1],r[2]),(r[2],v[0]),(v[0],v[1]),(v[1],v[2]),(v[2],v[3]))))
Y=np.array([cv2.cvtColor(cv2.resize(f,(270,480),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY).astype(float) for f in v]); m=Y.mean((1,2)); print('mean brightness',[round(x,1) for x in m]); d=np.diff(m); print('largest step',round(abs(d).max(),2),'at',120+int(abs(d).argmax())+1)
def turns(x,th):   # count of real ups and downs
    e=[x[0]]; s=0; n=[]
    for i,y in enumerate(x):
        if s>=0 and y>e[-1]: e[-1]=y; s=1 if y-x[0]>th or s else 0
        elif s<=0 and y<e[-1]: e[-1]=y; s=-1 if x[0]-y>th or s else 0
        elif abs(y-e[-1])>th: e.append(y); s=1 if y>e[-2] else -1; n.append(120+i)
    return n
print('whole picture turns (>3 levels) at',turns(m,3)); 
worst=0
for y in range(40,480,80):
    for x in range(30,270,60):
        t=turns(Y[:64,y-6:y+6,x-6:x+6].mean((1,2)),10)
        for a in t: worst=max(worst,sum(a<=b<a+30 for b in t))
print('most turns of one spot inside any second (>10 levels)',worst)
# shimmer: after removing the camera's own movement, how much does still wood differ from frame to frame
sys.path.insert(0,G); from glide import Hz
for f in(156,162,168,176,182,198):
    a=cv2.cvtColor(v[f-120],cv2.COLOR_BGR2GRAY).astype(np.float32); b=cv2.cvtColor(v[f-119],cv2.COLOR_BGR2GRAY).astype(np.float32); M=Hz(f)@np.linalg.inv(Hz(f+1)); w=cv2.warpPerspective(b,M,(1080,1920),flags=cv2.INTER_CUBIC); s=(slice(1680,1860),slice(100,980)); print(f,'grain contrast %.1f residual %.2f'%(a[s].std(),abs(w-a)[s].mean()),end=' | ')
