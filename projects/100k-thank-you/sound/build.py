"""100K thank-you: full 25 s audio. Rebuild: .venv-voice/bin/python projects/100k-thank-you/sound/build.py"""
import subprocess, json, os
import numpy as np
from scipy.signal import butter, sosfilt, sosfiltfilt, fftconvolve, stft, istft
from scipy.ndimage import median_filter
import soundfile as sf
os.chdir(os.path.dirname(os.path.abspath(__file__)))
SR=48000; T=25.0; N=int(SR*T); db=lambda d:10**(d/20)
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
    sf.write("/tmp/_l.wav",x,SR,subtype="FLOAT"); return lufs("/tmp/_l.wav")[0]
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

# ---------- voices ----------
V="../media/voice/lines/"; LINES=[ # id, file, from, to, at, kind, text
 ("01b-1","01b-sourabh-followers",0,.86,2.90,"hero","Two months."),
 ("01b-2","01b-sourabh-followers",1.22,2.60,4.15,"hero","Hundred K followers."),
 ("02c-1","02c-mummy-hero",.05,1.30,7.06,"far","O hero!"),
 ("02c-2","02c-mummy-hero",1.36,2.33,8.46,"far","Jaldi chal,"),
 ("02c-3","02c-mummy-hero",2.37,4.32,9.50,"mid","kachre wali gaadi nikal jaayegi!"),
 ("03","03-sourabh-thank-you",0,4.99,12.90,"close","Thank you, mujh par bharosa karne ke liye. Aise hi nayi nayi kahaniyan laata rahunga."),
 ("04c-1","04c-mummy-kachra",.05,1.25,18.15,"far","Thank you ho gaya?"),
 ("04c-2","04c-mummy-kachra",1.54,2.42,19.72,"mid","Ab kachra phenk.")]
TARGET={"hero":-12.3,"far":-14.6,"mid":-13.6,"close":-12.8}
hall=ir(1.6,3,3500,[]); lane=ir(.45,5,4500,[(23,.5),(41,.35),(67,.2)])
voice=np.zeros((N,2)); vt=[]
for id_,f,a,b,at,k,txt in LINES:
    x=fade(load(V+f+".wav",a,b-a,1),.012,.03); x=flt(x,"high",80)
    if k=="hero": x=x+.25*flt(x,"low",220)
    if k in("far","mid"): x=flt(x,"high",150 if k=="far" else 110)
    if k=="far": x=.8*x+.2*flt(x,"low",5000)
    x=x/np.abs(x).max()*.5
    x=comp(x,-18,2.5); x*=db(TARGET[k]-lufs_x(np.concatenate([np.repeat(x,2,1),np.zeros((int(.5*SR),2))])))
    put(voice,x,at,0,-.22 if k=="far" else 0)
    w={"hero":(hall,-17),"far":(lane,-13),"mid":(lane,-19),"close":(lane,-24)}[k]; put(voice,wet(x,w[0]),at,w[1])
    q=np.where(np.abs(x).max(1)>.03)[0]; vt.append(dict(id=id_,who="Mummy" if "mummy" in f else "Sourabh",text=txt,file=f+".wav",start=round(at+q[0]/SR,2),end=round(at+q[-1]/SR,2)))
voice[int(6.4*SR):int(6.6*SR)]=0
i=int(20.62*SR); voice[i:]=0

# ---------- effects ----------
fx=np.zeros((N,2))
wind=flt(flt(load("src/wind_352721.ogg",25,7),"high",300),"low",5000); wind*=db(-36-20*np.log10(np.sqrt((wind**2).mean())))
w=np.zeros((N,2)); put(w,wind[:int(6.4*SR)],0); put(w,wind[:int(4.1*SR)],20.9)
w*=env([(0,-40),(.12,0),(.5,0),(1,-3),(6.395,-3),(6.4,-120),(20.9,-120),(20.95,-4),(24.6,-4),(25,-80)]); fx+=w
b=flt(load("src/birds_balcony.wav",20,14.2),"high",1500); b*=db(-41-20*np.log10(np.sqrt((b**2).mean())))
bb=np.zeros((N,2)); put(bb,b,6.5); bb*=env([(0,-120),(6.6,-120),(7.1,0),(9.4,1),(12,0),(12.8,-5),(18,-4),(19.5,0),(20.45,0),(20.6,-120),(25,-120)]); fx+=bb
bag=flt(load("src/Plastic_bag.ogg",14.36,.72),"high",180); bag*=db(-20-20*np.log10(np.sqrt((bag**2).mean()))); put(fx,tame(fade(bag,.01,.12),-9),6.6)
horn=flt(flt(load("src/Car_Horn.wav",.5,.26,rate=.94),"low",3500),"high",250); horn/=np.abs(horn).max(); h=fade(horn,.01,.08)
for at,g in((11.46,-25),(11.80,-26)): put(fx,h,at,g,.6); put(fx,wet(h[:,:1],ir(.9,9,1800,[])),at,g-9)
sw=flt(load("src/Plastic_bag.ogg",10.6,.62),"high",200); sw*=db(-26-20*np.log10(np.sqrt((sw**2).mean()))); put(fx,tame(fade(sw,.03,.15),-12),21.12)
fx[int(20.62*SR):int(20.9*SR)]=0
fx[int(6.4*SR):int(6.6*SR)]=0

# ---------- music ----------
def softpad():
    x=load("music/A-fs716385-above-the-sky.mp3",18.2,6.6); out=[]
    for c in (0,1):
        f,t,Z=stft(x[:,c],SR,nperseg=4096,noverlap=3072); M=np.abs(Z)
        H=median_filter(M,(1,41)); P=median_filter(M,(31,1)); Z2=Z*(H**2/(H**2+P**2+1e-9)); out.append(istft(Z2,SR,nperseg=4096,noverlap=3072)[1])
    y=np.stack(out,1); sf.write("/tmp/_p.wav",y,SR); y=load("/tmp/_p.wav",tempo=.92)
    y=flt(flt(y,"low",1500),"high",140); n=len(y); y=y+np.stack([fftconvolve(y[:,k],hall[:,k])[:n] for k in(0,1)],1)*db(-6)
    m=np.zeros((N,2)); put(m,y,12.4); m*=db(-30-20*np.log10(np.sqrt((y**2).mean())))
    return m*env([(0,-120),(12.4,-60),(12.75,3),(13.0,-2),(15.15,-2),(15.3,3),(15.5,-2),(17.3,-1),(18.0,-60),(18.05,-120),(25,-120)])
dhol=load("src/dhol-fs172446.mp3",4.13,10); tr=load("src/trailerhit-fs204728.mp3",.27,3.5); tr2=load("src/trailerhit-fs204728.mp3",9.2,2.2); tk=load("src/taiko-fs621296.mp3",46.36,.85)
def onset(x):
    e=np.abs(x).max(1); j=np.argmax(e>.25*e.max()); return x[max(0,j-int(.004*SR)):]
dhol,tr,tr2,tk=[onset(x) for x in(dhol,tr,tr2,tk)]
for x in(tr,tr2,tk): x/=np.abs(x).max()
dhol=dhol/np.abs(dhol).max()
def sat(x): return .8*x+.2*np.tanh(3*flt(x,"low",400))
def hits(g0=0.):
    m=np.zeros((N,2))
    for at,g,ring in((.5,-1,2.2),(1.625,-4,1.2),(2.375,-4,1.2),(5.75,-2,.65),(21.275,0,2.2),(24.65,-3,.35)):
        put(m,fade(sat(tk),.001,.2),at,g); x=tr2 if at>5 else tr; put(m,fade(x[:int(ring*SR)],.001,.12),at,g-6)
    return m*db(g0)
E_HERO=[(0,-120),(.496,-120),(.5,0),(2.72,0),(2.95,-15),(5.4,-15),(5.7,1),(6.3,1.5),(6.4,1.5),(6.403,-120),(20.897,-120),(20.9,1),(24.66,1),(24.75,-8),(25,-70)]
def hero(f,ss0,ss3,tempo,hitg,dholg,level):
    m=np.zeros((N,2))
    a=load(f,ss0,5.95*tempo+.2,tempo=tempo); c=load(f,ss3,4.15*tempo+.2,tempo=tempo)
    put(m,a,.5); put(m,c,20.9)
    m=.75*m+.25*flt(m,"high",90); m*=db(level-lufs_x(m[int(.5*SR):int(6.4*SR)]))
    d=np.zeros((N,2)); put(d,flt(dhol,"high",60)[:int(5.95*SR)],.5); put(d,flt(dhol,"high",60)[:int(3.8*SR)],20.9)
    d*=db(level-lufs_x(d[int(.5*SR):int(6.4*SR)]))*db(dholg)
    m=(m+d)*env(E_HERO)
    h=hits(hitg); h*=env([(0,0),(2.72,0),(2.95,-16),(5.45,-16),(5.6,0),(6.4,0),(6.403,-120),(20.8,-120),(20.85,0),(24.8,0),(25,-70)])
    m+=h; m[int(6.4*SR):int(12*SR)]=0
    sf.write("/tmp/_h.wav",m,SR,subtype="FLOAT"); subprocess.run(["ffmpeg","-y","-v","error","-i","/tmp/_h.wav","-af",f"aresample=192000,acompressor=threshold=-12dB:ratio=3:attack=15:release=180:knee=6:makeup=1.6,alimiter=limit={db(-3.5):.4f}:attack=2:release=150:level=0,aresample=48000","/tmp/_h2.wav"],check=True)
    y=load("/tmp/_h2.wav")[:N]; y=np.pad(y,((0,N-len(y)),(0,0))); y[int(6.403*SR):int(12*SR)]=0; y[int(6.385*SR):int(6.403*SR)]*=np.linspace(1,0,int(6.403*SR)-int(6.385*SR))[:,None]; y*=env([(0,0),(5.75,0),(6.38,2.5),(6.4,2.5),(6.41,0),(25,0)]); y[int(18.1*SR):int(20.9*SR)]=0; return y
themes={"A":hero("music/A-fs716385-above-the-sky.mp3",6.957,12.205,1.0,-9,-5,-14.2),
        "B":hero("music/B-oga-generic-trailer.mp3",110.51,116.04,1.0533,-9,-4,-14.2)}
pad=softpad()

# ---------- master ----------
sf.write("/tmp/_dummy.wav",np.zeros((10,2)),SR)
def limit(src,dst,ceil):
    subprocess.run(["ffmpeg","-y","-v","error","-i",src,"-af",f"aresample=192000,alimiter=limit={db(ceil):.5f}:attack=1:release=150:level=0,aresample=48000","-c:a","pcm_s24le","-t","25",dst],check=True)
vl=np.zeros_like(voice); sf.write("/tmp/_v.wav",voice,SR,subtype="FLOAT"); limit("/tmp/_v.wav","/tmp/_v2.wav",-2.6); vl=load("/tmp/_v2.wav")[:N]
if len(vl)<N: vl=np.pad(vl,((0,N-len(vl)),(0,0)))
G=-.9
for name,m in themes.items():
    mix=(vl+fx+m+pad)*db(G); raw=20*np.log10(np.abs(mix).max()); sf.write("/tmp/_m.wav",mix,SR,subtype="FLOAT"); limit("/tmp/_m.wav",f"mix-{name}.wav",-1.5)
    red=20*np.log10((np.abs(mix).max(1)+1e-9)/(np.abs(load(f"mix-{name}.wav")[:N]).max(1)+1e-9)); L,P=lufs(f"mix-{name}.wav"); print(f"mix-{name}: {L} LUFS, TP {P}, pre-limiter peak {raw:.1f}")
sf.write("/tmp/_s.wav",(vl+fx)*db(G),SR,subtype="FLOAT"); limit("/tmp/_s.wav","stem-no-music.wav",-1.5); 
print("stem",lufs("stem-no-music.wav"))
for n,x in(("voice",vl),("fx",fx),("pad",pad),("A",themes["A"]),("B",themes["B"])): sf.write(f"/tmp/st_{n}.wav",x,SR,subtype="FLOAT")
json.dump(dict(length=T,fps=30,lines=vt,cues=[
 dict(at=0,what="wind, slow"),dict(at=.5,what="foot 1 lands: big drum, hero music starts"),dict(at=1.625,what="foot 2 drum"),dict(at=2.375,what="picture cut to face, drum"),
 dict(at=2.85,what="music ducks for voice, back up 5.35 to 5.7"),dict(at=5.75,what="biggest note, biggest drum"),dict(at=6.4,what="HARD CUT: music stops dead, silence"),
 dict(at=6.6,what="plastic bag rustle (first 0.2 s is dead silence), then sparrows"),dict(at=11.46,what="truck horn beep 1, far"),dict(at=11.8,what="truck horn beep 2, far"),
 dict(at=12.4,what="soft theme in"),dict(at=18.0,what="soft theme gone"),dict(at=20.62,what="nothing until 20.9"),dict(at=20.9,what="hero music slams back"),
 dict(at=21.275,what="bag lands on shoulder: drum"),dict(at=24.65,what="last drum"),dict(at=25.0,what="end")]),open("timing.json","w"),indent=1)

# ---------- final stem (real song goes on top in Edits): stem-no-music + the soft thank-you music at mix level ----------
def final_stem():
    s=sf.read("stem-no-music.wav")[0]; p=sf.read("/tmp/st_pad.wav")[0]*db(G); p[:int(12.4*SR)]=0; p[int(18.05*SR):]=0
    sf.write("stem-final.wav",s+p,SR,subtype="PCM_24")
final_stem()
