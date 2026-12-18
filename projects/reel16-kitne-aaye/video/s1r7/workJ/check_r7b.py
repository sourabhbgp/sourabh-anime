"""Round 7b against round 7 and against the new S1-07. Run from video/s1r7 with .venv-parler."""
import cv2,numpy as np,subprocess
run=lambda *a:subprocess.run(a,capture_output=True,text=True).stdout
A,B='hook-plus-s1-r7.mp4','hook-plus-s1-r7b.mp4'
print(run('ffprobe','-v','error','-count_packets','-show_entries','stream=codec_name,width,height,r_frame_rate,nb_read_packets,duration','-of','csv=p=0',B).split())
md=lambda p:[l.split(',')[-1].strip() for l in run('ffmpeg','-v','error','-i',p,'-map','0:v','-f','framemd5','-').splitlines() if l[0]!='#']
x,y=md(A),md(B); w=[i for i in range(len(y)) if x[i]!=y[i]]; print('frames',len(x),len(y),'not bit-identical to r7:',len(w),w[:1],w[-1:])
au=lambda p:run('ffmpeg','-v','error','-i',p,'-map','0:a','-c','copy','-f','md5','-').strip(); print('sound stream identical to r7:',au(A)==au(B))
def rd(p):
    c=cv2.VideoCapture(p); o=[]
    while 1:
        ok,f=c.read()
        if not ok: return o
        o.append(cv2.resize(f,(540,960),interpolation=cv2.INTER_AREA).astype(np.int16))
a,b,s=rd(A),rd(B),rd('S1-07-r7b.mp4'); D=lambda x,y:np.abs(x-y).mean(); L=lambda x,y:np.abs(cv2.blur(x.astype(np.float32),(9,9))-cv2.blur(y.astype(np.float32),(9,9)))
print('S1-07-r7b',len(s),'frames; film against it, largest mean %.2f; one frame off worse in %d of 123'%(max(D(b[771+i],s[8+i]) for i in range(123)),sum(D(b[771+i],s[8+i])<=D(b[771+i],s[9+i]) for i in range(123))))
print('before 771 against r7: largest mean %.2f local %.1f'%(max(D(a[i],b[i]) for i in range(771)),max(L(a[i],b[i]).max() for i in range(771))))
ch=[(i,L(a[i],b[i])) for i in range(771,894)]; ch=[(i,m) for i,m in ch if m.max()>6]; print('changed pictures:',[i for i,_ in ch]); 
if ch: m=np.max([m for _,m in ch],0).max(-1)>6; yy,xx=np.where(m); print('change lies in x %d to %d, y %d to %d (1080 px frame)'%(xx.min()*2,xx.max()*2,yy.min()*2,yy.max()*2))
d=[D(b[i],b[i-1]) for i in range(1,894)]; print('repeated:',[i+1 for i,v in enumerate(d) if v<.02],'smallest %.3f'%min(d),'black:',[i for i in range(894) if b[i].mean()<20])
T=[cv2.putText(b[i][150:330,100:330].astype(np.uint8).copy(),str(i),(4,16),0,.5,(255,255,255),1) for i in (790,794,795,797,798,799,801,854,855,856,857,858,859,860,861,862,863,864,865,866,868)]
cv2.imwrite('/private/tmp/claude-501/s/591571750917/scratchpad/head.png',np.vstack([np.hstack(T[i:i+7]) for i in range(0,21,7)]))
