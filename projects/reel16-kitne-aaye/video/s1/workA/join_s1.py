"""Scene 1 join: seven silent shots + the final sound, then hook + scene 1. Run from video/s1/workA. Soft joins of 6 frames at 121 and 390, straight cuts elsewhere."""
import cv2,numpy as np,subprocess,os,sys
ST={'01':0,'02':50,'03':121,'04':198,'05':243,'06':298,'07':390}; EN={'01':50,'02':121,'03':198,'04':243,'05':298,'06':390,'07':480}; SOFT=(121,390); out='../'+sys.argv[1]; hk='../'+sys.argv[2]
for p in(out,hk): assert not os.path.exists(p),'never overwrite a render: new name'
def load(s):
    c=cv2.VideoCapture(f'../shots/S1-{s}.mp4'); fr=[]
    while 1:
        ok,f=c.read()
        if not ok: break
        assert f.shape==(1920,1080,3); fr.append(f)
    n=len(fr); core=EN[s]-ST[s]; head=0 if s=='01' else int(os.environ.get('HEAD'+s,6)); assert n>=head+core,(s,n,core); print(s,n,'frames, head',head,'tail',n-head-core); return fr,ST[s]-head
enc=['-c:v','libx264','-preset','slow','-crf','14','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','320k','-ar','48000','-movflags','+faststart']
p=subprocess.Popen(['ffmpeg','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-i','../../../sound/s1/s1-r1.wav','-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt709:out_range=tv']+enc[:-2]+['-t','16',*enc[-2:],out],stdin=subprocess.PIPE)
keys=list(ST); cur={}
for f in range(480):
    s=[k for k in keys if ST[k]<=f][-1]; need={s}; w=None
    for j in SOFT:
        if j-3<=f<j+3: a=[k for k in keys if EN[k]==j][0]; b=[k for k in keys if ST[k]==j][0]; need={a,b}; t=(f-(j-3)+1)/7; w=(a,b,t*t*(3-2*t))
    for k in list(cur):
        if k not in need and EN[k]+3<f: del cur[k]
    for k in need:
        if k not in cur: cur[k]=load(k)
    g=lambda k:cur[k][0][f-cur[k][1]]
    im=g(s) if not w else np.clip(g(w[0]).astype(np.float32)*(1-w[2])+g(w[1]).astype(np.float32)*w[2],0,255).round().astype(np.uint8); p.stdin.write(im.tobytes())
p.stdin.close(); assert p.wait()==0; print(out)
# hook (untouched file) then scene 1; sound joined from the two final wavs so there is no AAC gap
subprocess.run(['ffmpeg','-v','error','-i','../../hook/hook-r1.mp4','-i',out,'-i','../../../sound/hook/hook-C.wav','-i','../../../sound/s1/s1-r1.wav','-filter_complex','[0:v]trim=end_frame=150,setpts=N/30/TB[a];[1:v]trim=end_frame=480,setpts=N/30/TB[b];[a][b]concat=n=2:v=1[v];[2:a]aresample=48000,apad,atrim=0:5[x];[3:a]aresample=48000,apad,atrim=0:16[y];[x][y]concat=n=2:v=0:a=1[s]','-map','[v]','-map','[s]','-r','30']+enc[:-2]+['-t','21',*enc[-2:],hk],check=True); print(hk)
