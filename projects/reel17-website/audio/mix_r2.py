#!/usr/bin/env python3
"""Reel 17 complete audio, r2 (DIRECTOR-R2.md). Run from anywhere: .venv-voice/bin/python projects/reel17-website/audio/mix_r2.py
Writes reel17-audio-r2.wav/.mp3, stems/r2/, timing-r2.json. Needs rubberband on the PATH. Deterministic; about 15 s."""
import json, subprocess, os
from pathlib import Path
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfiltfilt, sosfilt, fftconvolve
A = Path(__file__).resolve().parent; os.chdir(A); (A/"stems/r2").mkdir(parents=True,exist_ok=True)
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

def tame(x,top):  # smooth peak control on one stem: 2.5 ms look around, about 4:1 over `top` dB
    from scipy.ndimage import maximum_filter1d,minimum_filter1d
    e=maximum_filter1d(np.abs(x).max(1),241)+1e-9; g=minimum_filter1d(np.minimum(1,(e/db(top))**-.75),241); w_=np.hanning(243)[1:-1]
    return x*np.convolve(np.pad(g,120,mode="edge"),w_/w_.sum(),"valid")[:,None]
# levels tuned by measurement
BELL_IN=-11.0; FILMCEIL=-11.5; EMG=0.0; CADG=0.0; MUSLEV=(-16.0,-11.0,-19.5); BREATH=(6.53,6.82)
# ---------- timeline (reel seconds) ----------
FILM0 = 27238/48000                 # film time of reel frame 0 (her foot lifts), as in r1
KEY, CHAIR = 3.40, 3.95             # he taps the space bar: the film stops dead; the chair turns
TAKE = "voice/r2-take-3.mp3"
# line, take from, take to, where its words start in the reel (the pauses are the director's)
SEG = [("1",0.0,1.72,5.15),("2",1.95,5.24,7.02),("3a",5.50,6.95,11.02),("3b",7.20,10.62,12.90),("4a",10.93,12.13,16.90),("4b",12.33,13.36,18.36),("5",13.56,15.36,19.99)]
SITE = 10.62                        # he opens our website
CHAIR2, KEY2 = 21.80, 22.50
N_FR = 684; N = int(N_FR*SR/FPS); DUR = N/SR
SPEECH = -20.0                      # working speech level (active RMS), mastered later

# ---------- film: rebuilt from Darwaza's hook stems, without the words she says before the fall ----------
FILMDB = 2.47                       # the finished film against its hook stems (measured, sample aligned)
f0 = round(FILM0*SR); nf = int(KEY*SR)
fs = lambda n_: load(f"src/{n_}.wav",0,6)[f0:f0+nf]
mum = fs("voice-mummy"); mum[:int((1.5-FILM0)*SR)] = 0            # only her breaths on the floor stay
THUD = 1.0
# the doorbell, new: a fresh ding on frame 0, then every 1.24 s; inside until the thud, muffled and far after it
craw = load("src/fs-709948_3199363.mp3",ch=1)[:,0]; on=int(np.argmax(np.abs(craw)>np.abs(craw).max()*db(-24)))
ding = bp(craw[on-int(.002*SR):int(2.86*SR)],180); k=int(.35*SR); ding[-k:]*=np.linspace(1,0,k)**2; ding[:96]*=np.linspace(0,1,96)
bell = np.zeros(nf)
for b_ in (0,1.24,2.48):
    i=int(b_*SR); c=ding[:nf-i]; bell[i:i+len(c)]+=c
bell = np.repeat((bell/np.sqrt((bell**2).mean())*db(SPEECH))[:,None],2,1)
ins = bp(bell,None,9000); ins = (ins+wet(ins,ir(.7),-8))*env([(0,BELL_IN+3),(.2,BELL_IN+3),(.6,BELL_IN),(THUD-.15,BELL_IN),(THUD-.05,BELL_IN-5)],nf)
far = bp(bell,None,1500); far = far*.45+wet(far,ir(1.4,5,1800),-1); far = far/np.sqrt((far**2).mean())*db(SPEECH)*env([(THUD,-20),(THUD+.5,-16),(KEY,-14)],nf)
g_=np.clip((np.arange(nf)/SR-THUD)/.006,0,1)[:,None]; bells=ins*(1-g_)+far*g_
FG = -4.0                           # film level against the speech, as in r1
full = (fs("beds")+fs("fx")+mum)*db(FILMDB)+bells*db(4.7+FILMDB)
def small(x): return .5*(lambda m:(m+wet(m,ir(.25,5),-17)))(np.repeat(bp(x.mean(1,keepdims=True),380,5200),2,1))*2
sm = small(full); a=np.clip((np.arange(nf)/SR-1.5)/1.1,0,1); a=(.5-.5*np.cos(np.pi*a))[:,None]
smg = SPEECH-9-rms(sm[int(2.45*SR):])          # what still plays on the desk speakers sits 9 dB under his voice
F = np.zeros((N,2)); F[:nf] = full*(1-a)*db(FG)+sm*a*db(smg)
k=int(.008*SR); F[nf-k:nf]*=np.linspace(1,0,k)[:,None]; F[:24]*=np.linspace(0,1,24)[:,None]
p=np.sqrt(np.convolve((F**2).max(1),np.ones(240)/240,"same"))+1e-9; F*=(np.minimum(1,(p/db(FILMCEIL))**-.6))[:,None]   # the thud is tamed here, not on the bus
F=tame(F,SPEECH+11)

# ---------- voice ----------
V = np.zeros((N,2)); timing=[]
raw = bp(load(TAKE,ch=1),80)
roman = {"1":"Arre, aap!","2":"Sab poochte hain, ye videos kaise banate ho?","3a":"Toh maine website bana di.","3b":"Kahani, awaaz, tasveerein, sab step by step.","4a":"Aap bhi bana sakte ho.","4b":"Link bio mein.","5":"Chalo, milte hain next video mein."}
for i,s,e,t0 in SEG:
    x=raw[int(s*SR):int(e*SR)].copy(); f=int(.012*SR); x[:f]*=np.linspace(0,1,f)[:,None]; x[-f:]*=np.linspace(1,0,f)[:,None]
    words_=x[:int(1.2*SR)] if i=="1" else x                                  # line 1 carries his small breath out after the words
    x*=db(SPEECH-rms(words_))
    p=np.sqrt(np.convolve((x[:,0]**2),np.ones(1440)/1440,"same"))+1e-9        # light levelling over -17, 30 ms
    x*=(np.minimum(1,(p/db(SPEECH+3))**-.4))[:,None]
    x=tame(x,SPEECH+10)*db(1.7)
    act=np.abs(x[:,0])>db(-46); o=int(act.argmax()); j=int(t0*SR)-o; V[j:j+len(x)]+=np.repeat(x,2,1)
    if i=="1": act[int(1.2*SR):]=False
    timing.append(dict(kind="line",id=i,text=roman[i],start=round(t0,3),end=round((j+len(x)-int(act[::-1].argmax()))/SR,3),take_from=s,cut_at=round(j/SR,3)))
V += wet(V,ir(.35),-20)
L = {t["id"]:t for t in timing}; S_=lambda i:L[i]["start"]; E_=lambda i:L[i]["end"]

# ---------- rain on the window, quiet room ----------
rain = load("src/fs-557376_6652872-hq.mp3",4,DUR+1)[:N]; rain=bp(rain,150,7500); rain*=db(SPEECH-rms(rain))
q=np.sqrt(fftconvolve((rain**2).mean(1),np.ones(SR*2)/(SR*2),"same")+1e-12); rain/= (q/np.median(q))[:,None]**.6   # calm the heavy gusts
RN = rain*env([(1.5,-70),(1.9,-34),(2.7,-23),(KEY,-20),(S_("1")-.2,-20),(S_("1")+.5,-25),(E_("4a"),-26),(E_("4a")+.2,-24),(S_("4b"),-26),(21.6,-26),(22.0,-23),(22.42,-24),(22.74,-75),(DUR,-90)],N)
room = load("src/fs-635732_612689.mp3",20,DUR+1)[:N]; room=bp(room,300,5000); room*=db(SPEECH-rms(room))
RM = room*env([(1.5,-80),(2.7,-37),(22.42,-37),(22.74,-85),(DUR,-90)],N)

# ---------- keys and chair (real recordings) ----------
FX = np.zeros((N,2))
def put(p,ss,t,at,lev,pan=0,lo=None,hi=None,fi=.004,fo=.05,align=False):
    x=load(p,ss,t,1)[:,0]
    x=bp(x,lo,hi)
    if align: o=int(np.argmax(np.abs(x)>np.abs(x).max()*db(-14))); o=max(0,o-int(.003*SR)); x=x[o:]
    a_,b_=int(fi*SR),int(fo*SR); x[:a_]*=np.linspace(0,1,a_); x[-b_:]*=np.linspace(1,0,b_)**2
    x*=db(SPEECH+lev-20*np.log10(np.abs(x).max())); y=np.stack([x*np.cos((pan+1)*np.pi/4),x*np.sin((pan+1)*np.pi/4)],1)*2**.5
    y=np.concatenate([y,np.zeros((int(.3*SR),2))]); y=y+wet(y,ir(.35),-16); j=int(at*SR); y=y[:N-j]; FX[j:j+len(y)]+=y; return min(DUR,at+len(x)/SR)
K_="src/fs-494398.mp3"; C_="src/fs-461815.mp3"; s=[]
s.append(("space bar: film stops dead",KEY,put(K_,13.80,.32,KEY-.003,+7,.08,lo=120,align=True)))
s.append(("chair turns to us",CHAIR,put(C_,4.38,.72,CHAIR,-1,0,lo=120,hi=7000,fi=.06,fo=.18)))
s.append(("soft key: our website opens",SITE,put(K_,17.90,.28,SITE-.003,+3,.08,lo=120,hi=6000,align=True)))
s.append(("chair turns back, softer",CHAIR2,put(C_,2.80,.55,CHAIR2,-6,0,lo=120,hi=6000,fi=.08,fo=.18)))
s.append(("space bar: the film plays again",KEY2,put(K_,19.40,.28,KEY2-.003,+3,.08,lo=120,align=True)))
k=int(.02*SR); FX[-k:]*=np.linspace(1,0,k)[:,None]

# ---------- music: "Clear Air" ----------
# file 21.2 single guitar notes > 28.26 second A section, downbeat, soft piano joins (THE LIFT) > 32.7 sparse > 38.86 Em, two notes >
# 168.04 its own closing cadence (that part of the track is a semitone higher and 9% slower: brought to match) > 172.18 last chord.
K1=1.17; K2=K1*.4835/.4412          # file seconds per reel second: 68 > about 80 BPM
def rb(a_,b_,k_,semis=0):
    sf.write("stems/r2/_a.wav",load("src/clear-air.mp3",a_,b_-a_),SR,subtype="FLOAT")
    subprocess.run(["rubberband","-q","-3","-t",str(1/k_),"-p",str(semis),"stems/r2/_a.wav","stems/r2/_b.wav"],check=True,capture_output=True); return sf.read("stems/r2/_b.wav")[0]
LIFT=E_("3a")+.12
mus=np.zeros((N,2)); marks={}
def lay(a_,b_,anchor,at,k_,semis=0,fi=.03,fo=.09):   # play file a_ to b_, with file time `anchor` landing on reel time `at`
    pad=.4; x=rb(a_-pad,b_+pad,k_,semis); i0=int((pad)/k_*SR); n=int((b_-a_)/k_*SR); x=x[i0:i0+n+int(fo*SR)].copy()
    p_,q_=int(fi*SR),int(fo*SR); x[:p_]*=np.sin(np.linspace(0,np.pi/2,p_))[:,None]; x[-q_:]*=np.cos(np.linspace(0,np.pi/2,q_))[:,None]
    j=int((at-(anchor-a_)/k_)*SR); x=x[:N-j]; mus[j:j+len(x)]+=x*db(lay.g); return j/SR
lay.g=0
marks["enter"]=lay(21.17,35.28,28.26,LIFT,K1,fi=.02); em=LIFT+(35.32-28.26)/K1
lay.g=EMG; lay(38.82,39.72,38.86,em,K1); an=em+2*.4412/K1
lay.g=CADG; lay(168.00,169.24,168.04,an,K2,-1); c2=an+(169.28-168.04)/K2
lay(170.20,176,170.24,c2,K2,-1); LAST=c2+(172.18-170.24)/K2
marks.update(lift=LIFT,answer=an,last=LAST); print("music",{a_:round(b_,2) for a_,b_ in marks.items()})
w=fftconvolve((mus**2).mean(1),np.ones(int(1.2*SR))/(1.2*SR),"same"); lv=10*np.log10(np.maximum(w,1e-9)); i6,i21=int(marks["enter"]*SR),int(LAST*SR)
ref=np.median(lv[i6:i21]); g=np.clip((ref-lv)*.6,-5,6); g[:i6+int(.6*SR)]=g[i6+int(.6*SR)]; g[i21:]=g[i21]; mus*=db(g)[:,None]   # its own rests must not read as drops
Q=np.fft.rfft(mus,axis=0); fr=np.fft.rfftfreq(N,1/SR)+1e-9; Q*=db(-2.5*np.exp(-(np.log2(fr/2000)/1.1)**2))[:,None]; mus=np.fft.irfft(Q,N,axis=0)  # room for the voice
mus*=db(SPEECH-rms(mus[i6:i21]))
UN,GAP,THIN=MUSLEV
# one target per stretch (gap or line); the track's own loud and thin bars are measured there and corrected, so the plan is what is heard
Z=[(marks["enter"],S_("2")-.17,GAP),(S_("2"),E_("2"),UN),(E_("2")+.15,S_("3a")-.17,GAP),(S_("3a"),E_("3a")-.1,UN),(LIFT,S_("3b")-.15,GAP+1),(S_("3b"),E_("3b"),UN+.5),(E_("3b")+.1,S_("4a")-.1,THIN+3.5),
 (S_("4a"),E_("4a"),THIN),(E_("4a")+.06,S_("4b")-.06,THIN+2),(S_("4b"),E_("4b")-.14,THIN),(an,S_("5")-.15,GAP+.5),(S_("5"),E_("5")-.1,UN),(LAST,22.08,GAP+1)]
pts=[(6.0,0)]
for a_,b_,t_ in Z:
    v_=t_-(20*np.log10(np.sqrt((mus[int(a_*SR):int(b_*SR)]**2).mean()))-SPEECH); pts+=[(a_,float(np.clip(v_,-32,-2))),(b_,float(np.clip(v_,-32,-2)))]
pts[0]=(6.0,pts[1][1]); print("music gain",[(round(a_,2),round(b_,1)) for a_,b_ in pts])
MU=mus*env(pts+[(22.46,-60),(22.5,-90)],N)

# ---------- master: one static gain, limiter run on three laps so the loop point is seamless ----------
stems=dict(film=F,voice=V,rain=RN,room=RM,fx=FX,music=MU); mix=sum(stems.values())
def lufs(x):
    sf.write("stems/r2/_t.wav",x,SR,subtype="FLOAT"); o=subprocess.run(["ffmpeg","-hide_banner","-nostats","-i","stems/r2/_t.wav","-af","ebur128=peak=true","-f","null","-"],capture_output=True,text=True).stderr
    o=o[o.rindex("Summary"):]; return float(o.split("I:")[1].split()[0]),float(o.split("Peak:")[1].split()[0])
def limit(x):
    sf.write("stems/r2/_t.wav",np.concatenate([x]*3),SR,subtype="FLOAT")
    subprocess.run(["ffmpeg","-v","error","-y","-i","stems/r2/_t.wav","-af","aresample=192000,alimiter=limit=0.8:attack=1:release=150:asc=1:level=0:latency=1,aresample=48000","-c:a","pcm_f32le","stems/r2/_l.wav"],check=True)
    return sf.read("stems/r2/_l.wav")[0][N:2*N]
G=-14-lufs(mix)[0]
for _ in range(3):
    out=limit(mix*db(G)); I,TP=lufs(out); G+=-14-I
out=limit(mix*db(G)); I,TP=lufs(out)
pre=20*np.log10(np.abs(mix*db(G)).max())
sf.write("reel17-audio-r2.wav",out,SR,subtype="PCM_24")
for n_,x in stems.items(): sf.write(f"stems/r2/{n_}.wav",x*db(G),SR,subtype="FLOAT")
for t_ in("_t","_l","_a","_b"): os.remove(f"stems/r2/{t_}.wav")
subprocess.run(["ffmpeg","-v","error","-y","-i","reel17-audio-r2.wav","-b:a","256k","reel17-audio-r2.mp3"],check=True)

r_=lambda v:round(float(v),3); T0=FILM0
sounds=[dict(kind="film",id="film sound, full",start=0,end=1.5,film_time=[r_(T0),r_(T0+1.5)]),
 dict(kind="film",id="doorbell",start=0,end=KEY,dings=[0,1.24,2.48]),
 dict(kind="film",id="foot, trip, gasp, thud, breath",start=.23,end=1.9,at=[.23,.47,.77,1.0,1.45]),
 dict(kind="film",id="film narrows to small desk speakers",start=1.5,end=2.6),
 dict(kind="film",id="film on desk speakers",start=2.6,end=KEY,film_time=[r_(T0+2.6),r_(T0+KEY)]),
 dict(kind="bed",id="rain on the window",start=1.5,end=22.74),dict(kind="bed",id="quiet room",start=1.5,end=22.74),
 dict(kind="beat",id="rain only",start=KEY+.12,end=CHAIR),
 dict(kind="voice",id="his small breath out",start=BREATH[0],end=BREATH[1]),
 dict(kind="music",id="Clear Air (Kevin MacLeod)",start=r_(marks["enter"]),end=22.46,lift=r_(LIFT),answer=r_(an),last_chord=r_(LAST),joins=[r_(em),r_(an),r_(c2)])]
sounds+=[dict(kind="fx",id=a_,start=b_,end=r_(c_)) for a_,b_,c_ in s]
P_=[("he senses us",KEY,CHAIR),("he finds us",CHAIR+.70,S_("1")),("he takes us in",E_("1"),S_("2")),("a thought, he opens the site",E_("2"),S_("3a")),("he shows it",E_("3a"),S_("3b")),("he turns it to us",E_("3b"),S_("4a")),("it sinks in",E_("4a"),S_("4b")),("it lands",E_("4b"),S_("5")),("last look",E_("5"),CHAIR2)]
pauses=[dict(id=a_,start=r_(b_),end=r_(c_),length=r_(c_-b_)) for a_,b_,c_ in P_]
json.dump(dict(version="r2",length_s=round(DUR,4),frames=N_FR,fps=FPS,lufs=I,true_peak_db=TP,film_offset_s=round(T0,4),take=TAKE,lines=timing,pauses=pauses,sounds=sorted(sounds,key=lambda d:d["start"])),open("timing-r2.json","w"),indent=1)
print(f"length {DUR:.3f} s, {N_FR} frames, {I} LUFS, TP {TP} dB, pre-limiter peak {pre:.1f} dBFS, gain {G:.1f}")
for t in timing: print(t["id"],t["start"],t["end"])
print("pauses",[(p["id"],p["length"]) for p in pauses])
