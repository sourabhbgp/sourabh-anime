"""Hook V5 sound. From sound/hook-v5: build.py r1. Writes hook-v5-<v>.wav, stems/<v>-*.wav (sum = mix), timing-<v>.json. Refuses to overwrite."""
import json,os,re,subprocess,sys,tempfile
import numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve,resample_poly
from scipy.ndimage import minimum_filter1d,uniform_filter1d
V=sys.argv[1];SR=48000;END=14.0;N=int(END*SR);SP=-20.;TARGET=-14.;CEIL=-1.9;db=lambda g:10**(g/20);T={};L=[]
CUTS={"A (door shut, S1-01a)":[0,.8],"A (door open)":[.8,2.5],"B1 open eyes":[2.5,3.35],"B2 hurt":[3.35,4.9],"C boys":[4.9,6.3],"B2 again, slightly closer":[6.3,8.90],"D hem and door":[8.90,10.7],"E silent bells":[10.7,END]}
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
def line(who,text,t,f,segs,gaps=(),lv=SP,wet=-18,tempo=1.):
    y=np.zeros(0)
    for i,(a,b) in enumerate(segs):
        s=fade(F(load(f,a,b,tempo),90,"high"),.004,.03);s=lev(s,SP) if len(s)>.35*SR else s*db(SP-ebu(load(f,segs[0][0],segs[-1][1]))[0]);y=np.r_[y,np.zeros(int(gaps[i-1]*SR)),s] if i else s
    y=y+.45*sosfiltfilt(butter(1,[1500,4500],"band",fs=SR,output="sos"),y);y=lev(y,lv);e=np.sqrt(np.maximum(sosfiltfilt(butter(1,12,"low",fs=SR,output="sos"),y**2),1e-12))
    y=lev(y*db(-np.maximum(20*np.log10(e)-(lv+2),0)*.5),lv);c=db(lv+12);y=np.where(abs(y)>c*.6,np.sign(y)*c*(.6+.4*np.tanh((abs(y)/c-.6)/.4)),y)
    L.append({"who":who,"text":text,"start":round(t,2),"end":round(t+len(y)/SR,2),"take":f});return room(put(y,t),wet)
B="takes/beta-1.mp3"
son=line("SOURABH","Mummy!",2.70,B,[(.07,.68)],(),SP,-14)+line("SOURABH","Is umar mein dance?",3.50,B,[(1.68,2.80)],(),SP,-14)\
   +line("SOURABH","Sharam nahi aati?",5.12,B,[(3.31,4.20)],(),SP+.5,-18)\
   +line("SOURABH","Chal yaar, game laga.",9.10,"takes/scene-3.mp3",[(6.70,7.37),(7.60,8.17)],(.18,),SP-2,-12,1.05)
mum=line("MUMMY","Woh... bas aise hi, beta.",6.50,"takes/scene-1.mp3",[(3.76,4.43),(4.64,4.97),(5.10,6.41)],(.06,.03),SP-.5,-20)
# bells: real dance steps
def pk(x,g):return x/np.abs(x).max()*db(g)
def bright(x):x=F(x,250,"high");return x+.8*sosfiltfilt(butter(1,[2200,5000],"band",fs=SR,output="sos"),x)
G,G2="../s1/src/fs-700521.wav","../s1/src/fs-365406.wav"
x=lev(fade(bright(load(G2,169.5,171.4)),.004,0),SP-3);c=db(-9);x=c*np.tanh(x/c)
b=room(put(x,0),-17);i,n=int(1.8*SR),int(.03*SR);b[i-n:i]*=np.linspace(1,0,n);b[i:]=0;T["bells: dance steps"]=[0,1.8];T["bells: stop dead"]=[1.77,1.8]
b+=room(put(pk(fade(bright(load(G,9.06,9.34)),.004,.15),-15),3.30,k="bells: one late chhan (she flinches)"),-17)
x=pk(F(fade(load(G,9.06,9.24),.004,.08),2200,"low"),-18);b+=room(put(x,8.92,k="bells: muffled chhan, hem comes down"),-20)
x=pk(fade(bright(load(G,52.30,52.62)),.004,.2),-20);b+=room(put(x,11.55,k="bells: last tick"),-17);T["bells: silent"]=[11.9,END]
# door
x=pk(fade(F(load("../rough-v4/src/fs-801838.wav",.22,1.25),150,"high"),.01,.25),-3);c=db(-11);d=put(c*np.tanh(x/c),.42,k="door handle and door opening")
x=pk(fade(F(load("../rough-v4/src/fs-184307.wav",.35,1.7),80,"high"),.02,.4),-3);p=np.argmax(np.abs(x))/SR;x+=1.5*F(x,[250,1500],"band",1);c=db(-9);x=c*np.tanh(x/c);put(x,10.52-p,d);T["door thud"]=[10.52,10.9];d=room(d,-16)
# the friend: one man's laugh, 1.5 semitones down by slowing
def laugh(f,a,b_,g,hp=170,rate=1.):
    x=load(f,a,b_)
    if rate!=1:x=np.interp(np.arange(0,len(x)-1,rate),np.arange(len(x)),x)
    x=lev(fade(F(x,hp,"high"),.03,.18),SP+g);c=db(SP+g+10);return c*np.tanh(x/c)
FR="src/fs-380100.wav"
f=room(put(laugh(FR,.08,1.32,-1.5,rate=.917),1.2,k="friend's laugh"),-15)
q=put(laugh("../s1/src/fs-381275.wav",.55,2.6,0),11.95);put(laugh(FR,1.32,2.55,-1,rate=.917),12.15,q);put(laugh("../s1/src/fs-381275.wav",2.6,3.4,-2),13.2,q)
T["boys laughing through the wall"]=[11.95,END]
for n_,a,c,t0,v in (("360607",.3,.65,12.3,-22),("266103",0,1.,12.7,-24),("201668",.3,.6,13.4,-22)):put(pk(fade(load(f"../s1/src/fs-{n_}.wav",a,c),.004,.1),v),t0,q)
T["their game, faint, through the wall"]=[12.3,13.7]
q=room(F(F(q,250,"high"),1700,"low",1),-12);q=lev(q[int(11.9*SR):],SP-9);q=put(q,11.9)
fan=F(F(load("../s1/src/fs-455671.wav",6,6+END),110,"high"),5000,"low")[:N];fan=np.r_[fan,np.zeros(N-len(fan))];fan=lev(fan,SP-25);T["room tone: ceiling fan"]=[0,END]
T["silence: only room tone under her line"]=[6.1,8.9]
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
print("phone band dB:",{n:F0(st[s],a,b) for n,s,a,b in (("steps","bells",0,1.8),("handle","door",.6,1.1),("laugh","laugh",1.2,2.5),("Mummy!","sourabh",2.7,3.27),("Is umar","sourabh",3.5,4.67),("chhan","bells",3.26,3.45),("Sharam","sourabh",5.12,6),("her line","mummy",6.52,8.8),("muffled","bells",8.86,9.05),("Chal","sourabh",9.12,10.4),("thud","door",10.5,10.75),("tick","bells",11.55,11.8),("wall","through-wall",12,13.8),("fan","room",7,8),("bells after stop","bells",1.81,3.2),("bells at end","bells",12.3,14))})
print("0.25 s RMS:",[round(20*np.log10(np.sqrt((y[int(a*SR):int((a+.25)*SR)]**2).mean())+1e-9)) for a in np.arange(0,END,.25)])
def wr(p,x):
    if os.path.exists(p):sys.exit(p+" exists")
    sf.write(p,x,SR,subtype="PCM_24")
wr(f"hook-v5-{V}.wav",y);[wr(f"stems/{V}-{a}.wav",x) for a,x in st.items()]
json.dump({"file":f"hook-v5-{V}.wav","length":END,"unit":"seconds [start, end]","cuts":CUTS,"lines":L,"sounds":dict(sorted(T.items(),key=lambda i:i[1][0]))},open(f"timing-{V}.json","w"),indent=1,ensure_ascii=False)
