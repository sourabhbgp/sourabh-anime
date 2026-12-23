#!/usr/bin/env python3
"""Reel 17 complete audio, r1. Run from anywhere: .venv-voice/bin/python projects/reel17-website/audio/mix_r1.py
Writes reel17-audio-r1.wav/.mp3, stems/, timing.json, src/fall-clip.mp4. Deterministic; about 15 s."""
import json, subprocess, os
from pathlib import Path
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfiltfilt, sosfilt, fftconvolve
A = Path(__file__).resolve().parent; os.chdir(A); (A/"stems").mkdir(exist_ok=True)
SR, FPS = 48000, 30
db = lambda x: 10**(x/20)
def load(p, ss=0, t=None, ch=2):
    c = ["ffmpeg","-v","error","-i",str(p),"-af",f"atrim=start={ss}"+(f":duration={t}" if t else ""),"-ac",str(ch),"-ar",str(SR),"-f","f32le","-"]
    x = np.frombuffer(subprocess.run(c,capture_output=True,check=True).stdout,np.float32).astype(float); return x.reshape(-1,ch)
def bp(x, lo=None, hi=None, o=2):
    if lo: x = sosfiltfilt(butter(o,lo,"high",fs=SR,output="sos"),x,axis=0)
    if hi: x = sosfiltfilt(butter(o,hi,"low",fs=SR,output="sos"),x,axis=0)
    return x
def rms(x, floor=25):  # active RMS in dB (20 ms windows within `floor` dB of the loudest)
    m = x.mean(1) if x.ndim>1 else x; n=960; e=(m[:len(m)//n*n].reshape(-1,n)**2).mean(1)+1e-14
    l=10*np.log10(e); return 10*np.log10(e[l>l.max()-floor].mean())
def env(pts, n):  # smooth (raised cosine) automation in dB
    t=np.arange(n)/SR; out=np.full(n,float(pts[0][1]))
    for (a,ga),(b,gb) in zip(pts,pts[1:]):
        k=(t>=a)&(t<=b); u=(t[k]-a)/max(b-a,1e-9); out[k]=ga+(gb-ga)*(.5-.5*np.cos(np.pi*u)); out[t>b]=gb
    return db(out)[:,None]
def ir(rt, seed=3, bright=5000):
    n=int(.6*SR); t=np.arange(n)/SR; r=np.random.default_rng(seed).normal(0,1,n)*np.exp(-6.91*t/rt); r=bp(r,200,bright); r[:int(.006*SR)]=0; return r/np.sqrt((r**2).sum())
def wet(x, h, g): return np.stack([fftconvolve(x[:,c],h)[:len(x)] for c in range(2)],1)*db(g)

# ---------- timeline (reel seconds) ----------
FILM0 = 27238/48000                 # film time of reel frame 0: frame 17 (the cut to her feet) + 0.8 ms, a near-zero sample so the first play has no tick
KEY = 3.60                          # he taps the space bar: the film stops dead
CHAIR = 4.00
TAKE = "voice/take-2.mp3"
# line id, take from, take to, reel start of the cut
SEG = [("1",0.0,1.12,4.68),("2",1.40,3.95,6.12),("3a",4.12,5.72,8.76),("3b",6.02,9.60,10.52),("4",9.90,12.48,14.30)]
CHAIR2, KEY2 = 16.86, 17.20
N_FR = 533; N = int(N_FR*SR/FPS); DUR = N/SR
RESUME = DUR-FILM0                  # frame 516: the film plays again, from its own frame 0, and grows to full
SPEECH = -20.0                      # working speech level (active RMS), mastered later

# ---------- film ----------
film = load("src/darwaza-r14p-first8s.wav",0,8)
f0 = round(FILM0*SR)
def small(x): return .5*(lambda m:(m+wet(m,ir(.25,5),-17)))(np.repeat(bp(x.mean(1,keepdims=True),380,5200),2,1))*2
FG = -4.0                           # film level against the speech
seg = film[f0:f0+int(KEY*SR)+1]; n=len(seg)
sm = small(film)[f0:f0+n]
a = np.clip((np.arange(n)/SR-1.5)/1.1,0,1); a=(.5-.5*np.cos(np.pi*a))[:,None]
quiet = SPEECH-9-rms(sm[int(2.6*SR):])               # what still plays on the desk speakers sits 9 dB under his voice
smg = db(quiet); 
F = np.zeros((N,2)); F[:n] = seg*(1-a)*db(FG)+sm*a*smg
k=int(.008*SR); F[n-k:n]*=np.linspace(1,0,k)[:,None]
r0=N-f0; head=film[:f0]; hs=small(film)[:f0]; m=len(head)
u=np.clip(np.arange(m)/m,0,1); b=(.5-.5*np.cos(np.pi*u))[:,None]
F[r0:r0+m] = (head*b+hs*(1-b)*db(-3))*db(FG)          # small speakers open up to full film sound exactly at the loop point
F[r0:r0+240]*=np.linspace(0,1,240)[:,None]

# ---------- voice ----------
V = np.zeros((N,2)); timing=[]
raw = load(TAKE,ch=1); raw=bp(raw,80)
words = json.load(open("voice/heard-take-2.json"))["words"]
roman = {"1":"Arre, aap!","2":"Sab poochte hain, ye videos kaise banate ho?","3a":"Toh maine website bana di.","3b":"Kahani, awaaz, tasveerein, sab step by step.","4":"Aap bhi bana sakte ho. Link bio mein."}
for i,s,e,at in SEG:
    x=raw[int(s*SR):int(e*SR)].copy(); f=int(.012*SR); x[:f]*=np.linspace(0,1,f)[:,None]; x[-f:]*=np.linspace(1,0,f)[:,None]
    x*=db(SPEECH-rms(x))
    p=np.sqrt(np.convolve((x[:,0]**2),np.ones(1440)/1440,"same"))+1e-9   # light 2:1 levelling over -17, 30 ms
    x*=(np.minimum(1,(p/db(SPEECH+3))**-.4))[:,None]
    j=int(at*SR); V[j:j+len(x)]+=np.repeat(x,2,1)
    act=np.abs(x[:,0])>db(-46); t0=at+act.argmax()/SR; t1=at+(len(x)-act[::-1].argmax())/SR
    timing.append(dict(kind="line",id=i,text=roman[i],start=round(t0,3),end=round(t1,3),take_from=s,cut_at=at))
V += wet(V,ir(.35),-20)
L = {t["id"]:t for t in timing}

# ---------- rain on the window, quiet room ----------
rain = load("src/fs-557376_6652872-hq.mp3",4,DUR+1)[:N]; rain=bp(rain,150,7500); rain*=db(SPEECH-rms(rain))
q=np.sqrt(fftconvolve((rain**2).mean(1),np.ones(SR*2)/(SR*2),"same")+1e-12); rain/= (q/np.median(q))[:,None]**.6   # calm the heavy gusts
RN = rain*env([(1.5,-70),(1.9,-34),(2.9,-23),(KEY,-20),(4.6,-20),(5.4,-26),(16.7,-26),(17.05,-23),(RESUME,-24),(DUR-.02,-75),(DUR,-90)],N)
room = load("src/fs-635732_612689.mp3",20,DUR+1)[:N]; room=bp(room,300,5000); room*=db(SPEECH-rms(room))
RM = room*env([(1.5,-80),(2.9,-37),(17.2,-37),(DUR-.02,-85),(DUR,-90)],N)

# ---------- key and chair (real recordings) ----------
FX = np.zeros((N,2))
def put(p,ss,t,at,lev,pan=0,lo=None,hi=None,fi=.004,fo=.05,align=False):
    x=load(p,ss,t,1)[:,0]
    x=bp(x,lo,hi)
    if align: o=int(np.argmax(np.abs(x)>np.abs(x).max()*db(-14))); o=max(0,o-int(.003*SR)); x=x[o:]
    a_,b_=int(fi*SR),int(fo*SR); x[:a_]*=np.linspace(0,1,a_); x[-b_:]*=np.linspace(1,0,b_)**2
    x*=db(SPEECH+lev-20*np.log10(np.abs(x).max())); y=np.stack([x*np.cos((pan+1)*np.pi/4),x*np.sin((pan+1)*np.pi/4)],1)*2**.5
    y=y+wet(y,ir(.35),-16); j=int(at*SR); y=y[:N-j]; FX[j:j+len(y)]+=y; return at+len(x)/SR
s=[]; CH=(4.38,.72)
s.append(("space bar: film stops dead",KEY,put("src/fs-494398.mp3",13.80,.32,KEY-.003,+7,.08,lo=120,align=True)))
s.append(("chair turns to us",CHAIR,put("src/fs-461815.mp3",CH[0],CH[1],CHAIR,-1,.0,lo=120,hi=7000,fi=.06,fo=.18)))
s.append(("chair turns back",CHAIR2,put("src/fs-461815.mp3",2.80,.55,CHAIR2,-6,.0,lo=120,hi=6000,fi=.08,fo=.18)))
s.append(("space bar: film plays again",KEY2,put("src/fs-494398.mp3",19.40,.30,KEY2-.003,+3,.08,lo=120,align=True)))

# ---------- music: Simple Duet, its first phrase resolves (file ~17.3 s) as he finishes ----------
MSH=1.0                             # file time = reel time + 1.0
mus=load("src/simple-duet.mp3",MSH,DUR+1)[:N]
w=fftconvolve((mus**2).mean(1),np.ones(int(1.6*SR))/(1.6*SR),"same"); lv=10*np.log10(np.maximum(w,1e-9)); ref=np.median(lv[int(6*SR):int(16*SR)])
g=np.clip((ref-lv)*.6,-4,6); g[int(16.6*SR):]=g[int(16.6*SR)]; mus*=db(g)[:,None]           # its own rests must not read as drops
S_=np.fft.rfft(mus,axis=0); fr=np.fft.rfftfreq(N,1/SR)+1e-9; S_*=db(-2.5*np.exp(-(np.log2(fr/2000)/1.1)**2))[:,None]; mus=np.fft.irfft(S_,N,axis=0)  # room for the voice
mus*=db(SPEECH-rms(mus[int(6*SR):int(16*SR)]))
MU=mus*env([(5.7,-80),(5.9,-40),(7.6,-17),(16.75,-17),(17.1,-14),(RESUME,-14),(DUR-.03,-60),(DUR,-90)],N)

# ---------- master: one static gain, limiter run on three laps so the loop point is seamless ----------
stems=dict(film=F,voice=V,rain=RN,room=RM,fx=FX,music=MU); mix=sum(stems.values())
def lufs(x):
    sf.write("stems/_t.wav",x,SR,subtype="FLOAT"); o=subprocess.run(["ffmpeg","-hide_banner","-nostats","-i","stems/_t.wav","-af","ebur128=peak=true","-f","null","-"],capture_output=True,text=True).stderr
    o=o[o.rindex("Summary"):]; return float(o.split("I:")[1].split()[0]),float(o.split("Peak:")[1].split()[0])
def limit(x):
    sf.write("stems/_t.wav",np.concatenate([x]*3),SR,subtype="FLOAT")
    subprocess.run(["ffmpeg","-v","error","-y","-i","stems/_t.wav","-af","aresample=192000,alimiter=limit=0.8:attack=1:release=150:asc=1:level=0:latency=1,aresample=48000","-c:a","pcm_f32le","stems/_l.wav"],check=True)
    return sf.read("stems/_l.wav")[0][N:2*N]
G=-14-lufs(mix)[0]
for _ in range(3):
    out=limit(mix*db(G)); I,TP=lufs(out); G+=-14-I
out=limit(mix*db(G)); I,TP=lufs(out)
pre=20*np.log10(np.abs(mix*db(G)).max())
sf.write("reel17-audio-r1.wav",out,SR,subtype="PCM_24")
for n_,x in stems.items(): sf.write(f"stems/{n_}.wav",x*db(G),SR,subtype="PCM_24")
for t_ in("_t","_l"): os.remove(f"stems/{t_}.wav")
subprocess.run(["ffmpeg","-v","error","-y","-i","reel17-audio-r1.wav","-b:a","256k","reel17-audio-r1.mp3"],check=True)
# the picture clip needs the whole film: fetch.py projects/reel14-darwaza/video/r14p/darwaza-r14p.mp4
if Path("src/darwaza-r14p.mp4").exists(): subprocess.run(["ffmpeg","-v","error","-y","-ss",f"{17/30:.6f}","-i","src/darwaza-r14p.mp4","-frames:v","45","-t","1.5","-c:v","libx264","-crf","14","-pix_fmt","yuv420p","-c:a","aac","-b:a","256k","src/fall-clip.mp4"],check=True)

T0=FILM0
sounds=[dict(kind="film",id="film sound, full",start=0,end=1.5,film_time=[round(T0,3),round(T0+1.5,3)]),
 dict(kind="film",id="the thud",start=1.0,end=1.45,film_time=[1.567,2.0]),
 dict(kind="film",id="film narrows to small desk speakers",start=1.5,end=2.6),
 dict(kind="film",id="film on desk speakers",start=2.6,end=KEY,film_time=[round(T0+2.6,3),round(T0+KEY,3)]),
 dict(kind="film",id="film plays again, opens to full (loop pre-roll)",start=round(RESUME,3),end=round(DUR,3),film_time=[0,round(T0,3)]),
 dict(kind="bed",id="rain on the window",start=1.5,end=round(DUR,3)),dict(kind="bed",id="quiet room",start=1.5,end=round(DUR,3)),
 dict(kind="beat",id="rain only",start=KEY+.12,end=CHAIR),
 dict(kind="music",id="Simple Duet (Kevin MacLeod)",start=5.9,end=round(DUR,3),file_time=[6.9,round(DUR+MSH,3)])]
sounds+=[dict(kind="fx",id=a_,start=b_,end=round(c_,3)) for a_,b_,c_ in s]
json.dump(dict(version="r1",length_s=round(DUR,4),frames=N_FR,fps=FPS,lufs=I,true_peak_db=TP,film_offset_s=round(T0,4),lines=timing,sounds=sorted(sounds,key=lambda d:d["start"])),open("timing.json","w"),indent=1)
print(f"length {DUR:.3f} s, {N_FR} frames, {I} LUFS, TP {TP} dB, pre-limiter peak {pre:.1f} dBFS, gain {G:.1f}")
for t in timing: print(t["id"],t["start"],t["end"])
