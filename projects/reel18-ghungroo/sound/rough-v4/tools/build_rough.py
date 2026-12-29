"""Rough hook without voices. From sound/rough-v4: build_rough.py audio|video|mux. Refuses to overwrite."""
import json,os,re,subprocess,sys
import numpy as np
END=13.0;FPS=30;R="../../";W,H=1080,1920
WAV="rough-novoice-2.wav";SIL="/private/tmp/claude-501/s/825668324672/scratchpad/rough-silent.mp4";OUT=R+"rough/Hook rough 1.mp4"
SHOTS=[("A",0,"board/frames/S1-01a.png"),("A door",1.0,"rough/r1/A-door.png"),("B1",2.2,"rough/r1/B1-open.png"),("B2",3.0,"rough/r1/B2-hurt.png"),
 ("C",3.8,"rough/r1/C-boys.png"),("B2 again",5.8,"rough/r1/B2-hurt.png"),("D",8.4,"rough/r1/D-hide.png"),("E",10.0,"rough/r1/E-silent.png")]
ZOOM=[(1,1.025),(1.025,1.05),(1,1.012),(1.012,1.025),(1,1.03),(1.025,1.06),(1,1.03),(1,1.05)]
SUBS=[("SOURABH","Mummy!",3.0,3.75),("SOURABH","Is umar mein dance?",3.9,5.6),("SOURABH","Sharam nahi aati?",5.8,6.85),
 ("MUMMY","Woh... bas aise hi, beta.",7.0,8.4),("SOURABH","Chal yaar, game laga.",8.55,9.85)]
def new(p):
    if os.path.exists(p): sys.exit(p+" exists")
def audio():
    import soundfile as sf
    from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
    from scipy.ndimage import minimum_filter1d,uniform_filter1d
    new(WAV);SR=48000;N=int(END*SR);db=lambda g:10**(g/20);T={}
    F=lambda x,f,k,o=2:sosfilt(butter(o,f,k,fs=SR,output="sos"),x)
    def load(f,a,b):
        x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-ss",str(a),"-to",str(b),"-i",f,"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout,np.float32).astype(float);return x
    def clip(f,a,b,pk,i=.004,o=.1,hp=150):
        x=F(load(f,a,b),hp,"high");n,m=int(i*SR),int(o*SR);x[:n]*=np.linspace(0,1,n);x[-m:]*=np.cos(np.linspace(0,np.pi/2,m))**2;return x/np.abs(x).max()*db(pk)
    def put(y,x,t,k=None):
        i=int(t*SR);x=x[:N-i];y[i:i+len(x)]+=x
        if k:T[k]=[round(t,2),round(t+len(x)/SR,2)]
    r=np.random.default_rng(3);t=np.arange(int(.6*SR))/SR;ir=F(r.normal(0,1,len(t))*np.exp(-6.91*t/.45),4500,"low");ir[:int(.006*SR)]=0;ir/=np.sqrt((ir**2).sum())
    room=lambda x:x+fftconvolve(x,ir)[:N]*db(-17)
    wall=lambda x:room(F(F(x,250,"high"),1500,"low"))
    G="../s1/src/fs-700521.wav";G2="../s1/src/fs-365406.wav"
    b=np.zeros(N)
    for k,(t0,pk) in enumerate([(0,-11),(.52,-13),(1.04,-11),(1.56,-13),(2.0,-12)]):
        put(b,clip(G,52.30,53.05,pk) if k%2==0 else clip(G2,260.0,260.62,pk),t0)
    b=room(b);i,n=int(2.2*SR),int(.03*SR);b[i-n:i]*=np.linspace(1,0,n);b[i:]=0;T["bells: soft rhythm"]=[0,2.2];T["bells: stop dead"]=[2.17,2.2]
    l=np.zeros(N);put(l,clip(G,9.06,9.42,-14,.004,.2),2.65,"bells: one late chhan");b+=room(l)
    m=np.zeros(N);put(m,F(clip(G,9.06,9.42,0,.004,.2),1800,"low"),8.62,"bells: one muffled chhan, under the saree");b+=room(m/np.abs(m).max()*db(-13))
    d=np.zeros(N);put(d,clip("src/fs-801838.wav",.22,1.25,-9,.01,.2),.97,"door handle and door opening")
    x=clip("src/fs-184307.wav",.25,1.7,-4,.02,.4,60);pk=np.argmax(np.abs(x))/SR;put(d,x,9.4-pk,"door closing");T["door thud"]=[9.4,9.75];d=room(d)
    g=np.zeros(N);x=clip("src/fs-720133.wav",.48,1.55,-4,.01,.15,200);put(g,x,1.4,"friend's giggle");g=room(g)
    q=np.zeros(N)
    for f,a,c,t0,v in (("381275",.55,3.2,9.95,0),("525252",19.5,20.9,10.3,-3),("525252",3.0,4.0,11.55,-4),("381275",.55,2.4,11.75,-3)): put(q,clip(f"../s1/src/fs-{f}.wav",a,c,v,.05,.3,200),t0)
    T["boys laughing through the wall"]=[9.95,13.0]
    for f,a,c,t0,v in (("360607",.3,.65,10.1,-9),("201668",.3,.6,10.9,-10),("266103",0,1.0,11.2,-11),("360607",.9,1.3,12.2,-9)): put(q,clip(f"../s1/src/fs-{f}.wav",a,c,v),t0)
    T["their game, faint, through the wall"]=[10.1,12.6];q=wall(q);q=q/np.abs(q).max()*db(-11)
    fan=F(F(load("../s1/src/fs-455671.wav",6,6+END)[:N],110,"high"),5000,"low");fan=np.r_[fan,np.zeros(N-len(fan))];fan*=db(-50)/np.sqrt((fan**2).mean());T["room tone: ceiling fan"]=[0,13.0]
    T["silence: only room tone, under both lines"]=[5.8,8.4]
    pan=lambda x,p:np.stack([x*np.cos((p+1)*np.pi/4),x*np.sin((p+1)*np.pi/4)],1)*np.sqrt(2)
    mix=sum(pan(a,p) for a,p in ((b,-.08),(d,.2),(g,.2),(q,.15),(fan,0)))
    e=np.ones(N);n=int(.12*SR);e[-n:]=np.cos(np.linspace(0,np.pi/2,n))**2;mix*=e[:,None]
    def lufs(x):
        o=subprocess.run(["ffmpeg","-hide_banner","-f","f64le","-ar",str(SR),"-ac","2","-i","-","-af","ebur128=peak=true","-f","null","-"],input=x.astype("<f8").tobytes(),capture_output=True).stderr.decode();o=o[o.rindex("Summary"):]
        return float(re.search(r"I:\s+(-?[\d.]+)",o)[1]),float(re.search(r"Peak:\s+(-?[\d.]+)",o)[1])
    g0=-18-lufs(mix)[0];x=mix*db(g0);p=np.abs(resample_poly(x,4,1,axis=0)).reshape(N,-1).max(1);w=int(.004*SR)
    need=np.minimum(1,db(-2)/np.maximum(p,1e-9));gain=np.minimum(uniform_filter1d(minimum_filter1d(need,2*w+1),w),need);x*=gain[:,None]
    print("gain",round(g0,1),"worst limiting dB",round(20*np.log10(gain.min()),1),"LUFS,TP",lufs(x))
    print("0.2 s RMS:",[round(20*np.log10(np.sqrt((x[int(a*SR):int((a+.2)*SR)]**2).mean())+1e-9)) for a in np.arange(0,END,.2)])
    for k,s in (("giggle",g),("bells",b)): print(k,"1.5-2.2 above 500 Hz dB",round(20*np.log10(np.sqrt((F(s,500,"high")[int(1.5*SR):int(2.2*SR)]**2).mean()))+g0,1))
    sf.write(WAV,x,SR,subtype="PCM_24")
    c=[s[1] for s in SHOTS]+[END]
    json.dump({"file":WAV,"length":END,"note":"no voices; lines are subtitle times","cuts":{s[0]:[c[i],c[i+1]] for i,s in enumerate(SHOTS)},
      "lines":[{"who":a,"text":t,"start":s,"end":e} for a,t,s,e in SUBS],"sounds":dict(sorted(T.items(),key=lambda i:i[1][0]))},open("timing-novoice-2.json","w"),indent=1)
def video():
    from PIL import Image,ImageDraw,ImageFont
    im=[]
    for _,_,p in SHOTS:
        a=Image.open(R+p).convert('RGB');s=1.06*max(W/a.width,H/a.height);im.append(a.resize((round(a.width*s),round(a.height*s)),Image.LANCZOS))
    st=[s[1] for s in SHOTS]+[END]
    def shot(i,t):
        z0,z1=ZOOM[i];z=z0+(z1-z0)*np.clip((t-st[i])/(st[i+1]-st[i]),-.2,1.2);z=min(1.06,max(1,z))/1.06;w,h=im[i].size
        return np.asarray(im[i].transform((W,H),Image.AFFINE,(1/z,0,w/2-W/2/z,0,1/z,h/2-H/2/z),Image.BICUBIC)).astype(np.float32)
    fd="/System/Library/Fonts/Supplemental/Arial Bold.ttf";f1,f2=ImageFont.truetype(fd,40),ImageFont.truetype(fd,70);ov=[]
    for who,tx,_,_ in SUBS:
        o=Image.new("RGBA",(W,H));d=ImageDraw.Draw(o);w=max(d.textlength(tx,f2),d.textlength(who,f1))+90
        d.rounded_rectangle(((W-w)/2,1450,(W+w)/2,1640),28,fill=(0,0,0,185))
        d.text((W/2,1490),who,font=f1,fill=(120,200,255) if who=="SOURABH" else (255,205,80),anchor="mm");d.text((W/2,1573),tx,font=f2,fill="white",anchor="mm")
        a=np.asarray(o).astype(np.float32);ov.append((a[...,:3],a[...,3:]/255))
    new(SIL);ff=subprocess.Popen(["ffmpeg","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-crf","17","-preset","fast","-pix_fmt","yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-vf","scale=out_color_matrix=bt709",SIL],stdin=subprocess.PIPE)
    for n in range(int(END*FPS)):
        t=n/FPS;i=max(k for k in range(len(SHOTS)) if t>=st[k]-1e-6);y=shot(i,t)
        for k in range(1,len(SHOTS)):          # 6-frame soft joins centred on the cut; B2 to C is hard
            j=n-round(st[k]*FPS)
            if SHOTS[k][0]!="C" and -3<=j<3: a=(j+3.5)/6;y=shot(k-1,t)*(1-a)+shot(k,t)*a
        for (c,a),(_,_,s,e) in zip(ov,SUBS):
            if s-1e-6<=t<e-1e-6: y=y*(1-a)+c*a
        ff.stdin.write(np.clip(y+.5,0,255).astype(np.uint8).tobytes())
    ff.stdin.close();sys.exit(ff.wait())
def mux():
    new(OUT);subprocess.run(["ffmpeg","-v","error","-n","-i",SIL,"-i",WAV,"-c:v","copy","-c:a","aac","-b:a","256k","-t",str(END),"-movflags","+faststart",OUT],check=True)
{"audio":audio,"video":video,"mux":mux}[sys.argv[1]]()
