"""Hook V5 sound. From sound/hook-v5: build.py r1. Writes hook-v5-<v>.wav, stems/<v>-*.wav (sum = mix), timing-<v>.json. Refuses to overwrite."""
import json,os,re,subprocess,sys,tempfile
import numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve,resample_poly
from scipy.ndimage import minimum_filter1d,uniform_filter1d
V=sys.argv[1];SR=48000;END=14.4;N=int(END*SR);SP=-20.;TARGET=-14.;CEIL=-1.9;db=lambda g:10**(g/20);T={};L=[]
CUTS={"A1 foot lifted":[0,.2],"A2 step 1 lands":[.2,.9],"A1 step 2 lands":[.9,1.4],"A3 door open":[1.4,2.6],"A4 caught":[2.6,3.12],"B1 open eyes":[3.12,3.85],"B2 hurt":[3.85,5.0],"C boys":[5.0,6.35],"B2 again, slightly closer":[6.35,9.2],"D hem and door":[9.2,11.0],"E silent bells":[11.0,END]}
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
ALT=len(sys.argv)>2 and sys.argv[2]=="alt"
B="takes/r2-disgust-1.mp3" if ALT else "takes/r2-snap-1.mp3"
sg=[(.0,.52),(.84,1.98),(2.47,3.42)] if ALT else [(.24,.84),(1.40,2.53),(3.07,3.97)];tp=1.12 if ALT else 1.08
son=line("SOURABH","Mummy!",3.20,B,[sg[0]],(),SP+1.5,-14,hd=5)+line("SOURABH","Is umar mein dance?",3.95,B,[sg[1]],(),SP+1.5,-14,tp,hd=5)\
   +line("SOURABH","Sharam nahi aati?",5.16,B,[sg[2]],(),SP+2.5,-18,tp,hd=5)\
   +line("SOURABH","Chal yaar, game laga.",9.42,"takes/r2-chal-1.mp3",[(.04,.75),(.88,1.45)],(.13,),SP-1,-12)
mum=line("MUMMY","Woh... bas aise hi, beta.",6.80,"takes/scene-1.mp3",[(3.76,4.43),(4.64,4.97),(5.10,6.41)],(.06,.03),SP-.5,-20)
# bells: real dance steps
def pk(x,g):return x/np.abs(x).max()*db(g)
def bright(x):x=F(x,250,"high");return x+.8*sosfiltfilt(butter(1,[2200,5000],"band",fs=SR,output="sos"),x)
G,G2="../s1/src/fs-700521.wav","../s1/src/fs-365406.wav"
b=np.zeros(N)
foot=load("../s1/src/fs-788635.wav",1.78,2.05);foot=F(foot,90,"high")+2*sosfiltfilt(butter(2,[700,3500],"band",fs=SR,output="sos"),foot);foot=fade(foot,.002,.08)
on=lambda x:int(np.argmax(np.abs(x)>.35*np.abs(x).max()))/SR
def step(t,a,c,g,k):
    x=pk(fade(bright(load(G2,a,c)),.004,.1),g+4);m=db(g);x=m*np.tanh(x/m);put(x,t-on(x),b);y=pk(foot,g-3);put(y,t-on(y),b);T[k]=[round(t,2),round(t+c-a,2)]
step(.2,168.20,168.74,-7,"foot strike 1, bells");step(.9,168.73,169.42,-7,"foot strike 2, bells")
for t,a,g in ((.55,169.52,-19),(1.25,169.78,-19),(1.6,170.29,-17),(1.95,169.52,-19)):put(pk(fade(bright(load(G2,a-.02,a+.24)),.01,.1),g),t,b)
T["bells: soft sway between steps"]=[.55,2.2]
step(2.36,177.31,177.61,-7,"foot strike 3 begins")
b=room(b,-17);i,n=int(2.6*SR),int(.03*SR);b[i-n:i]*=np.linspace(1,0,n);b[i:]=0;T["bells: choked dead, caught"]=[2.57,2.6]
b+=room(put(pk(fade(bright(load(G,9.06,9.27)),.004,.12),-17),3.74,k="bells: one late chhan (she flinches)"),-17)
x=pk(F(fade(load(G,9.06,9.24),.004,.08),2200,"low"),-18);b+=room(put(x,9.23,k="bells: muffled chhan, hem comes down"),-20)
x=pk(fade(bright(load(G,52.30,52.62)),.004,.2),-20);b+=room(put(x,11.85,k="bells: last tick"),-17);T["bells: silent"]=[12.2,END]
# door
x=pk(fade(F(load("../rough-v4/src/fs-801838.wav",.22,1.25),150,"high"),.01,.25),-3);c=db(-11);d=put(c*np.tanh(x/c),1.12,k="door handle and door opening")
x=pk(fade(F(load("../rough-v4/src/fs-184307.wav",.35,1.7),80,"high"),.02,.4),-3);p=np.argmax(np.abs(x))/SR;x+=1.5*F(x,[250,1500],"band",1);c=db(-9);x=c*np.tanh(x/c);put(x,10.82-p,d);T["door thud"]=[10.82,11.2];d=room(d,-16)
# the friend: one man's laugh, 1.5 semitones down by slowing
def laugh(f,a,b_,g,hp=170,rate=1.):
    x=load(f,a,b_)
    if rate!=1:x=np.interp(np.arange(0,len(x)-1,rate),np.arange(len(x)),x)
    x=lev(fade(F(x,hp,"high"),.03,.18),SP+g);c=db(SP+g+10);return c*np.tanh(x/c)
FR="src/fs-380100.wav"
f=room(put(laugh(FR,.08,1.32,-1.5,rate=.917),1.8,k="friend's laugh"),-15)
q=put(laugh("../s1/src/fs-381275.wav",.55,2.6,0),12.25);put(laugh(FR,1.32,2.55,-1,rate=.917),12.45,q);put(laugh("../s1/src/fs-381275.wav",2.6,3.4,-2),13.5,q)
T["boys laughing through the wall"]=[12.25,END]
for n_,a,c,t0,v in (("360607",.3,.65,12.6,-22),("266103",0,1.,13.0,-24),("201668",.3,.6,13.7,-22)):put(pk(fade(load(f"../s1/src/fs-{n_}.wav",a,c),.004,.1),v),t0,q)
T["their game, faint, through the wall"]=[12.6,14.0]
q=room(F(F(q,250,"high"),1700,"low",1),-12);q=lev(q[int(12.2*SR):],SP-9);q=put(q,12.2)
fan=F(F(load("../s1/src/fs-455671.wav",6,6+END),110,"high"),5000,"low")[:N];fan=np.r_[fan,np.zeros(N-len(fan))];fan=lev(fan,SP-25);T["room tone: ceiling fan"]=[0,END]
T["silence: only room tone under her line"]=[6.1,9.2]
pan=lambda x,p:np.stack([x*np.cos((p+1)*np.pi/4),x*np.sin((p+1)*np.pi/4)],1)*np.sqrt(2)
st={"sourabh":pan(son,.1),"mummy":pan(mum,0),"bells":pan(b,-.06),"door":pan(d,.18),"laugh":pan(f,.18),"through-wall":pan(q,.15),"room":pan(fan,0)}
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
print("phone band dB:",{n:F0(st[s],a,b) for n,s,a,b in (("step1","bells",.2,.5),("step2","bells",.9,1.2),("sway","bells",1.6,1.8),("step3","bells",2.36,2.6),("handle","door",1.3,1.8),("laugh","laugh",1.8,3.1),("Mummy!","sourabh",3.2,3.8),("chhan","bells",3.74,3.94),("Is umar","sourabh",3.95,5),("Sharam","sourabh",5.16,6),("her line","mummy",6.8,9.15),("Chal","sourabh",9.42,10.8),("thud","door",10.8,11.05),("wall","through-wall",12.3,14.1),("bells after choke","bells",2.62,3.7),("bells at end","bells",12.6,14.3)))})
print("0.25 s RMS:",[round(20*np.log10(np.sqrt((y[int(a*SR):int((a+.25)*SR)]**2).mean())+1e-9)) for a in np.arange(0,END,.25)])
def wr(p,x):
    if os.path.exists(p):sys.exit(p+" exists")
    sf.write(p,x,SR,subtype="PCM_24")
wr(f"hook-v5-{V}.wav",y);[wr(f"stems/{V}-{a}.wav",x) for a,x in st.items()]
json.dump({"file":f"hook-v5-{V}.wav","length":END,"unit":"seconds [start, end]","cuts":CUTS,"lines":L,"sounds":dict(sorted(T.items(),key=lambda i:i[1][0]))},open(f"timing-{V}.json","w"),indent=1,ensure_ascii=False)
