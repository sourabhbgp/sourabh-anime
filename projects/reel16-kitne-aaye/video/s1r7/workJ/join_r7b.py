"""Scene 1 round 7b join, 894 frames. Same sources, colour path and encoder as ../../s1r2/workA/join_r4.py; new shots 00, 04, 05h and 07 from this round, 05 from round 6; one dissolve left (669), 771 is a straight cut. One picture encode, then the sound is laid under the same picture stream (-c:v copy).
Run from video/s1r7: ../../../../.venv-voice/bin/python workJ/join_r7b.py (any python with numpy)"""
import numpy as np,subprocess,os
R4='../s1r2/shots/S1-'; FL='flags=lanczos+accurate_rnd+full_chroma_int+full_chroma_inp'; N=894
# shot: film start, file, frames in the file before that start
S=[(0,'../hook/hook-r1.mp4',0),(120,'S1-00-r7.mp4',0),(204,R4+'01.mp4',8),(252,R4+'02.mp4',8),(324,R4+'03.mp4',8),(471,'S1-04-r7.mp4',0),(543,'../s1r6/S1-05-r6.mp4',0),(592,'S1-05h-r7.mp4',0),(669,R4+'06.mp4',8),(771,'S1-07-r7b.mp4',8)]
SOFT=(669,); V='workJ/picture-b.mp4'; OUT=['hook-plus-s1-r7b.mp4']
for p in[V]+OUT: assert not os.path.exists(p),'never overwrite a render: '+p
def reader(p):
    q=subprocess.Popen(['ffmpeg','-v','error','-i',p,'-vf',f'scale=in_color_matrix=bt709:in_range=tv:out_range=pc:{FL},format=bgr24','-f','rawvideo','-'],stdout=subprocess.PIPE); n=1080*1920*3
    try:
        while 1:
            f=q.stdout.read(n)
            if len(f)<n: return
            yield np.frombuffer(f,np.uint8).reshape(1920,1080,3)
    finally: q.kill()
W={}
def get(i,f):
    s,p,h=S[i]
    if i not in W: W[i]=[reader(p),s-h-1,None]
    w=W[i]
    while w[1]<f: w[2]=next(w[0]); w[1]+=1
    return w[2]
A=subprocess.Popen(['ffmpeg','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-vf',f'scale=out_color_matrix=bt709:in_range=pc:out_range=tv:{FL}','-c:v','libx264','-preset','slow','-crf','14','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',V],stdin=subprocess.PIPE)
for f in range(N):
    i=[k for k in range(len(S)) if S[k][0]<=f][-1]; im=None
    for j in SOFT:
        if j-4<=f<j+4: k=[s[0] for s in S].index(j); t=(f-(j-4)+1)/9; t=t*t*(3-2*t); im=np.clip(get(k-1,f).astype(np.float32)*(1-t)+get(k,f).astype(np.float32)*t,0,255).round().astype(np.uint8)
    A.stdin.write((get(i,f) if im is None else im).tobytes())
A.stdin.close(); assert A.wait()==0
for p in OUT: subprocess.run(['ffmpeg','-v','error','-i',V,'-i','../../sound/s1r7/hook-plus-s1-r7.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','320k','-ar','48000','-t','29.8','-movflags','+faststart',p],check=True)
print('done')
