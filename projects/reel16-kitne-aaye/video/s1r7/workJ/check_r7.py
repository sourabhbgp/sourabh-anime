"""Checks of the joined film: counts, unchanged frames against round 6, new shots against their files, joins, sound offset. Run from video/s1r7 with .venv-parler."""
import cv2,numpy as np,subprocess,re
F='hook-plus-s1-r7.mp4'
def rd(p):
    c=cv2.VideoCapture(p); o=[]
    while 1:
        ok,f=c.read()
        if not ok: return o
        o.append(cv2.resize(f,(540,960),interpolation=cv2.INTER_AREA).astype(np.int16))
run=lambda *a:subprocess.run(a,capture_output=True,text=True)
print(run('ffprobe','-v','error','-count_packets','-show_entries','stream=codec_name,profile,width,height,r_frame_rate,nb_read_packets,duration,start_time,bit_rate','-of','csv=p=0',F).stdout.split())
A,B=rd('../s1r6/hook-plus-s1-r6.mp4'),rd(F); print('frames r6',len(A),'r7',len(B))
D=lambda x,y:(np.abs(x-y).mean(),np.abs(cv2.blur(x.astype(np.float32),(9,9))-cv2.blur(y.astype(np.float32),(9,9))).max())
def md(p,a,n): return [l.split(',')[-1].strip() for l in run('ffmpeg','-v','error','-i',p,'-map','0:v','-vf',f'select=between(n\\,{a}\\,{a+n-1})','-fps_mode','passthrough','-f','framemd5','-').stdout.splitlines() if l[0]!='#']
for a,b,o in((0,120,0),(120,137,0),(174,204,0),(204,471,0),(478,543,0),(543,592,0),(673,771,0)):
    q=np.array([D(B[f],A[f+o]) for f in range(a,b)]); x,y=md(F,a,b-a),md('../s1r6/hook-plus-s1-r6.mp4',a+o,b-a); w=[a+i for i in range(b-a) if x[i]!=y[i]]
    print('unchanged',a,b-1,'largest mean %.2f local %.1f'%tuple(q.max(0)),'| one frame off fits worse in',sum(D(B[f],A[f+o])[0]<=D(B[f],A[min(f+o+1,893)])[0] for f in range(a,b)),'of',b-a,'| not bit-identical',len(w),w[:1],w[-1:])
for p,s,h,n in(('S1-00-r7.mp4',120,0,84),('S1-04-r7.mp4',471,0,72),('../s1r6/S1-05-r6.mp4',543,0,49),('S1-05h-r7.mp4',592,0,73),('S1-07-r7.mp4',771,8,123)):
    C=rd(p); q=np.array([D(B[s+i],C[h+i]) for i in range(n)]); off=sum(D(B[s+i],C[h+i])[0]<=D(B[s+i],C[min(h+i+1,len(C)-1)])[0] for i in range(n)); print('new',p,len(C),'largest mean %.2f local %.1f'%tuple(q.max(0)),'off worse',off,'of',n)
d=np.array([0]+[np.abs(B[i]-B[i-1]).mean() for i in range(1,len(B))]); L=np.array([f.mean() for f in B]); print('luma min',L.min().round(1),int(L.argmin()),'| repeated (<.02):',[int(i) for i in np.where(d[1:]<.02)[0]+1],'smallest',d[1:].min().round(3),int(d[1:].argmin()+1))
for j in(120,204,252,324,471,543,592,669,771): print('join',j,d[j-5:j+6].round(1))
pcm=lambda p:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32)
a,b=pcm(F),pcm('../../sound/s1r7/hook-plus-s1-r7.wav'); m=min(len(a),len(b)); n=2**21; c=np.fft.irfft(np.fft.rfft(a[:m],n)*np.conj(np.fft.rfft(b[:m],n))); i=int(c.argmax()); e=run('ffmpeg','-hide_banner','-i',F,'-map','0:a','-af','ebur128=peak=true','-f','null','-').stderr.split('Summary:')[1]; print('sound offset',i if i<n//2 else i-n,'LUFS',re.search(r'I:\s+(\S+)',e)[1],'TP',re.search(r'Peak:\s+(\S+)',e)[1])
