"""Run after build.py, in this folder. Uses /tmp/st100k stems written by build.py."""
import subprocess,numpy as np,re,json
from scipy.signal import butter,sosfilt
SR=48000
def load(f):
    b=subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","2","-ar","48000","-f","f32le","-"],capture_output=True).stdout
    return np.frombuffer(b,np.float32).reshape(-1,2)
r=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
c=lambda x,a,b:x[int(a*SR):int(b*SR)]
for f in["mix-A.wav","stem-final.wav"]:
    x=load(f); o=subprocess.run(["ffmpeg","-hide_banner","-nostats","-i",f,"-af","ebur128=peak=true","-f","null","-"],capture_output=True,text=True).stderr
    st=[(float(a),float(b)) for a,b in re.findall(r"t:\s*([\d.]+).*?S:\s*(-?[\d.]+)",o)]
    n=int(.02*SR); w=20*np.log10(np.sqrt((x[:len(x)//n*n].reshape(-1,n*2)**2).mean(1))+1e-9)
    print(f,"len",len(x)/SR,"I",re.findall(r"I:\s+(-[\d.]+) LUFS\n",o)[-1],"TP",re.findall(r"Peak:\s+(-?[\d.]+)",o)[-1],"loudest 3s",max(b for a,b in st if a>3),"| clipped",int((np.abs(x)>=.999).sum()),
      "| quietest 20 ms %.1f at %.2f (0.2-31.2 s)"%(w[10:1560].min(),(10+w[10:1560].argmin())*.02),"zero runs",int((np.abs(x[:-1]).max(1)==0).sum()),
      "| biggest sample jump %.3f at %.2f"%(np.abs(np.diff(x,axis=0)).max(),np.abs(np.diff(x,axis=0)).max(1).argmax()/SR))
bp=lambda x:sosfilt(butter(2,[300,4000],"band",fs=SR,output="sos"),x,axis=0)
S={n:load(f"/tmp/st100k/{n}.wav") for n in("voice","bed","fx","pad","A")}; B={n:bp(x) for n,x in S.items()}
print("line: 300-4k Hz dB  voice | bed fx pad songA | margin over all the rest in mix-A")
for l in json.load(open("timing.json"))["lines"]:
    a,b=l["start"],l["end"]; v=r(c(B["voice"],a,b)); rest=sum(c(B[n],a,b) for n in("bed","fx","pad","A")); print(f'{l["id"]:6} {a:6.2f}-{b:5.2f} {v:6.1f} |',' '.join(f'{r(c(B[n],a,b)):7.1f}' for n in("bed","fx","pad","A")),f'| {v-r(rest):5.1f}')
print("music per second (A):",' '.join(f"{r(c(S['A'],t,t+1)):.0f}" for t in range(31)))
print("bed per second:",' '.join(f"{r(c(S['bed'],t,t+1)):.0f}" for t in range(31)))
m=load("mix-A.wav"); print("mix-A per half second:",' '.join(f"{t:g}:{r(c(m,t,t+.5)):.0f}" for t in np.arange(0,31.4,.5)))
for n,t in(("rustle",12.45),("horn1",15.0),("horn2",15.3),("rustle2",25.62)): print(n,round(r(c(S['fx'],t,t+.25)),1),end="; ")
v1=load("../stem-no-music.wav"); s=load("stem-final.wav"); print("\nvs v1 line RMS (v1, v2):")
T1={l["id"]:(l["start"],l["end"]) for l in json.load(open("../timing.json"))["lines"]}
T2={l["id"]:(l["start"],l["end"]) for l in json.load(open("timing.json"))["lines"]}
for i,j in(("01b-2","01c"),("02c-1","02c-1"),("02c-2","02c-2"),("02c-3","02c-3"),("04c-1","04c-1"),("04c-2","04c-2")): print(i,j,round(r(c(v1,*T1[i])),1),round(r(c(s,*T2[j])),1),end="; ")
print("03",round(r(c(v1,12.96,17.83)),1),round(r(np.concatenate([c(s,16.5,18.71),c(s,18.9,19.1)*0,c(s,19.3,21.49)])),1))
