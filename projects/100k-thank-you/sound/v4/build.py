"""100K thank-you: version 4, 31.4 s audio (v3 + a soft gust whoosh at 1.8 for the dust sweep; V4-BRIEF). Rebuild: .venv-voice/bin/python projects/100k-thank-you/sound/v4/build.py [stem folder]"""
import subprocess, json, os, sys, tempfile
import numpy as np
from scipy.signal import butter, sosfilt, sosfiltfilt, fftconvolve, stft, istft
from scipy.ndimage import median_filter
import soundfile as sf
os.chdir(os.path.dirname(os.path.abspath(__file__)))
TMP=tempfile.mkdtemp()+'/'; SRC='../src/'; MUS='../music/'
SLAM,GUST,BOOM,SWELL,WHOOSH=0.,-24.,-12.,-30.,-20.   # v3 and v4 levels, dB
SR=48000; T=31.4; N=int(round(SR*T)); db=lambda d:10**(d/20)
def load(f,ss=0,t=None,ch=2,tempo=1.0,rate=1.0):
    c=["ffmpeg","-v","error","-ss",str(ss)]+(["-t",str(t)] if t else [])+["-i",f]
    af=[]
    if rate!=1: af+=[f"asetrate={int(SR*rate)}" if False else f"aresample={SR},asetrate={int(SR*rate)},aresample={SR}"]
    if tempo!=1: af+=[f"atempo={tempo}"]
    if af: c+=["-af",",".join(af)]
    b=subprocess.run(c+["-ac",str(ch),"-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout
    return np.frombuffer(b,np.float32).reshape(-1,ch).astype(float)
def flt(x,kind,f,o=2): return sosfilt(butter(o,f,kind,fs=SR,output="sos"),x,axis=0)
def fade(x,i=.01,o=.03):
    x=x.copy(); a=int(i*SR); b=int(o*SR)
    if a: x[:a]*=np.linspace(0,1,a)[:,None]
    if b: x[-b:]*=np.linspace(1,0,b)[:,None]
    return x
def put(bus,x,at,g=0.,pan=0.):
    if x.shape[1]==1: x=np.repeat(x,2,1)
    x=x*db(g)*np.array([np.cos((pan+1)*np.pi/4),np.sin((pan+1)*np.pi/4)])*2**.5 if pan else x*db(g)
    i=int(round(at*SR)); n=min(len(x),N-i); bus[i:i+n]+=x[:n]
def env(pts):
    t,d=zip(*pts); return db(np.interp(np.arange(N)/SR,t,d))[:,None]
def lufs(f):
    r=subprocess.run(["ffmpeg","-hide_banner","-nostats","-i",f,"-af","ebur128=peak=true","-f","null","-"],capture_output=True,text=True).stderr
    s=r[r.rfind("Summary"):]; g=lambda k:float(s.split(k)[1].split()[0]); return g("I:"),g("Peak:")
def lufs_x(x):
    sf.write(TMP+"l.wav",x,SR,subtype="FLOAT"); return lufs(TMP+"l.wav")[0]
def ir(rt,seed,lp,early):
    r=np.random.default_rng(seed); n=int(rt*1.2*SR); t=np.arange(n)/SR
    h=r.standard_normal((n,2))*10**(-3*t/rt)[:,None]; h=flt(flt(h,"low",lp),"high",250); h/=np.sqrt((h**2).sum(0)).mean()
    for ms,g in early: h[int(ms*SR/1000)]+=g
    return h
def wet(x,h): return np.stack([fftconvolve(x[:,0],h[:,k]) for k in (0,1)],1)
def tame(x,ceil):
    p=db(ceil); return p*np.tanh(x/p)
def comp(x,thr,ratio):
    e=np.abs(x).max(1); a=np.exp(-1/(.004*SR)); r=np.exp(-1/(.12*SR)); y=np.empty_like(e); s=0.
    for i,v in enumerate(e): s=v+(a if v>s else r)*(s-v); y[i]=s
    over=np.maximum(20*np.log10(y+1e-9)-thr,0); return x*db(-over*(1-1/ratio))[:,None]

# ---------- voices: `at` = when the SOUND starts ----------
V="../../media/voice/lines/"; LINES=[ # id, file, from, to, at, kind, pan, text
 ("01c","01c-sourabh-followers",0,2.96,6.20,"hero",0,"Do mahine. Hundred K followers."),
 ("02c-1","02c-mummy-hero",.05,1.30,9.40,"off",-.40,"O hero!"),
 ("02c-2","02c-mummy-hero",1.36,2.33,11.10,"mid1",0,"Jaldi chal,"),
 ("02c-3","02c-mummy-hero",2.37,4.32,12.30,"mid",-.15,"kachre wali gaadi nikal jaayegi!"),
 ("03-1","03-sourabh-thank-you",0,2.5,16.50,"close",0,"Thank you, mujh par bharosa karne ke liye."),
 ("03-2","03-sourabh-thank-you",2.6,4.99,19.30,"close",0,"Aise hi nayi nayi kahaniyan laata rahunga."),
 ("04c-1","04c-mummy-kachra",.05,1.25,22.00,"far",-.22,"Thank you ho gaya?"),
 ("04c-2","04c-mummy-kachra",1.54,2.42,23.90,"mid",0,"Ab kachra phenk.")]
TARGET={"hero":-12.3,"off":-14.6,"far":-14.6,"mid1":-14.2,"mid":-13.6,"close":-12.8}   # v1 loudness
hall=ir(1.6,3,3500,[]); lane=ir(.45,5,4500,[(23,.5),(41,.35),(67,.2)])
voice=np.zeros((N,2)); vt=[]; gains={}
for id_,f,a,b,at,k,pan,txt in LINES:
    x=fade(load(V+f+".wav",a,b-a,1),.012,.03); x=flt(x,"high",80)
    if k=="hero": x=x+.25*flt(x,"low",220)
    if k!="hero" and k!="close": x=flt(x,"high",150 if k in("far","off") else 110)
    if k in("far","off"): x=.8*x+.2*flt(x,"low",5000)
    if k=="off": x=.75*x+.25*flt(x,"low",3200)
    x=x/np.abs(x).max()*.5
    x=comp(x,-18,2.5); x*=db(TARGET[k]-lufs_x(np.concatenate([np.repeat(x,2,1),np.zeros((int(.5*SR),2))])))
    q=np.where(np.abs(x).max(1)>.03)[0]; at0=at-q[0]/SR
    put(voice,x,at0,0,pan)
    w={"hero":(hall,-17),"off":(lane,-10),"far":(lane,-13),"mid1":(lane,-17),"mid":(lane,-19),"close":(lane,-24)}[k]; put(voice,wet(x,w[0]),at0,w[1])
    vt.append(dict(id=id_,who="Mummy" if "mummy" in f else "Sourabh",text=txt,file=f+".wav",fileFrom=a,fileTo=b,fileAt=round(at0,3),start=round(at,2),end=round(at0+q[-1]/SR,2)))

# ---------- bed (never cut) and effects ----------
rms=lambda x:20*np.log10(np.sqrt((x**2).mean()))
fx=np.zeros((N,2)); bed=np.zeros((N,2))
air=flt(flt(load(SRC+"birds_balcony.wav",7.9,31.5),"high",140),"low",2500); bed+=air[:N]*db(-49-rms(air))          # lane air, one take 0 to 31.4
wind=flt(flt(load(SRC+"wind_352721.ogg",25,31.5),"high",300),"low",5000); wind*=db(-36-rms(wind))
bed+=wind[:N]*env([(0,-12),(.4,0),(1,-2),(5.9,-3),(6.3,-6),(9.2,-6),(9.5,-4),(10.1,-28),(10.4,-60),(25.2,-60),(25.35,-22),(25.8,-4),(30.6,-3),(31.4,-14)])
b=flt(load(SRC+"birds_balcony.wav",7.9,31.5),"high",1500)[:N]; b*=db(-41-rms(b[int(10.7*SR):int(24.9*SR)]))
bed+=b*env([(0,-80),(10.6,-60),(11.0,-14),(11.4,0),(14.0,1),(14.4,4),(14.9,3),(15.1,0),(15.7,0),(16.4,-5),(21.8,-4),(23.2,-1),(24.5,0),(24.8,-12),(25.0,-60),(31.4,-80)])
bed*=env([(0,-40),(.1,0),(31.25,0),(31.4,-50)])
bag=flt(load(SRC+"Plastic_bag.ogg",14.36,.72),"high",180); bag*=db(-24.5-rms(bag)); put(fx,tame(fade(bag,.03,.2),-11),12.45,0,-.1)
horn=flt(flt(load(SRC+"Car_Horn.wav",.5,.26,rate=.94),"low",3500),"high",250); horn/=np.abs(horn).max(); h=fade(horn,.01,.08)
for at,g in((15.0,-21),(15.30,-22)): put(fx,h,at,g,.5); put(fx,wet(h[:,:1],ir(.9,9,1800,[])),at,g-9)
sw=flt(load(SRC+"Plastic_bag.ogg",10.6,.62),"high",200); sw*=db(-26-rms(sw)); put(fx,tame(fade(sw,.06,.15),-12),25.62)

# ---------- v3: the foot SLAM at 0.600, its gust, the end booms (all in fx, so in both mixes) ----------
bed*=env([(0,0),(.36,0),(.46,-30),(.60,-34),(.62,-30),(.80,0),(31.4,0)])          # near silence before the hit
def tail(n): return np.arange(int(n*SR))/SR
def rec(f,ss,t,rate=1.0):      # a recording from its first hard sample
    x=load(f,ss,t,rate=rate); e=np.abs(x).max(1); j=np.argmax(e>.3*e.max()); x=x[max(0,j-int(.001*SR)):]; return x/np.abs(x).max()
def sweep(f0,f1,tau,t): return np.sin(2*np.pi*np.cumsum(f1+(f0-f1)*np.exp(-t/tau))/SR)
t=tail(1.25); sub=sweep(70,42,.10,t)*np.exp(-t/.30)*np.minimum(1,t/.004)                 # sub boom, about 0.8 s
t2=tail(.6); body=np.tanh(2.2*sweep(260,128,.045,t2)*np.exp(-t2/.13))*np.minimum(1,t2/.0015)   # weight a phone can play
rg=np.random.default_rng(18); t3=tail(.5)
slap=flt(flt(rg.standard_normal((len(t3),2)),"low",3200),"high",120)*np.exp(-t3/.035)[:,None]; slap/=np.abs(slap).max()
stone=rec("../v3/src/fs675741.mp3",1.5,.75,rate=.80); rub=rec("../v3/src/fs554148.mp3",0,1.45)
rub=flt(rub,"high",90); n=len(rub); tt=np.arange(n)/SR; rub=rub*np.interp(tt,[0,.12,.35,.8,1.0,1.4],[1,.8,.75,.45,.25,0])[:,None]
deb=rec("../v3/src/fs550342.mp3",25.0,1.35); deb=flt(deb,"high",350); deb=fade(deb,.03,.6)
slam=np.zeros((N,2))
put(slam,np.repeat(sub[:,None],2,1),.6,-5); put(slam,np.repeat(body[:,None],2,1),.6,-5); put(slam,slap,.6,-3)
put(slam,fade(stone,0,.15),.6,-1); put(slam,fade(rub,0,.3),.6,-1); put(slam,deb,.68,-11)
dry=flt(slam[:,:1],"high",150); put(slam,wet(dry[int(.6*SR):int(1.5*SR)],ir(.7,21,3000,[(19,.5),(37,.3)])),.6,-24)
slam=tame(slam,-1.0)*env([(0,0),(1.45,0),(1.9,-60),(1.95,-120),(31.4,-120)]); slam[:int(.599*SR)]=0
put(fx,slam[int(.599*SR):int(1.96*SR)],.599,SLAM)
# gust: real wind plus hissing dust, thrown outwards from 0.62
tg=tail(1.3); ge=np.interp(tg,[0,.10,.30,.70,1.25,1.3],[0,1,.75,.35,.02,0])[:,None]
gw=flt(flt(load(SRC+"wind_352721.ogg",25,1.3),"high",200),"low",6000)[:len(tg)]; gw/=np.sqrt((gw**2).mean())
gd=flt(flt(rg.standard_normal((len(tg),2)),"high",700),"low",4500); gd/=np.sqrt((gd**2).mean()); gl=flt(flt(rg.standard_normal((len(tg),2)),"high",160),"low",600); gl/=np.sqrt((gl**2).mean())
put(fx,(gw[:len(tg)]+.5*gd+.8*gl)*ge,.62,GUST)
# v4: soft whoosh 1.65 to 1.95, loudest at 1.80, as the dust is swept off
tw=tail(.46); we=np.interp(tw,[0,.08,.20,.32,.46],[0,.25,1,.30,0])[:,None]**1.3; rw=np.random.default_rng(54)
nz=rw.standard_normal((len(tw),2)); wl,wm,wh=[flt(flt(nz,"high",a),"low",b) for a,b in((180,600),(500,1600),(1200,4200))]
wl,wm,wh=[x/np.sqrt((x**2).mean()) for x in(wl,wm,wh)]; c=np.interp(tw,[0,.20,.46],[0,1,.2])[:,None]
wh_=.7*wl+wm*(.4+.6*c)+.75*wh*c; pn=np.interp(tw,[0,.10,.32,.46],[.5,.5,-.5,-.5])[:,None]*np.pi/4+np.pi/4; put(fx,wh_*we*np.concatenate([np.cos(pn),np.sin(pn)],1)*2**.5,1.60,WHOOSH)   # right to left, the way the dust blows

# end: low swell 26.9, boom under "100K" 27.7, lighter boom under "THANK YOU" 28.9
def boom(f1,g_h,tl):
    t=tail(tl); r=np.random.default_rng(int(f1)); x=sweep(f1*1.5,f1,.08,t)*np.exp(-t/.55)+.40*np.sin(2*np.pi*f1*2*t)*np.exp(-t/.40)+g_h*np.sin(2*np.pi*f1*4*t)*np.exp(-t/.30)
    z=flt(flt(r.standard_normal((len(t),1)),"low",300),"high",60)[:,0]; x=x+.35*z/np.abs(z).max()*np.exp(-t/.12)
    x=x*np.minimum(1,t/.012); x=np.repeat(x[:,None],2,1); return fade(x/np.abs(x).max(),0,.4)
for at,f1,g,tl in((27.7,36.7,BOOM,2.4),(28.9,49.0,BOOM-4,2.2)):
    x=boom(f1,.30,tl); put(fx,x,at,g); put(fx,wet(flt(x[:,:1],"high",70),ir(1.8,31,900,[])),at,g-17)
ts=tail(3.6); z=flt(flt(np.random.default_rng(41).standard_normal((len(ts),2)),"low",220),"high",70); z/=np.sqrt((z**2).mean())
tone=sum(a*np.sin(2*np.pi*f*ts+p) for f,a,p in((36.7,.6,0),(73.4,1,1),(73.7,.7,2),(110.2,.5,3),(146.8,.45,4)))[:,None]/1.1
put(fx,(tone+.45*z)*np.interp(ts,[0,.8,1.2,2.0,3.6],[0,1,.7,.6,0])[:,None]**1.5,26.9,SWELL)

# ---------- music ----------
def softpad():   # v1's soft thank-you theme: theme A, drums removed, 8% slower
    x=load(MUS+"A-fs716385-above-the-sky.mp3",18.2,6.6); out=[]
    for c in (0,1):
        f,t,Z=stft(x[:,c],SR,nperseg=4096,noverlap=3072); M=np.abs(Z)
        H=median_filter(M,(1,41)); P=median_filter(M,(31,1)); Z2=Z*(H**2/(H**2+P**2+1e-9)); out.append(istft(Z2,SR,nperseg=4096,noverlap=3072)[1])
    y=np.stack(out,1); sf.write(TMP+"p.wav",y,SR); y=load(TMP+"p.wav",tempo=.92)
    y=flt(flt(y,"low",1500),"high",140); n=len(y); y=y+np.stack([fftconvolve(y[:,k],hall[:,k])[:n] for k in(0,1)],1)*db(-6)
    m=np.zeros((N,2)); put(m,y,15.6); m*=db(-30-rms(y))
    return m*env([(0,-120),(15.6,-60),(15.8,-12),(16.1,3),(16.35,2),(16.6,-2),(18.6,-2),(18.8,2.5),(19.15,2.5),(19.4,-2),(20.9,-1.5),(21.45,-6),(21.75,-60),(21.8,-120),(31.4,-120)])
dhol=load(SRC+"dhol-fs172446.mp3",4.13,8.6); tr=load(SRC+"trailerhit-fs204728.mp3",.27,3.5); tr2=load(SRC+"trailerhit-fs204728.mp3",9.2,2.2); tk=load(SRC+"taiko-fs621296.mp3",46.36,.85)
def onset(x):
    e=np.abs(x).max(1); j=np.argmax(e>.25*e.max()); return x[max(0,j-int(.004*SR)):]
tr,tr2,tk=[onset(x) for x in(tr,tr2,tk)]
for x in(tr,tr2,tk): x/=np.abs(x).max()
def sat(x): return .8*x+.2*np.tanh(3*flt(x,"low",400))
# theme A is 80 bpm (beat .75 s). Part 1 at 1.0096x: 8 beats .6 to 5.8 on the bar hit at source 12.24. Part 2 at .9375x: beats on 25.3, 26.1, 30.9 = the track's own last chord.
T1,T2=1.0096,.9375; SS1,SS2=6.99,21.98
HITS=((.6,0,2.2),(2.829,-5,1.2),(4.314,-6,1.2),(5.8,1,.65),(26.1,0,2.2),(30.9,-2,.5))
def hero(f,hitg,dholg,level):
    m=np.zeros((N,2)); put(m,fade(load(f,SS1,9.5*T1,tempo=T1),.004,.05),.6); put(m,fade(load(f,SS2,6.2*T2,tempo=T2),.01,.02),25.3)
    m=.75*m+.25*flt(m,"high",90); A,B=slice(int(.6*SR),int(6*SR)),slice(int(25.3*SR),int(31*SR)); g=level-lufs_x(m[A]); m[:int(12*SR)]*=db(g); m[int(12*SR):]*=db(level-lufs_x(m[B]))
    d=np.zeros((N,2))
    for at,tp,lim in((.6,1.0227,9.4),(25.3,.95,6.1)):
        y=onset(load(SRC+"dhol-fs172446.mp3",4.13,8.6,tempo=tp)); y=flt(y/np.abs(y).max(),"high",60)[:int(lim*SR)]; put(d,fade(y,.001,1.0 if at<1 else .05),at)
    d*=db(level-lufs_x(d[A]))*db(dholg)
    m=(m+d)*env([(0,-120),(.596,-120),(.6,0),(5.6,0),(5.79,1.5),(5.98,1.5),(6.2,-16),(9.2,-16),(9.5,-17),(9.75,-25),(10.0,-50),(10.01,-120),(25.29,-120),(25.3,-20),(25.42,-2),(26.05,-1),(26.1,1),(30.9,1),(31.1,0),(31.39,-45),(31.4,-80)])
    h=np.zeros((N,2))
    for at,g,ring in HITS:
        put(h,fade(sat(tk),.001,.2),at,g); x=tr2 if at>5 else tr; put(h,fade(x[:int(ring*SR)],.001,.12),at,g-6)
    m+=h*db(hitg)*env([(0,0),(5.98,0),(6.25,-16),(9,-16),(9.4,-120),(25,-120),(25.2,0),(31.0,0),(31.4,-60)])
    sf.write(TMP+"h.wav",m,SR,subtype="FLOAT"); subprocess.run(["ffmpeg","-y","-v","error","-i",TMP+"h.wav","-af",f"aresample=192000,acompressor=threshold=-12dB:ratio=3:attack=15:release=180:knee=6:makeup=1.6,alimiter=limit={db(-3.5):.4f}:attack=2:release=150:level=0,aresample=48000",TMP+"h2.wav"],check=True)
    y=fit(load(TMP+"h2.wav")); y*=env([(0,0),(5.74,0),(5.8,1.8),(6.1,1),(6.25,0),(31.4,0)]); y[int(10.02*SR):int(25.28*SR)]=0; y[:int(.59*SR)]=0; return y
def fit(x): x=x[:N]; return np.pad(x,((0,N-len(x)),(0,0)))
themeA=hero(MUS+"A-fs716385-above-the-sky.mp3",-9,-5,-15.0); pad=softpad()
themeA*=env([(0,-6),(.6,-6),(.8,-6),(1.1,0),(31.4,0)])   # v3: the song comes in under the slam

# ---------- master ----------
def limit(x,ceil):
    sf.write(TMP+"i.wav",x,SR,subtype="FLOAT"); subprocess.run(["ffmpeg","-y","-v","error","-i",TMP+"i.wav","-af",f"aresample=192000,alimiter=limit={db(ceil):.5f}:attack=1:release=150:level=0,aresample=48000","-c:a","pcm_f32le",TMP+"o.wav"],check=True); return fit(load(TMP+"o.wav"))
vl=limit(voice,-2.6); G=-.9
base=vl+bed+fx+pad
for name,x in(("mix-A",base+themeA),("stem-final",base)):
    raw=20*np.log10(np.abs(x*db(G)).max()); y=limit(x*db(G),-1.5); sf.write(name+".wav",y,SR,subtype="PCM_24"); print(name,"LUFS, TP",lufs(name+".wav"),"pre-limiter peak %.1f"%raw)
subprocess.run(["ffmpeg","-y","-v","error","-i","mix-A.wav","-b:a","192k","mix-A.mp3"],check=True)
ST=sys.argv[1] if len(sys.argv)>1 else TMP; os.makedirs(ST,exist_ok=True)
for n,x in(("voice",vl),("bed",bed),("fx",fx),("pad",pad),("A",themeA)): sf.write(f"{ST}/{n}.wav",x*db(G),SR,subtype="FLOAT")
C=lambda *a:[dict(at=t,what=w) for t,w in a]
json.dump(dict(length=T,fps=30,frames=942,lines=vt,joins=[1.8,3.7,5.6,10.6,12.4,14.5,15.9,23.4,25.4],cues=C((0,"lane air (0 to 31.4, never cut) and wind"),(.4,"wind sinks to near silence"),(.6,"foot SLAM: boom, thud, stones; hero song starts, 6 dB under until 1.1"),(.62,"gust blows out with the dust"),
 (2.83,"small drum, on the bar"),(4.31,"small drum"),(5.8,"BIGGEST note and drum: his face"),(6.0,"song drops low under his line, down by 6.2"),(9.5,"song and wind fade, gone by 10.0"),(10.0,"hush, lane air only"),
 (11.0,"sparrows in"),(12.45,"plastic rustle"),(14.75,"sparrow, a little louder 14.4 to 15.7"),(15.0,"far truck horn 1"),(15.3,"far truck horn 2"),(15.8,"soft thank-you theme in"),(21.7,"soft theme gone"),
 (24.8,"sparrows out, lane air only"),(25.3,"song and wind back"),(25.62,"bag rustle, going up"),(26.1,"bag on shoulder: biggest drum"),(1.8,"soft gust whoosh, the dust sweep"),(26.9,"low swell"),(27.7,"soft deep boom: 100K"),(28.9,"lighter boom: THANK YOU"),(30.9,"last drum, last chord"),(31.4,"end"))),open("timing.json","w"),indent=1)
