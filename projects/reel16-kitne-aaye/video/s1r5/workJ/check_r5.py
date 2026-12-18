"""Checks of the joined files: counts, unchanged frames against round 4 and against the sources, joins, sound offset. Run from video/s1r5 with .venv-parler."""
import cv2,numpy as np,subprocess,hashlib
def rd(p):
    c=cv2.VideoCapture(p); o=[]
    while 1:
        ok,f=c.read()
        if not ok: return o
        o.append(cv2.resize(f,(540,960),interpolation=cv2.INTER_AREA).astype(np.int16))
pr=lambda p,*a:subprocess.run(['ffprobe','-v','error',*a,'-of','csv=p=0',p],capture_output=True,text=True).stdout.split()
for k in '123':
    p=f'hook-plus-s1-r5-m{k}.mp4'; h=subprocess.run(['ffmpeg','-v','error','-i',p,'-map','0:v','-c','copy','-f','md5','-'],capture_output=True,text=True).stdout.strip()
    print(p,pr(p,'-count_packets','-show_entries','stream=codec_name,width,height,r_frame_rate,nb_read_packets,duration,start_time'),h)
A,B=rd('../s1r2/hook-plus-s1-r4.mp4'),rd('hook-plus-s1-r5-m1.mp4'); print('frames',len(A),len(B))
D=lambda x,y:(np.abs(x-y).mean(),np.abs(cv2.blur(x.astype(np.float32),(9,9))-cv2.blur(y.astype(np.float32),(9,9))).max())
for a,b,o in((0,120,0),(228,495,-30),(616,918,-30)):
    q=np.array([D(B[f],A[f+o]) for f in range(a,b)]); print('unchanged',a,b-1,'largest mean',q[:,0].max().round(2),'at',a+q[:,0].argmax(),'largest local',q[:,1].max().round(1),'at',a+q[:,1].argmax())
    # a shifted picture must fit worse: proves the offset is right
    print('   one frame off fits worse in',sum(D(B[f],A[f+o])[0]<=D(B[f],A[min(f+o+1,887)])[0] for f in range(a,b)),'of',b-a)
for p,s in(('S1-00-r5.mp4',120),('S1-04-r5.mp4',495),('S1-05-r5.mp4',567)):
    C=rd(p); q=np.array([D(B[s+i],c) for i,c in enumerate(C)]); print('new',p,len(C),'largest mean',q[:,0].max().round(2),'local',q[:,1].max().round(1))
q=np.array([D(B[f],A[f-30]) for f in range(588,616)]); print('588 to 615 against r4',q.max(0).round(2))
L=np.array([f.mean() for f in B]); d=np.array([0]+[np.abs(B[i]-B[i-1]).mean() for i in range(1,len(B))]); print('luma min',L.min().round(1),'at',L.argmin(),'| repeated (<.02):',[int(i) for i in np.where(d[1:]<.02)[0]+1],'smallest',d[1:].min().round(3),int(d[1:].argmin()+1))
for j in(120,228,276,348,495,567,588,616,693,795): print('join',j,'change per frame',d[j-5:j+6].round(1))
from subprocess import run
pcm=lambda p:np.frombuffer(run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32)
import re
for k in '123':
    a,b=pcm(f'hook-plus-s1-r5-m{k}.mp4'),pcm(f'../../sound/s1r5/hook-plus-s1-r5-m{k}.wav'); m=min(len(a),len(b)); n=2**21; c=np.fft.irfft(np.fft.rfft(a[:m],n)*np.conj(np.fft.rfft(b[:m],n))); i=int(c.argmax())
    e=run(['ffmpeg','-hide_banner','-i',f'hook-plus-s1-r5-m{k}.mp4','-map','0:a','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr.split('Summary:')[1]; print(k,'sound offset',i if i<n//2 else i-n,'LUFS',re.search(r'I:\s+(\S+)',e)[1],'TP',re.search(r'Peak:\s+(\S+)',e)[1])
