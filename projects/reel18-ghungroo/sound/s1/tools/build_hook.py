"""Reel 18 hook, Scene 1. Run from sound/s1: .venv-voice python tools/build_hook.py r1
Writes hook-<v>.wav, stems/<v>-{sourabh,friend,bells,game,room}.wav (they sum to the mix exactly: the limiter's gain
is applied to every stem), strike alternatives, timing.json. Refuses to overwrite."""
import json,os,re,subprocess,sys,tempfile
import numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve,resample_poly
from scipy.ndimage import minimum_filter1d,uniform_filter1d
SR=48000; END=10.4; N=int(END*SR); V=sys.argv[1]; db=lambda g:10**(g/20)
SP=-20.0; STR=7.0; TARGET=-14.0; CEIL=-1.9
CUT_IN,CUT_OUT=1.97,4.30        # his one shot
def load(p,a=0,b=None,tempo=1.0):
    c=["ffmpeg","-v","error","-ss",str(a)]+(["-to",str(b)] if b else [])+["-i",p,"-ac","1","-ar",str(SR),"-f","f32le","-"]
    x=np.frombuffer(subprocess.run(c,capture_output=True,check=True).stdout,np.float32).astype(float)
    if tempo==1: return x
    with tempfile.TemporaryDirectory() as d:
        sf.write(d+"/a.wav",x,SR,subtype="FLOAT");subprocess.run(["rubberband","-q","-3","-T",str(tempo),"-F",d+"/a.wav",d+"/b.wav"],check=True);return sf.read(d+"/b.wav")[0]
def F(x,f,k,o=2): return sosfilt(butter(o,f,k,fs=SR,output="sos"),x)
def fade(x,i=.004,o=.02):
    x=x.copy();a,b=int(i*SR),int(o*SR)
    if a:x[:a]*=np.sin(np.linspace(0,np.pi/2,a))**2
    if b:x[-b:]*=np.cos(np.linspace(0,np.pi/2,b))**2
    return x
def put(x,t,y=None):
    y=np.zeros(N) if y is None else y;i=int(round(t*SR));x=x[:max(0,N-i)];y[i:i+len(x)]+=x;return y
def env(*p): t,g=zip(*p);return db(np.interp(np.arange(N)/SR,t,g))
def lufs(x):
    s=x if x.ndim==2 else np.stack([x,x],1)
    if len(s)<SR: s=np.vstack([s]*int(np.ceil(SR*1.2/len(s))))
    e=subprocess.run(["ffmpeg","-hide_banner","-f","f64le","-ar",str(SR),"-ac","2","-i","-","-af","ebur128=peak=true","-f","null","-"],input=s.astype("<f8").tobytes(),capture_output=True).stderr.decode()
    e=e[e.rindex("Summary"):];return float(re.search(r"I:\s+(-?[\d.]+|-inf)",e)[1]),float(re.search(r"Peak:\s+(-?[\d.]+|-inf)",e)[1])
def lev(x,to=SP): return x*db(to-lufs(x)[0])
def ir(rt,seed,lp):
    t=np.arange(int(rt*1.3*SR))/SR;r=np.random.default_rng(seed).normal(0,1,len(t))*np.exp(-6.91*t/rt);r=F(r,lp,"low");r[:int(.006*SR)]=0;return r/np.sqrt((r**2).sum())
HER,HIS=ir(.45,3,4500),ir(.35,8,6000)
def room(x,h,w): return x+fftconvolve(x,h)[:len(x)]*db(w)
def wall(x):   # his room heard in hers: dull, but the 400 Hz to 2.4 kHz words stay
    y=F(F(x,280,"high"),3500,"low",2); y=y+1.1*sosfiltfilt(butter(1,[1300,3300],"band",fs=SR,output="sos"),y); return room(y,HER,-17)
def phone(x):
    y=F(F(x,340,"high"),6500,"low"); m=np.abs(y).max()+1e-9; return np.tanh(y/m*1.3)*m/1.3*1.15
def pan(x,p): a=(p+1)*np.pi/4;return np.stack([x*np.cos(a),x*np.sin(a)],1)*np.sqrt(2)
def sw(edge=.004):  # 1 inside his shot
    t=np.arange(N)/SR;return np.clip((t-CUT_IN)/edge,0,1)*np.clip((CUT_OUT-t)/edge+1,0,1)
IN=sw();OUT=1-IN
def both(x,near,far): return near(x)*IN+far(x)*OUT
T={}
def note(k,t,x): T[k]=[round(t,2),round(min(END,t+len(x)/SR),2)]
def ln(k,t,f,segs,gap=0,tempo=1.0,lv=SP,parts=None):
    """segs = [(a,b),...] of the take, joined with `gap` s between; parts = extra dB per seg"""
    y=np.zeros(0)
    for i,(a,b) in enumerate(segs):
        s=fade(F(load(f,a,b,tempo),90,"high"),.002,.02)*db((parts or [0]*9)[i]); y=s if i==0 else np.r_[y,np.zeros(int(gap*SR)),s]
    y=lev(y,lv);e=np.sqrt(np.maximum(sosfiltfilt(butter(1,12,"low",fs=SR,output="sos"),y**2),1e-12))
    y=lev(y*db(-np.maximum(20*np.log10(e)-(lv+2),0)*.5),lv);c=db(lv+12.5);y=np.where(abs(y)>c*.6,np.sign(y)*c*(.6+.4*np.tanh((abs(y)/c-.6)/.4)),y);note(k,t,y);return put(y,t)
# ---------- voices
s=ln("sourabh: Bhai, revive de!",.05,"takes/scene-3.mp3",[(.0,.66),(.84,1.76)],.04,1.14,SP-1)
m=ln("sourabh: Mummy! Band karo na!",3.16,"takes/mum-1.mp3",[(.01,.47),(.62,1.47)],.03,1.03,SP+1.5)
h=ln("sourabh: Sab hans rahe hain!",4.56,"takes/mum-1.mp3",[(1.74,2.70)],0,1,SP)
k=ln("sourabh: Koi nahi yaar, Mummy hai.",6.80,"takes/koi-2.mp3",[(.0,.97),(1.17,1.83)],.13,1,SP+1)
voice=both(s+m+h+k,lambda x:room(x,HIS,-19),lambda x:wall(x)*db(-2))
fr=ln("friend: Chhan chhan! Kaun hai?",1.88,"takes/scene-1.mp3",[(2.54,3.40),(4.37,4.90)],.03,1.08,SP+1,[1,0])
def laugh(k,t,f,a,b,lv,p=1.0):
    y=load(f,a,b) if p==1 else np.interp(np.arange(0,int((b-a)*SR),p),np.arange(len(load(f,a,b))),load(f,a,b))
    y=lev(fade(F(y,200,"high"),.03,.15),SP+lv);c=db(SP+lv+11);y=c*np.tanh(y/c);note(k,t,y);return put(y,t)
L1=laugh("laugh 1 (friends, under his shout)",3.20,"src/fs-381275.wav",.55,1.75,-9,.94)+laugh("laugh 1b",3.36,"src/fs-525252.wav",3.0,4.0,-11)
L2=db(-2.5)*(laugh("laugh 2 (friends)",8.62,"src/fs-381275.wav",.55,3.2,-1,.92)+laugh("laugh 2b",8.72,"src/fs-525252.wav",19.5,20.9,-3)
   +laugh("laugh 2c (Friend A)",8.60,"takes/scene-2.mp3",2.13,2.46,-3)+laugh("laugh 2d (Friend A)",9.25,"takes/scene-3.mp3",2.09,2.45,-5))
friend=both(phone(fr+L1+L2*env((0,0),(9.0,0),(9.9,-13),(10.4,-15))),lambda x:room(x,HIS,-17),lambda x:wall(x)*db(1.5))
# ---------- game, our own mix
def shot(f,a,d,g): x=load(f,a,a+d);return fade(x,.002,min(.12,d*.4))/np.abs(x).max()*db(g)
g=np.zeros(N);r=np.random.default_rng(18)
def bursts(t0,t1,base):
    t=t0
    while t<t1:
        d=r.uniform(.18,.42);f,a=[("src/fs-360607.wav",r.uniform(.05,1.7)),("src/fs-201668.wav",r.uniform(.15,1.4))][r.integers(2)]
        put(shot(f,a,d,base+r.uniform(-3,1)),t,g)
        if r.random()<.55: put(shot(["src/fs-876006.wav","src/fs-876002.wav"][r.integers(2)],.08,.9,base-1),t+d+.05,g)
        t+=d+r.uniform(.15,.42)
bursts(0,1.12,-13);bursts(2.0,4.3,-15);bursts(4.45,6.6,-13);bursts(6.75,8.3,-15);bursts(8.55,10.4,-6)
for f,t,v in (("266103",1.0,-7),("220212",.30,-13),("788603",2.72,-15),("220212",5.42,-15),("220212",6.35,-18),("788603",8.95,-18),("220212",9.85,-14)):
    x=load(f"src/fs-{f}.wav");put(fade(x,.002,.05)/np.abs(x).max()*db(v),t,g)
T["game: revive beep"]=[1.0,2.6]
air=F(F(r.normal(0,1,N),300,"high"),2500,"low")*db(-46)*(1+.4*np.sin(np.arange(N)/SR*1.7))
gp=lev(phone(g+air),SP-8)
# he dips in the gap before her foot; ducks under words; roars after "Mummy hai", then sinks under her face
gE=env((0,-4),(1.15,-4),(1.46,-16),(1.85,-16),(2.05,-4),(3.0,-5),(4.3,-5),(4.4,-13),(5.4,-13),(5.6,-4),(5.8,-5),(6.6,-10),(8.55,-10),(8.70,3.5),(9.15,3.5),(9.75,-7),(10.4,-9))
game=both(gp*gE,lambda x:room(x,HIS,-18)*db(1),lambda x:wall(x)*db(2))
far=env((0,-90),(9.0,-90),(9.7,0),(10.4,0));near=1-far*(np.arange(N)/SR>9.0)      # and grows duller, further away
lp=lambda x:F(x,1100,"low",2)
game=game*near+lp(game)*far;friend=friend*near+lp(friend)*far
T["game roar"]=[8.60,9.6]
# ---------- bells: real ghungroo, Freesound 700521 and 365406
B="src/fs-700521.wav"
def bell(f,a,b,pk,i=.004,o=.12): x=F(load(f,a,b),250,"high");x=x+1.2*sosfiltfilt(butter(1,[2200,5000],"band",fs=SR,output="sos"),x);x=fade(x,i,o);return x/np.abs(x).max()*db(pk)
foot=load("src/fs-788635.wav",1.78,2.05);foot=F(foot,90,"high")+2.0*sosfiltfilt(butter(2,[700,3500],"band",fs=SR,output="sos"),foot);foot=fade(foot,.002,.08)/np.abs(foot).max()
def onset(x): e=np.abs(x);return int(np.argmax(e>.35*e.max()))
def strike(kind):
    hit=1.55
    p={"main":[(B,10.42,10.70,-3,0),(B,3.24,4.30,-6,.012)],      # two real hits, ragged and heavy
       "altB":[(B,6.18,7.40,-3,0)],                              # one hit, cleaner, long ring
       "altC":[("src/fs-365406.wav",223.70,224.6,-3,0),(B,4.74,5.5,-9,.01)]}[kind]
    y=np.zeros(N)
    for f,a,b,pk,dt in p: x=bell(f,a,b,pk+STR,.004,.25);put(x,hit+dt-onset(x)/SR,y)
    ft=foot*db(-8);put(ft,hit-onset(ft)/SR,y);c=db(-3.5);return c*np.tanh(y/c)
def bells(kind):
    y=put(bell(B,52.30,53.05,-12),.0)+put(bell("src/fs-365406.wav",260.0,260.62,-11),.62)   # two soft rings
    y+=strike(kind)
    # hands arrive: bells shift, then dead inside two frames
    c=bell(B,9.06,9.42,-11,.004,0);c=c[:int(.30*SR)];n=int(.050*SR);c[-n:]*=np.linspace(1,0,n)**2;put(c,5.67,y)
    return room(y,HER,-17)*OUT+wall(y)*db(-4)*IN
def choke(b):  # the room tail dies with them
    b=b.copy();i=int(5.97*SR);n=int(.03*SR);b[i:i+n]*=np.linspace(1,0,n);b[i+n:]=0;return b
T.update({"bells: soft ring 1":[.0,.75],"bells: soft ring 2":[.62,1.24],"bells: STRIKE (foot lands)":[1.55,2.6],"bells: hands touch":[5.67,5.97],"bells: dead":[5.97,6.0],"cut to his shot":[CUT_IN,CUT_IN],"cut back to her":[CUT_OUT,CUT_OUT]})
# ---------- her room: only a ceiling fan
fan=F(F(load("src/fs-455671.wav",6,6+END)[:N],110,"high"),5000,"low");fan=np.r_[fan,np.zeros(N-len(fan))]
fan=lev(fan,SP-23)*env((0,0),(5.97,0),(6.2,3),(8.5,3),(9.0,1),(9.8,4),(10.4,4))*(OUT+IN*db(-8))
def build(kind):
    st={"sourabh":pan(voice,.12)*1.0,"friend":pan(friend,.18),"bells":pan(choke(bells(kind)),-.05),"game":pan(game,.18),"room":pan(fan,0)}
    e=fade(np.ones(N),.002,.12)[:,None];st={a:b*e for a,b in st.items()}
    mix=sum(st.values());G=TARGET-lufs(mix)[0];w=int(.004*SR)
    for _ in range(5):
        x=mix*db(G);p=np.abs(resample_poly(x,4,1,axis=0)).reshape(N,-1).max(1);need=np.minimum(1,db(CEIL)/np.maximum(p,1e-9))
        q=minimum_filter1d(need,2*w+1); a=np.exp(-1/(.12*SR));o=np.empty(N);c=1.0
        for i in range(N): c=q[i] if q[i]<c else q[i]+(c-q[i])*a;o[i]=c
        gain=np.minimum(uniform_filter1d(o,w),need);y=x*gain[:,None];L,P=lufs(y);G+=TARGET-L
        if abs(TARGET-L)<.05:break
    for t in np.arange(0,END,.2):
        i=slice(int(t*SR),int((t+.2)*SR))
        if kind=="main" and gain[i].min()<db(-4): print("  GR",round(t,1),round(20*np.log10(gain[i].min()),1),{n:round(20*np.log10(np.abs(b[i]).max()*np.abs(x).max()/np.abs(mix).max()+1e-6),1) for n,b in st.items()})
    print(kind,"LUFS",L,"TP",P,"pre-limiter peak",round(20*np.log10(np.abs(x).max()),1),"worst GR",round(20*np.log10(gain.min()),1))
    k=np.abs(x).max()/np.abs(mix).max();return y,{a:b*k*gain[:,None] for a,b in st.items()}
os.makedirs("stems",exist_ok=True)
def w(p,x):
    if os.path.exists(p): sys.exit(p+" exists")
    sf.write(p,x,SR,subtype="PCM_24")
for kind,name in (("main",f"hook-{V}.wav"),("altB",f"hook-{V}-strikeB.wav"),("altC",f"hook-{V}-strikeC.wav")):
    y,st=build(kind);w(name,y)
    if kind=="main":
        for a,b in st.items(): w(f"stems/{V}-{a}.wav",b)
        print("stem sum error",np.abs(sum(st.values())-y).max())
    else: w(f"stems/{V}-bells-strike{kind[-1]}.wav",st["bells"])
json.dump({"file":f"hook-{V}.wav","length":END,"unit":"seconds [start, end]","events":dict(sorted(T.items(),key=lambda i:i[1][0]))},open(f"timing-{V}.json","w"),indent=1,ensure_ascii=False)
