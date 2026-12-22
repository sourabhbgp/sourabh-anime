import cv2,numpy as np,subprocess
from concurrent.futures import ThreadPoolExecutor as T
S='/private/tmp/claude-501/s/640884846236/scratchpad/c/'; W='video/s6fix-r6/'
def one(x):
    d,f=x; a,b=[cv2.imread(f'{S}{q}/{f:04d}.png') for q in(d+'0',d)]; m=np.abs(a.astype(int)-b).max(2); ys,xs=np.where(m>0); g=cv2.cvtColor(b,6); return d,f,(0,) if not len(ys) else (len(ys),int(xs.min()),int(ys.min()),int(xs.max()),int(ys.max()))
with T(4) as ex: R=list(ex.map(one,[('a',f) for f in range(78)]+[('b',f) for f in range(270)]))
for d in 'ab':
    r=[(f,v) for q,f,v in R if q==d]; ch=[f for f,v in r if v[0]]; print(d,'changed',ch[0],'to',ch[-1],'n',len(ch),'same',len(r)-len(ch))
    for f,v in r[::9 if d=='a' else 24]: print('  ',f,v)
def rd(p,s=''):
    o=subprocess.run(['ffmpeg','-v','error','-i',p,'-vf','scale=270:480:flags=area','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout; return np.frombuffer(o,np.uint8).reshape(-1,480,270).astype(float)
for n,o in(('S6-4b-r6','video/s6last/S6-4b-r3.mp4'),('S6-6-r6','video/s6end/S6-6-r2.mp4')):
    x,y=rd(W+n+'.mp4'),rd(o); p=subprocess.run(['ffprobe','-v','error','-count_frames','-select_streams','v','-show_entries','stream=nb_read_frames,width,height,r_frame_rate,color_space,pix_fmt','-of','csv=p=0',W+n+'.mp4'],capture_output=True,text=True).stdout.strip()
    dx=np.abs(np.diff(x,axis=0)).mean((1,2)); dy=np.abs(np.diff(y,axis=0)).mean((1,2)); print(n,p,len(x),len(y),'max |new-old| frame mean %.2f'%np.abs(x-y).mean((1,2)).max(),'step size new-old, largest %.2f'%np.abs(dx-dy).max(),'at',int(np.abs(dx-dy).argmax()))
# sheets
L=lambda d,f:cv2.imread(f'{S}{d}/{f:04d}.png')
r=[cv2.resize(L('a',f)[850:1180,560:1080],None,fx=.7,fy=.7,interpolation=3) for f in range(32,52)]; cv2.imwrite(S+'../steps.png',np.vstack([np.hstack(r[i:i+5]) for i in range(0,20,5)]))
out=[]
for d in('0',''):
    fs=[L('a'+d,40),L('a'+d,70)]+[L('b'+d,f) for f in(24,60,90,99,105,250)]; t=[cv2.resize(i,(200,356),interpolation=cv2.INTER_AREA) for i in fs]; out+=[np.hstack(t),np.hstack([np.repeat(cv2.cvtColor(i,6)[...,None],3,2) for i in t])]
cv2.imwrite(S+'../phone.jpg',np.vstack(out),[1,95])
