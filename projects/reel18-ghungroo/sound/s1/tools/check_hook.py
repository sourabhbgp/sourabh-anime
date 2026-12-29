"""check_hook.py <version>: stem levels per moment, peaks, read-back full and phone, bell decay after the clamp."""
import sys,subprocess,numpy as np,soundfile as sf,mlx_whisper
from scipy.signal import butter,sosfilt,resample_poly
V=sys.argv[1];SR=48000;N="sourabh friend bells game room".split()
st={n:sf.read(f"stems/{V}-{n}.wav")[0] for n in N};mix=sf.read(f"hook-{V}.wav")[0]
bp=butter(2,[300,5000],"band",fs=SR,output="sos")
W=[("revive",.05,1.3),("strike",1.42,1.6),("ring",1.6,1.85),("chhan",2.05,2.65),("kaun",2.7,3.05),("Mummy",3.05,3.5),("band karo",3.55,4.25),("sab hans",4.4,5.25),("touch",5.55,5.8),("silence",5.95,6.75),("koi nahi",6.8,7.75),("Mummy hai",7.9,8.5),("roar",8.65,9.2),("alone",9.8,10.3)]
print("300-5000 Hz RMS dB".ljust(20)+"".join(n.rjust(9) for n in N)+"      mix")
for l,a,b in W: print(f"{l:12s}{a:4.1f}-{b:4.1f}"+"".join(f"{20*np.log10(np.sqrt((sosfilt(bp,x[:,0]*.5+x[:,1]*.5)[int(a*SR):int(b*SR)]**2).mean())+1e-9):9.1f}" for x in [*st.values(),mix]))
b=np.abs(st["bells"]).max(1);print("bells 20ms peaks 5.70-6.00",[round(20*np.log10(b[int(t*SR):int((t+.02)*SR)].max()+1e-6)) for t in np.arange(5.7,6.0,.02)])
print("mix min 50ms rms",min(20*np.log10(np.sqrt((mix[i:i+2400]**2).mean())+1e-9) for i in range(4800,len(mix)-9600,2400)).round(1))
ph=butter(2,[500,8000],"band",fs=SR,output="sos")
def hear(x): x=resample_poly(x.mean(1),1,3).astype(np.float32);x=x/abs(x).max()*.7;return mlx_whisper.transcribe(np.r_[np.zeros(6000,np.float32),x,np.zeros(8000,np.float32)],language="hi",path_or_hf_repo="mlx-community/whisper-large-v3-turbo",condition_on_previous_text=False,temperature=0.0)["text"].strip()
P=sosfilt(ph,mix,axis=0)
for l,a,b in (("ALL",0,10.4),("revive",0,1.45),("friend",1.75,3.12),("friend+mummy",1.75,4.4),("mummy",3.0,4.4),("sab",4.3,5.4),("koi",6.6,8.6)):
    s=slice(int(a*SR),int(b*SR));print(l,"| full:",hear(mix[s])[:90],"| phone:",hear(P[s])[:90],"| dry stem:",hear((st["sourabh"]+st["friend"])[s])[:90],flush=True)
