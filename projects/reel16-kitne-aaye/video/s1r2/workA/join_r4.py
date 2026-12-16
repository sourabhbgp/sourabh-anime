"""Scene 1 round 4 join: straight cuts everywhere except the dissolves into 06 (663) and 07 (765); 04 and 05 from their -r4 files (05 falls back to the first one if there is no -r4), 05h from -r3. Run from video/s1r2: workA/join_r4.py <hook+scene name> <scene name>. Frames 0 to 119 come from the approved hook file;"""
import cv2,numpy as np,subprocess,os,sys
ST=dict(zip(('00','01','02','03','04','05','05h','06','07'),(120,198,246,318,465,537,586,663,765))); K=list(ST); EN={k:(ST[K[i+1]] if i<8 else 888) for i,k in enumerate(K)}; N=888; LEN={198:0,246:0,318:0,465:0,537:0,586:0}; V=lambda k:k+{'04':'-r4','05h':'-r3','05':'-r4' if os.path.exists('shots/S1-05-r4.mp4') else ''}.get(k,'')   # frames of dissolve where not 8 (0 = straight cut)
HEAD={'00':0,'05h':0}; TAIL={'05':0,'07':12}   # spare frames where not 8 (none at the straight cut 586)
hk,sc=sys.argv[1:3]
for p in(hk,sc): assert not os.path.exists(p),'never overwrite a render: new name'
def info(s):
    o=subprocess.run(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets,width,height,r_frame_rate','-of','csv=p=0',f'shots/S1-{V(s)}.mp4'],capture_output=True,text=True).stdout.strip(); return o
for s in K:
    if ST[s]<N:
        need=HEAD.get(s,8)+EN[s]-ST[s]+TAIL.get(s,8); o=info(s); print(s,o,'expected frames',need); assert o=='1080,1920,30/1,%d'%need,f'S1-{s} has the wrong size or length: the head would shift the timing'
FL='flags=lanczos+accurate_rnd+full_chroma_int+full_chroma_inp'
def reader(p):
    """exact colour conversion (OpenCV's own decoder darkens every picture by 2 levels)"""
    q=subprocess.Popen(['ffmpeg','-v','error','-i',p,'-vf',f'scale=in_color_matrix=bt709:in_range=tv:out_range=pc:{FL},format=bgr24','-f','rawvideo','-'],stdout=subprocess.PIPE); n=1080*1920*3
    try:
        while 1:
            f=q.stdout.read(n)
            if len(f)<n: return
            yield np.frombuffer(f,np.uint8).reshape(1920,1080,3)
    finally: q.kill()   # spare frames are not needed
W={}
def get(s,f):
    """frame f (film) of shot s; shots are read forward only"""
    if s not in W: W[s]=[reader(f'shots/S1-{V(s)}.mp4'),ST[s]-HEAD.get(s,8)-1,None]
    w=W[s]
    while w[1]<f: w[2]=next(w[0]); w[1]+=1
    return w[2]
enc=['-c:v','libx264','-preset','slow','-crf','14','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','320k','-ar','48000','-movflags','+faststart']
def out(p,wav,n): return subprocess.Popen(['ffmpeg','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-i',wav,'-map','0:v','-map','1:a','-vf',f'scale=out_color_matrix=bt709:in_range=pc:out_range=tv:{FL}']+enc+['-t',f'{n/30:.6f}',p],stdin=subprocess.PIPE)
A=out(hk,'../../sound/s1/hook-plus-s1-r3.wav',N); B=out(sc,'../../sound/s1/s1-r3.wav',N-120)
h=reader('../hook/hook-r1.mp4')
for f in range(120): A.stdin.write(next(h).tobytes())
for f in range(120,N):
    s=[k for k in K if ST[k]<=f][-1]; im=None
    for i in range(8):
        j=EN[K[i]]
        D=LEN.get(j,8)
        if j-D//2<=f<j+D//2 and j<N: t=(f-(j-D//2)+1)/(D+1); t=t*t*(3-2*t); im=np.clip(get(K[i],f).astype(np.float32)*(1-t)+get(K[i+1],f).astype(np.float32)*t,0,255).round().astype(np.uint8)
    if im is None: im=get(s,f)
    b=im.tobytes(); A.stdin.write(b); B.stdin.write(b)
for p in(A,B): p.stdin.close(); assert p.wait()==0
print(hk,sc)
