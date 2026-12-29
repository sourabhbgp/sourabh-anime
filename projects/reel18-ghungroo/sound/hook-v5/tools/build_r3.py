"""Hook sound round 3: r2 up to "aati?", slower after, sad music. From sound/hook-v5: build_r3.py <name> <music key or none>. Writes hook-v5-<v>.wav, stems/<v>-*.wav (sum = mix), timing-<v>.json. Refuses to overwrite."""
import json,os,re,subprocess,sys,tempfile
import numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve,resample_poly
from scipy.ndimage import minimum_filter1d,uniform_filter1d
V=sys.argv[1];SR=48000;END=19.0;N=int(END*SR);SP=-20.;TARGET=-14.;CEIL=-1.9;db=lambda g:10**(g/20);T={};L=[]
CUTS={"A1 step 1":[0,.6],"A2 step 2":[.6,1.0],"A3 door, laugh":[1.0,1.8],"A4 caught (A)":[1.8,2.67],"C boys":[2.67,3.65],"B shock, then hurt":[3.65,6.4],"B2 eyes drop, she speaks":[6.4,10.05],"D hem and door":[10.05,12.9],"E silent bells":[12.9,END]}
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
TR=0. if sys.argv[2]=='none' else .85;ALT=True;  # TR: these two lines are limited less than the scolding; keeps the approved balance
MK=sys.argv[2]
B="takes/n-snap-2.mp3" if ALT else "takes/n-hiss-1.mp3"
sg=[(.06,.86),(1.32,2.38),(2.76,3.55),(3.96,4.84)] if ALT else [(.10,.67),(.94,2.00),(2.42,3.34),(3.65,4.51)]
tp=1.14 if ALT else 1.10;t=1.95;son=np.zeros(N)
for (a,b_),w,g,wt in zip(sg,("Mummy!","Yeh kya kar rahi ho?","Is umar mein?","Sharam nahi aati?"),(2.2,1.2,1.8,2.5),(-14,-18,-14,-14)):
    son+=line("SOURABH",w,t,B,[(a,b_)],(),SP+g,wt,tp,hd=5);t=L[-1]["end"]+.05
son+=line("SOURABH","Chal yaar, game laga.",10.24,"takes/n-chal-1.mp3",[(.22,.50),(.74,1.60),(1.80,2.46)],(.08,.14),SP-1-TR,-12,hd=4)
mum=line("MUMMY","Woh... bas aise hi, beta.",6.70,"takes/scene-1.mp3",[(3.76,4.43),(4.64,4.97),(5.10,6.41)],(.06,.03),SP+.4-TR,-20)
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

x=pk(F(fade(load(G,9.06,9.24),.004,.08),2200,"low"),-18);b+=room(put(x,10.05,k="bells: muffled chhan, hem comes down"),-20)
x=pk(fade(bright(load(G,52.30,52.62)),.004,.2),-20);b+=room(put(x,13.85,k="bells: last tick"),-17);T["bells: silent"]=[14.2,END]
# door
x=pk(fade(F(load("../rough-v4/src/fs-801838.wav",.22,1.25),150,"high"),.01,.25),0);c=db(-8);d=put(c*np.tanh(x/c),.64,k="door handle and door opening")
x=pk(fade(F(load("../rough-v4/src/fs-184307.wav",.35,1.7),80,"high"),.02,.4),-5);p=np.argmax(np.abs(x))/SR;x+=1.5*F(x,[250,1500],"band",1);c=db(-9);x=c*np.tanh(x/c);put(x,12.73-p,d);T["door thud"]=[12.73,13.08];d=room(d,-16)
# the friend: one man's laugh, 1.5 semitones down by slowing
def laugh(f,a,b_,g,hp=170,rate=1.):
    x=load(f,a,b_)
    if rate!=1:x=np.interp(np.arange(0,len(x)-1,rate),np.arange(len(x)),x)
    x=lev(fade(F(x,hp,"high"),.03,.18),SP+g);c=db(SP+g+10);return c*np.tanh(x/c)
FR="src/fs-380100.wav"
f=room(put(laugh(FR,.08,1.32,-1.5,rate=.917),1.1,k="friend's laugh"),-15)*env((0,0),(1.84,0),(1.95,-11),(END,-14))
DOOR=12.73
fr=put(laugh(FR,.08,1.32,-1,rate=.94),12.22);put(laugh(FR,.50,1.32,-1,rate=.95),13.50,fr);put(laugh(FR,.08,.95,-2,rate=.90),14.33,fr)
hl=put(laugh("takes/n-chal-1.mp3",2.60,3.26,5,110),12.34);put(laugh("takes/n-chal-3.mp3",2.90,3.24,3,110),12.98,hl);put(laugh("takes/n-chal-1.mp3",2.60,3.26,3,110),13.63,hl)
T["both boys laugh, walking off"]=[12.22,DOOR];T["laughing down the corridor, fading"]=[DOOR,15.4]
tt=np.arange(N)/SR;sh=np.clip((tt-DOOR)/.05,0,1)
def leave(x):
    far=F(F(x,220,"high"),1700,"low",1);far=far+fftconvolve(far,IR)[:N]*db(-5)
    return room(x,-13)*(1-sh)*env((0,0),(12.28,0),(DOOR,-3),(END,-3))+far*sh*env((0,-4),(DOOR,-4),(13.8,-8),(14.8,-17),(15.4,-60),(END,-90))
f=f+leave(fr);son=son+leave(hl)
fan=F(F(load("../s1/src/fs-455671.wav",6,6+END),110,"high"),5000,"low")[:N];fan=np.r_[fan,np.zeros(N-len(fan))];fan=lev(fan,SP-25);T["room tone: ceiling fan"]=[0,END]
T["silence: only room tone"]=[5.25,5.69]
MUS={"sarangi2":("src/fs-816126.wav",.93,14.42,1.02,1),"sarangi1":("src/fs-170316.wav",0.,13.4,1.,0),"disquiet":("music/km-Disquiet.mp3",0.57,19.0,1.,0),"dhaka":("music/km-Dhaka.mp3",.2,19.,1.,0),"sea":("music/km-With-the-Sea.mp3",1.5,20.,1.,0)}
MIN=5.69
HARM_T=[0,8.31,8.8,10.46,10.95,15.17,15.66,17.33,17.82];HARM_V=[0,0,1,1,0,0,1,1,0]
def drone(src,semi,L_,seed):   # one held note of the same sarangi, stretched into a soft low string
    r_=2**(-semi/12);x=np.interp(np.arange(0,len(src)-1,1/r_),np.arange(len(src)),src);w=int(.35*SR)//2*2;h=w//2;rg=np.random.default_rng(seed);W=np.hanning(w);y=np.zeros(int(L_*SR)+w);n=(len(y)-w)//h
    for i in range(n):
        p=int((len(x)-w)*(.5+.45*np.sin(i*.37)));q=np.abs(np.fft.rfft(x[p:p+w]*W));y[i*h:i*h+w]+=np.fft.irfft(q*np.exp(2j*np.pi*rg.random(len(q))),w)*W
    return y[:int(L_*SR)]
if MK!="none":
    f_,a,b_,tp,_=MUS[MK];x=load(f_,a,b_,tp);x=F(x,110,"high");x=x-.35*sosfiltfilt(butter(1,[1200,4000],"band",fs=SR,output="sos"),x)
    x=x[:int((END-MIN)*SR)];x=fade(x,.02,.05)
    def flat(x,k=.75):   # even out the playing: slow rider, 1 s
        p=np.sqrt(uniform_filter1d(np.maximum(x,-9)**2,int(1.*SR)))+1e-6;ref=np.sqrt((x**2).mean());g=np.clip(k*20*np.log10(ref/p),-9,9);return x*db(uniform_filter1d(g,int(.5*SR)))
    x=lev(flat(x),SP);x=room(x,-13);mu=put(x,MIN)
    if _:
        s_=F(load(f_,4.0,5.8),150,"high");n_L=END-MIN;pad=lambda semi,g,sd,lp:lev(F(drone(s_,semi,n_L,sd),lp,"low",1),SP+g)
        def chord(a,b,c):return pad(a,0,a+50,1500)+pad(b,-3,b+80,1300)+pad(c,-6,c+110,900)     # root, upper note, octave below; from D5
        Am=chord(-17,-14,-29)                                              # A3 C4 A2
        Dm=chord(-24,-21,-17)                                                                      # D3 F3 A3
        # harmony follows the tune: E (Am), long D (Dm), C B C (Am), twice
        tt=np.arange(N)/SR;sw=np.interp(tt,HARM_T,HARM_V);a_,d2=np.cos(sw*np.pi/2),np.sin(sw*np.pi/2)
        mu+=(put(Am,MIN)*a_+put(Dm,MIN)*d2)*env((0,-60),(6.1,-60),(7.6,-15),(12.4,-14),(14.8,-8),(18.2,-7),(END,-8))
    mu*=env((0,-7 if _ else -12),(6.4,-7 if _ else -12),(6.75,-17),(8.95,-17),(9.4,-10),(9.95,-10),(10.3,-17),(12.0,-17),(12.9,-13),(14.3,-12),(15.6,-10),(END,-9.5))
    T["music in"]=[MIN,END];e_=np.ones(N);n_=int(.9*SR);e_[-n_:]=np.cos(np.linspace(0,np.pi/2,n_))**2;mu*=e_
else: mu=np.zeros(N)
pan=lambda x,p:np.stack([x*np.cos((p+1)*np.pi/4),x*np.sin((p+1)*np.pi/4)],1)*np.sqrt(2)
st={"sourabh":pan(son,.1),"mummy":pan(mum,0),"bells":pan(b,-.06),"door":pan(d,.18),"laugh":pan(f,.18),"room":pan(fan,0),"music":pan(mu,0)}
e=fade(np.ones(N),.002,.25)[:,None];st={a:x*e for a,x in st.items()};mix=sum(st.values());g=TARGET-ebu(mix)[0];w=int(.004*SR);a_=np.exp(-1/(.15*SR))
for _ in range(5):
    x=mix*db(g);p=np.abs(resample_poly(x,4,1,axis=0)).reshape(N,-1).max(1);need=np.minimum(1,db(CEIL)/np.maximum(p,1e-9));m=minimum_filter1d(need,2*w+1).tolist();o=[];c=1.
    for v in m:
        c=v if v<c else v+(c-v)*a_;o.append(c)
    gain=np.minimum(uniform_filter1d(np.array(o),w),need);y=x*gain[:,None];I,P=ebu(y);g+=TARGET-I
    if abs(TARGET-I)<.05:break
k=np.abs(x).max()/np.abs(mix).max();VG=round(20*np.log10(np.abs(x).max()/np.abs(mix).max()),2);print("GAIN dB",VG,"LUFS",I,"TP",P,"pre-limiter dB over",round(20*np.log10(np.abs(x).max())-CEIL,1),"worst GR",round(20*np.log10(gain.min()),1),"at",round(np.argmin(gain)/SR,2))
st={a:x*k*gain[:,None] for a,x in st.items()};print("stem sum err",np.abs(sum(st.values())-y).max())
F0=lambda x,a,b:round(20*np.log10(np.sqrt((F(x[:,0],500,"high")[int(a*SR):int(b*SR)]**2).mean())+1e-9),1)
print("phone band dB:",{n:F0(st[s],a,b) for n,s,a,b in (("her line","mummy",6.7,9.1),("music alone 1","music",5.7,6.4),("music under her","music",6.8,9.0),("music after her","music",9.3,10.0),("Chal","sourabh",10.6,12.2),("music under Chal","music",10.6,12.2),("corridor","laugh",13.5,14.3),("music in corridor","music",13.5,14.3),("music first note","music",5.69,5.95),("music alone 2","music",15,18),("fan","room",15,18))})
print("0.25 s RMS:",[round(20*np.log10(np.sqrt((y[int(a*SR):int((a+.25)*SR)]**2).mean())+1e-9)) for a in np.arange(0,END,.25)])
def wr(p,x):
    if os.path.exists(p):sys.exit(p+" exists")
    sf.write(p,x,SR,subtype="PCM_24")
wr(f"hook-v5-{V}.wav",y);[wr(f"stems/{V}-{a}.wav",x) for a,x in st.items()]
json.dump({"file":f"hook-v5-{V}.wav","length":END,"unit":"seconds [start, end]","cuts":CUTS,"lines":L,"sounds":dict(sorted(T.items(),key=lambda i:i[1][0]))},open(f"timing-{V}.json","w"),indent=1,ensure_ascii=False)
