"""Hook V5 sound. From sound/hook-v5: build.py r1. Writes hook-v5-<v>.wav, stems/<v>-*.wav (sum = mix), timing-<v>.json. Refuses to overwrite."""
import json,os,re,subprocess,sys,tempfile
import numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve,resample_poly
from scipy.ndimage import minimum_filter1d,uniform_filter1d
V=sys.argv[1];SR=48000;END=14.4;N=int(END*SR);SP=-20.;TARGET=-14.;CEIL=-1.9;db=lambda g:10**(g/20);T={};L=[]
CUTS={"A1 step 1":[0,.6],"A2 step 2":[.6,1.0],"A3 door, laugh":[1.0,1.8],"A4 caught":[1.8,2.67],"C boys":[2.67,3.65],"B2 hurt":[3.65,8.25],"D hem and door":[8.25,11.1],"E silent bells":[11.1,END]}
F=lambda x,f,k,o=2:sosfilt(butter(o,f,k,fs=SR,output="sos"),x)
def load(f,a,b,tempo=1.):
    x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-ss",str(a),"-to",str(b),"-i",f,"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout,np.float32).astype(float)
    if tempo==1:return x
    with tempfile.TemporaryDirectory() as d:
        sf.write(d+"/a.wav",x,SR,subtype="FLOAT");subprocess.run(["rubberband","-q","-3","-T",str(tempo),"-F",d+"/a.wav",d+"/b.wav"],check=True);return sf.read(d+"/b.wav")[0]
def fade(x,i=.004,o=.02):
    x=x.copy();a,b=int(i*SR),int(o*SR)
    if a:x[:a]*=np.linspace(0,1,a)
    if b:x[-b:]*=np.cos(np.linspace(0,np.pi/2,b))**2
    return x
def put(x,t,y=None,k=None):
    y=np.zeros(N) if y is None else y;i=int(round(t*SR));x=x[:max(0,N-i)];y[i:i+len(x)]+=x
    if k:T[k]=[round(t,2),round(t+len(x)/SR,2)]
    return y
def ebu(x):
    s=x if x.ndim==2 else np.stack([x,x],1)
    if len(s)<SR:s=np.vstack([s]*int(np.ceil(SR*1.2/len(s))))
    e=subprocess.run(["ffmpeg","-hide_banner","-f","f64le","-ar",str(SR),"-ac","2","-i","-","-af","ebur128=peak=true","-f","null","-"],input=s.astype("<f8").tobytes(),capture_output=True).stderr.decode();e=e[e.rindex("Summary"):]
    return float(re.search(r"I:\s+(-?[\d.]+|-inf)",e)[1]),float(re.search(r"Peak:\s+(-?[\d.]+|-inf)",e)[1])
lev=lambda x,to:x*db(to-ebu(x)[0])
def env(*p):t,g=zip(*p);return db(np.interp(np.arange(N)/SR,t,g))
t_=np.arange(int(.6*SR))/SR;r=np.random.default_rng(3);IR=F(r.normal(0,1,len(t_))*np.exp(-6.91*t_/.45),4500,"low");IR[:int(.006*SR)]=0;IR/=np.sqrt((IR**2).sum())
room=lambda x,w:x+fftconvolve(x,IR)[:len(x)]*db(w)
def line(who,text,t,f,segs,gaps=(),lv=SP,wet=-18,tempo=1.,hd=2):
    y=np.zeros(0)
    for i,(a,b) in enumerate(segs):
        s=fade(F(load(f,a,b,tempo),90,"high"),.004,.03);s=lev(s,SP) if len(s)>.35*SR else s*db(SP-ebu(load(f,segs[0][0],segs[-1][1]))[0]);y=np.r_[y,np.zeros(int(gaps[i-1]*SR)),s] if i else s
    y=y+.45*sosfiltfilt(butter(1,[1500,4500],"band",fs=SR,output="sos"),y);y=lev(y,lv);e=np.sqrt(np.maximum(sosfiltfilt(butter(1,12,"low",fs=SR,output="sos"),y**2),1e-12))
    y=lev(y*db(-np.maximum(20*np.log10(e)-(lv+hd),0)*.5),lv);c=db(lv+11+hd/2);y=np.where(abs(y)>c*.6,np.sign(y)*c*(.6+.4*np.tanh((abs(y)/c-.6)/.4)),y)
    L.append({"who":who,"text":text,"start":round(t,2),"end":round(t+len(y)/SR,2),"take":f});return room(put(y,t),wet)
ALT=len(sys.argv)<3 or sys.argv[2]!="alt"  # True = main take
B="takes/n-snap-2.mp3" if ALT else "takes/n-hiss-1.mp3"
sg=[(.06,.86),(1.32,2.38),(2.76,3.55),(3.96,4.84)] if ALT else [(.10,.67),(.94,2.00),(2.42,3.34),(3.65,4.51)]
tp=1.14 if ALT else 1.10;t=1.95;son=np.zeros(N)
for (a,b_),w,g,wt in zip(sg,("Mummy!","Yeh kya kar rahi ho?","Is umar mein?","Sharam nahi aati?"),(2.2,1.2,1.8,2.5),(-14,-18,-14,-14)):
    son+=line("SOURABH",w,t,B,[(a,b_)],(),SP+g,wt,tp,hd=5);t=L[-1]["end"]+.05
son+=line("SOURABH","Chal yaar, game laga.",8.46,"takes/n-chal-1.mp3",[(.22,.50),(.74,1.60),(1.80,2.46)],(.08,.14),SP-1,-12,hd=4)
mum=line("MUMMY","Woh... bas aise hi, beta.",5.80,"takes/scene-1.mp3",[(3.76,4.43),(4.64,4.97),(5.10,6.41)],(.06,.03),SP+.4,-20)
# bells: real dance steps
def pk(x,g):return x/np.abs(x).max()*db(g)
def bright(x):x=F(x,250,"high");return x+.8*sosfiltfilt(butter(1,[2200,5000],"band",fs=SR,output="sos"),x)
G,G2="../s1/src/fs-700521.wav","../s1/src/fs-365406.wav"
b=np.zeros(N)
foot=load("../s1/src/fs-788635.wav",1.78,2.05);foot=F(foot,90,"high")+2*sosfiltfilt(butter(2,[700,3500],"band",fs=SR,output="sos"),foot);foot=fade(foot,.002,.08)
on=lambda x:int(np.argmax(np.abs(x)>.35*np.abs(x).max()))/SR
def step(t,a,c,g,k):
    x=pk(fade(bright(load(G2,a,c)),.004,.1),g+4);m=db(g);x=m*np.tanh(x/m);put(x,t-on(x),b);y=pk(foot,g-3);put(y,t-on(y),b);T[k]=[round(t,2),round(t+c-a,2)]
step(.1,168.20,168.74,-9,"foot strike 1, bells");step(.65,168.73,169.42,-9,"foot strike 2, bells")
for t,a,g in ((.38,169.52,-19),(1.0,169.78,-19),(1.28,170.29,-17)):put(pk(fade(bright(load(G2,a-.02,a+.24)),.01,.1),g),t,b)
T["bells: soft sway between steps"]=[.38,1.55]
step(1.58,177.31,177.61,-9,"foot strike 3 begins")
b=room(b,-17);i,n=int(1.8*SR),int(.03*SR);b[i-n:i]*=np.linspace(1,0,n);b[i:]=0;T["bells: choked dead, caught"]=[1.77,1.8]

x=pk(F(fade(load(G,9.06,9.24),.004,.08),2200,"low"),-18);b+=room(put(x,8.25,k="bells: muffled chhan, hem comes down"),-20)
x=pk(fade(bright(load(G,52.30,52.62)),.004,.2),-20);b+=room(put(x,11.95,k="bells: last tick"),-17);T["bells: silent"]=[12.3,END]
# door
x=pk(fade(F(load("../rough-v4/src/fs-801838.wav",.22,1.25),150,"high"),.01,.25),0);c=db(-8);d=put(c*np.tanh(x/c),.64,k="door handle and door opening")
x=pk(fade(F(load("../rough-v4/src/fs-184307.wav",.35,1.7),80,"high"),.02,.4),-3);p=np.argmax(np.abs(x))/SR;x+=1.5*F(x,[250,1500],"band",1);c=db(-9);x=c*np.tanh(x/c);put(x,10.95-p,d);T["door thud"]=[10.95,11.3];d=room(d,-16)
# the friend: one man's laugh, 1.5 semitones down by slowing
def laugh(f,a,b_,g,hp=170,rate=1.):
    x=load(f,a,b_)
    if rate!=1:x=np.interp(np.arange(0,len(x)-1,rate),np.arange(len(x)),x)
    x=lev(fade(F(x,hp,"high"),.03,.18),SP+g);c=db(SP+g+10);return c*np.tanh(x/c)
FR="src/fs-380100.wav"
f=room(put(laugh(FR,.08,1.32,-1.5,rate=.917),1.1,k="friend's laugh"),-15)*env((0,0),(1.84,0),(1.95,-11),(END,-14))
DOOR=10.95
fr=put(laugh(FR,.08,1.32,-1,rate=.94),10.44);put(laugh(FR,.50,1.32,-1,rate=.95),11.72,fr);put(laugh(FR,.08,.95,-2,rate=.90),12.55,fr)
hl=put(laugh("takes/n-chal-1.mp3",2.60,3.26,5,110),10.56);put(laugh("takes/n-chal-3.mp3",2.90,3.24,3,110),11.2,hl);put(laugh("takes/n-chal-1.mp3",2.60,3.26,3,110),11.85,hl)
T["both boys laugh, walking off"]=[10.44,DOOR];T["laughing down the corridor, fading"]=[DOOR,13.4]
tt=np.arange(N)/SR;sh=np.clip((tt-DOOR)/.05,0,1)
def leave(x):
    far=F(F(x,220,"high"),1700,"low",1);far=far+fftconvolve(far,IR)[:N]*db(-5)
    return room(x,-13)*(1-sh)*env((0,0),(10.5,0),(DOOR,-3),(END,-3))+far*sh*env((0,-4),(DOOR,-4),(12.0,-9),(13.0,-20),(13.4,-60),(END,-90))
f=f+leave(fr);son=son+leave(hl)
fan=F(F(load("../s1/src/fs-455671.wav",6,6+END),110,"high"),5000,"low")[:N];fan=np.r_[fan,np.zeros(N-len(fan))];fan=lev(fan,SP-25);T["room tone: ceiling fan"]=[0,END]
T["silence: only room tone under her line"]=[5.3,8.25]
pan=lambda x,p:np.stack([x*np.cos((p+1)*np.pi/4),x*np.sin((p+1)*np.pi/4)],1)*np.sqrt(2)
st={"sourabh":pan(son,.1),"mummy":pan(mum,0),"bells":pan(b,-.06),"door":pan(d,.18),"laugh":pan(f,.18),"room":pan(fan,0)}
e=fade(np.ones(N),.002,.25)[:,None];st={a:x*e for a,x in st.items()};mix=sum(st.values());g=TARGET-ebu(mix)[0];w=int(.004*SR);a_=np.exp(-1/(.15*SR))
for _ in range(5):
    x=mix*db(g);p=np.abs(resample_poly(x,4,1,axis=0)).reshape(N,-1).max(1);need=np.minimum(1,db(CEIL)/np.maximum(p,1e-9));m=minimum_filter1d(need,2*w+1).tolist();o=[];c=1.
    for v in m:
        c=v if v<c else v+(c-v)*a_;o.append(c)
    gain=np.minimum(uniform_filter1d(np.array(o),w),need);y=x*gain[:,None];I,P=ebu(y);g+=TARGET-I
    if abs(TARGET-I)<.05:break
k=np.abs(x).max()/np.abs(mix).max();print("LUFS",I,"TP",P,"pre-limiter dB over",round(20*np.log10(np.abs(x).max())-CEIL,1),"worst GR",round(20*np.log10(gain.min()),1),"at",round(np.argmin(gain)/SR,2))
st={a:x*k*gain[:,None] for a,x in st.items()};print("stem sum err",np.abs(sum(st.values())-y).max())
F0=lambda x,a,b:round(20*np.log10(np.sqrt((F(x[:,0],500,"high")[int(a*SR):int(b*SR)]**2).mean())+1e-9),1)
print("phone band dB:",{n:F0(st[s],a,b) for n,s,a,b in (("step1","bells",.1,.4),("step2","bells",.65,.95),("step3","bells",1.58,1.8),("handle","door",.8,1.3),("laugh","laugh",1.1,1.9),("laugh under Mummy","laugh",1.95,2.4),("Mummy!","sourabh",1.95,2.45),("Yeh kya","sourabh",2.55,3.45),("Is umar","sourabh",3.6,4.35),("Sharam","sourabh",4.45,5.2),("her line","mummy",5.8,8.2),("muffled","bells",8.25,8.45),("Chal","sourabh",8.8,10.4),("fr walk","laugh",10.4,10.9),("his laugh","sourabh",10.55,10.9),("thud","door",10.93,11.2),("corridor","laugh",11.5,12.3),("after choke","bells",1.82,3),("bells at end","bells",12.6,14.3))})
print("0.25 s RMS:",[round(20*np.log10(np.sqrt((y[int(a*SR):int((a+.25)*SR)]**2).mean())+1e-9)) for a in np.arange(0,END,.25)])
def wr(p,x):
    if os.path.exists(p):sys.exit(p+" exists")
    sf.write(p,x,SR,subtype="PCM_24")
wr(f"hook-v5-{V}.wav",y);[wr(f"stems/{V}-{a}.wav",x) for a,x in st.items()]
json.dump({"file":f"hook-v5-{V}.wav","length":END,"unit":"seconds [start, end]","cuts":CUTS,"lines":L,"sounds":dict(sorted(T.items(),key=lambda i:i[1][0]))},open(f"timing-{V}.json","w"),indent=1,ensure_ascii=False)
