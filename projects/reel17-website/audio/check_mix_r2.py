"""Checks on the finished r2 mix: levels, phone band clearance, joins, loop, rests. A few seconds."""
import json,subprocess,numpy as np,soundfile as sf
from pathlib import Path
from scipy.signal import butter,sosfiltfilt
import sys
A=Path(__file__).parent; T=json.load(open(A/"timing-r2.json")); SR=48000
m=sf.read(A/"reel17-audio-r2.wav")[0]; st={n:sf.read(A/f"stems/r2/{n}.wav")[0] for n in("film","voice","rain","room","fx","music")}
D=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
cut=lambda x,a,b:x[int(a*SR):int(b*SR)]
sos=butter(2,[500,8000],"band",fs=SR,output="sos"); ph={k:sosfiltfilt(sos,v.mean(1)) for k,v in st.items()}
so2=butter(2,[300,4000],"band",fs=SR,output="sos"); mid={k:sosfiltfilt(so2,v.mean(1)) for k,v in st.items()}
print("LINES: full-band level | phone band: voice over music, over rain+room, over everything else; worst 0.2 s window")
for l in T["lines"]:
    a,b=l["start"],l["end"]; v=ph["voice"]; o=sum(ph[k] for k in ph if k!="voice")
    ws=[]
    for i in range(int((b-a)/.2)):
        p=a+i*.2; q=D(cut(v,p,p+.2))
        if q>D(cut(v,a,b))-10: ws.append(q-D(cut(o,p,p+.2)))
    print(f" {l['id']:3} {a:.2f}-{b:.2f} {D(cut(st['voice'],a,b)):.1f} dB | {D(cut(v,a,b))-D(cut(ph['music'],a,b)):.1f} | {D(cut(v,a,b))-D(cut(ph['rain']+ph['room'],a,b)):.1f} | {D(cut(v,a,b))-D(cut(o,a,b)):.1f} | worst {min(ws):.1f}")
print("levels /0.5 s: mix, film, voice, rain, music, fx")
for i in range(int(T["length_s"]*2)): print(f"{i/2:5.1f}",*[f"{D(cut(x,i/2,i/2+.5)):6.0f}" for x in(m,st['film'],st['voice'],st['rain'],st['music'],st['fx'])])
print("music minus rain+room, 300-4000 Hz, 6.5 to 22 s:",[round(D(cut(mid['music'],t,t+1))-D(cut(mid['rain']+mid['room'],t,t+1))) for t in np.arange(6.5,22,1)])
mw=np.array([D(cut(st['music'],t,t+1)) for t in np.arange(6.4,21.1,.5)]); print("music 1 s windows vs median, worst dip",round((mw-np.median(mw)).min(),1),"dB")
# clicks: high-band energy jump in 1 ms against the 40 ms around it, at every join, and the loop
hp=butter(4,9000,"high",fs=SR,output="sos"); lap=np.concatenate([m,m]); h=sosfiltfilt(hp,lap,axis=0).mean(1); N=len(m)
def click(t):
    i=int(t*SR); return 10*np.log10((h[i-48:i+48]**2).mean()/((np.r_[h[i-2400:i-200],h[i+200:i+2400]]**2).mean()+1e-14)+1e-9)
MJ=next(s for s in T["sounds"] if s["kind"]=="music")
print("click score dB (over about 12 = suspicious):",[(n,round(float(click(t)),1)) for n,t in [("loop",N/SR),("rain in",1.5),("music in",MJ["start"])]+[("music join",t) for t in MJ["joins"]]+[("film stop",3.4)]+[("cut "+l["id"],l["cut_at"]) for l in T["lines"]]])
d=np.abs(np.diff(lap,axis=0)).max(1); print("loop step",round(float(d[N-1]),4),"largest steps within 20 ms",round(float(d[N-960:N+960].max()),4),"| first sample",m[0],"last",m[-1])
print("loop levels 100 ms before/after:",round(D(m[-4800:]),1),round(D(m[:4800]),1),"| non-film stems in last 20 ms:",[round(D(v[-960:])) for k,v in st.items() if k!="film"])
print("silence check, quietest 50 ms:",round(min(D(m[i:i+2400]) for i in range(0,N-2400,2400)),1),"dB")
print("mono fold loss",round(D(m.mean(1))-D(m),2),"dB; DC",m.mean(0).round(5),"; clipped",int((np.abs(m)>=.999).sum()))
o=subprocess.run(["ffmpeg","-hide_banner","-i",str(A/"reel17-audio-r2.wav"),"-af","ebur128=peak=true","-f","null","-"],capture_output=True,text=True).stderr
import re; stt=[float(x) for x in re.findall(r" S:\s*(-?[\d.]+)",o)]; print("max short-term",max(stt),o[o.rindex("Summary"):].split()[2:5])
o=subprocess.run(["ffmpeg","-hide_banner","-i",str(A/"reel17-audio-r2.mp3"),"-af","ebur128=peak=true","-f","null","-"],capture_output=True,text=True).stderr; print("mp3",re.findall(r"(?:I|Peak):\s+(-?[\d.]+)",o[o.rindex("Summary"):]))

# phone file for Whisper: mono, 500-8000 Hz, small-speaker bump
subprocess.run(["ffmpeg","-v","error","-y","-i",str(A/"reel17-audio-r2.wav"),"-af","pan=mono|c0=0.5*c0+0.5*c1,highpass=f=500:p=2,lowpass=f=8000:p=2,equalizer=f=6000:t=q:w=1.5:g=4",sys.argv[1]],check=True)

print("music against his active voice level, gaps (plan -10 to -12) and lines (plan -15 to -18, 4a and 4b about -20):")
print("film: loudest 50 ms at each event",[(n,round(max(D(cut(st["film"],t+k*.01,t+k*.01+.05)) for k in range(12)),1)) for n,t in (("ding 0",0),("foot",.2),("trip",.45),("gasp",.75),("thud",.97),("ding 1.24",1.22),("breath",1.43),("ding 2.48",2.46))])
VL=np.mean([D(cut(st["voice"],l["start"],l["end"])) for l in T["lines"]])
print(" gaps ",[(p["id"],round(D(cut(st["music"],p["start"],p["end"]))-VL,1),"over rain",round(D(cut(mid["music"],p["start"],p["end"]))-D(cut(mid["rain"]+mid["room"],p["start"],p["end"])))) for p in T["pauses"][2:]])
print(" lines",[(l["id"],round(D(cut(st["music"],l["start"],l["end"]))-VL,1)) for l in T["lines"]])
print("rain and room in the last 60 ms:",round(D(cut(st["rain"]+st["room"],22.74,22.8))),"music after 22.5:",round(D(cut(st["music"],22.5,22.8))))
