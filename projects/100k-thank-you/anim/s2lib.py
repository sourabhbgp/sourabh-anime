"""S2 shots: key-hd.png (2160x3840) + soft face patches + slow sub-pixel push -> out/clips/<shot>.mp4
Run from projects/100k-thank-you/anim with ../../../.venv-parler/bin/python <shot>/build.py"""
import cv2, json, subprocess, numpy as np, os, sys
from PIL import Image
from reg import register
W,H=1080,1920
S=2160/941
TL=json.load(open('../sound/timing.json'))['lines']
PY=sys.executable
def mouths(f0,f1,ids):
    """lipflap state 0..3 and a 'round vowel' flag per frame of the shot, from the voice stem; 0 outside the lines."""
    n=f1-f0; st=[0]*n; rnd=[False]*n
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','../sound/stem-no-music.wav','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
    for l in TL:
        if l['id'] not in ids: continue
        a0=int(round(l['start']*30))-1; a1=int(np.ceil(l['end']*30))+1
        p=f'/tmp/s2_{l["id"]}.wav'
        subprocess.run(['ffmpeg','-v','error','-y','-ss',str(a0/30),'-t',str((a1-a0)/30),'-i','../sound/stem-no-music.wav','-ac','1',p],check=True)
        s=json.loads(subprocess.run([PY,'../../../scripts/lipflap.py',p,'30'],capture_output=True,text=True,check=True).stdout)['states']
        ratios=[]
        for i in range(len(s)):
            k=int((a0+i)/30*16000); x=a[k-400:k+933]*np.hanning(1333); P=np.abs(np.fft.rfft(x))**2; fr=np.fft.rfftfreq(1333,1/16000)
            ratios.append(P[(fr>250)&(fr<950)].sum()/(P[(fr>1100)&(fr<3200)].sum()+1e-9))
        op=[r for r,q in zip(ratios,s) if q>=2]; th=np.percentile(op,68) if op else 9e9
        for i,q in enumerate(s):
            f=a0+i-f0
            if 0<=f<n: st[f]=q; rnd[f]=q>=2 and ratios[i]>th
    # hold every shape at least two frames
    lab=[('o' if r else q) for q,r in zip(st,rnd)]
    i=0
    while i<n:
        j=i
        while j<n and lab[j]==lab[i]: j+=1
        if j-i==1 and j<n: lab[j]=lab[i]; j+=1
        i=j
    return lab
def mask(shape,blobs,feather):
    """blobs: ('e',cx,cy,rx,ry) ellipse or ('r',x0,y0,x1,y1)"""
    m=np.zeros(shape[:2],np.uint8)
    for b in blobs:
        if b[0]=='e': cv2.ellipse(m,(b[1],b[2]),(b[3],b[4]),b[5] if len(b)>5 else 0,0,360,255,-1)
        elif b[0]=='p': cv2.fillPoly(m,[np.array(b[1],np.int32)],255)
        else: cv2.rectangle(m,b[1:3],b[3:5],255,-1)
    return cv2.GaussianBlur(m,(0,0),feather).astype(np.float32)/255
class Shot:
    def __init__(s,shot,f0,f1): s.shot,s.f0,s.f1,s.n=shot,f0,f1,f1-f0; s.key=cv2.imread(f'{shot}/key-hd.png'); s.p={}
    def patch(s,name,raw,cropkey,boxes,blobs,feather=10,fix=None):
        """cropkey = crop box in 941-wide key px; boxes = changed regions left out of the fit, blobs = pasted region (1254 crop px)"""
        b=[round(v*S) for v in cropkey]; crop=cv2.imread(f'{s.shot}/{raw[1]}'); r=cv2.imread(f'{s.shot}/raw-{raw[0]}.png')
        r,cc,w=register(r,crop,boxes)
        if fix: cx,cy,sx,sy,dy=fix; r=cv2.warpAffine(r,np.float32([[sx,0,cx-sx*cx],[0,sy,cy-sy*cy+dy]]),r.shape[1::-1],flags=cv2.INTER_CUBIC)
        m=mask(crop.shape,blobs,feather)
        ring=(m>.02)&(m<.35); d=np.median(crop[ring].astype(float)-r[ring],axis=0); r=np.clip(r+d,0,255)
        sz=(b[2]-b[0],b[3]-b[1]); print(f'{s.shot} {name}: cc {cc:.4f} shift {w[0,2]:.1f},{w[1,2]:.1f} scale {w[0,0]:.4f} colour {np.round(d,1)} ring diff {np.abs(crop[ring]-r[ring]).mean():.1f}')
        s.p[name]=(b,cv2.resize(r.astype(np.float32),sz,interpolation=cv2.INTER_CUBIC),cv2.resize(m,sz)[...,None])
    def comp(s,names,base=None):
        im=(s.key if base is None else base).copy()
        for nm in names:
            b,r,m=s.p[nm]; t=im[b[1]:b[3],b[0]:b[2]].astype(np.float32); im[b[1]:b[3],b[0]:b[2]]=np.clip(t*(1-m)+r*m+.5,0,255).astype(np.uint8)
        return im
    def render(s,states,z1,anchor,out=None,z0=1.0,hook=None):
        """states[f] = tuple of patch names; anchor = fixed point of the push, 0..1"""
        out=out or f'../out/clips/{s.shot}.mp4'
        ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','12','-preset','slow','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-vf','scale=out_color_matrix=bt709',out],stdin=subprocess.PIPE)
        cache={}
        for f in range(s.n):
            st=states[f]
            if hook: im=Image.fromarray(hook(f,st)[:,:,::-1])
            else:
                if st not in cache:
                    if len(cache)>6: cache.clear()
                    cache[st]=Image.fromarray(s.comp(st)[:,:,::-1])
                im=cache[st]
            z=z0+(z1-z0)*f/(s.n-1); w,h=2160/z,3840/z; x,y=(2160-w)*anchor[0],(3840-h)*anchor[1]
            ff.stdin.write(im.resize((W,H),Image.LANCZOS,box=(x,y,x+w,y+h)).tobytes())
        ff.stdin.close(); ff.wait(); print(out,s.n)
