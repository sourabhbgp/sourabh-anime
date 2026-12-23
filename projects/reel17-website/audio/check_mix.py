"""Checks on the finished r1 mix: levels, phone band clearance, joins, loop, rests. A few seconds."""
import json,subprocess,numpy as np,soundfile as sf
from pathlib import Path
from scipy.signal import butter,sosfiltfilt
import sys
A=Path(__file__).parent; T=json.load(open(A/"timing.json")); SR=48000
m=sf.read(A/"reel17-audio-r1.wav")[0]; st={n:sf.read(A/f"stems/{n}.wav")[0] for n in("film","voice","rain","room","fx","music")}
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
print("music minus rain+room, 300-4000 Hz, 7.5 to 17 s:",[round(D(cut(mid['music'],t,t+1))-D(cut(mid['rain']+mid['room'],t,t+1))) for t in np.arange(7.5,17,1)])
mw=np.array([D(cut(st['music'],t,t+1)) for t in np.arange(7.6,16.2,.5)]); print("music 1 s windows vs median, worst dip",round((mw-np.median(mw)).min(),1),"dB")
# clicks: high-band energy jump in 1 ms against the 40 ms around it, at every join, and the loop
hp=butter(4,9000,"high",fs=SR,output="sos"); lap=np.concatenate([m,m]); h=sosfiltfilt(hp,lap,axis=0).mean(1); N=len(m)
def click(t):
    i=int(t*SR); return 10*np.log10((h[i-48:i+48]**2).mean()/((np.r_[h[i-2400:i-200],h[i+200:i+2400]]**2).mean()+1e-14)+1e-9)
hf=sosfiltfilt(hp,np.concatenate([st["film"]]*2),axis=0).mean(1); i=int((T["length_s"]-T["film_offset_s"])*SR); print("film stem alone at its restart, 9 kHz+ level before/after:",round(D(hf[i-480:i])),round(D(hf[i:i+48])),round(D(hf[i+48:i+2400])))
print("click score dB (over about 12 = suspicious):",{n:round(click(t),1) for n,t in [("loop",N/SR),("film resumes",17.2),("rain in",1.5),("music in",5.9)]+[("cut "+l["id"],l["cut_at"]) for l in T["lines"]]})
d=np.abs(np.diff(lap,axis=0)).max(1); print("loop step",round(float(d[N-1]),4),"largest steps within 20 ms",round(float(d[N-960:N+960].max()),4),"| first sample",m[0],"last",m[-1])
print("loop levels 100 ms before/after:",round(D(m[-4800:]),1),round(D(m[:4800]),1),"| non-film stems in last 20 ms:",[round(D(v[-960:])) for k,v in st.items() if k!="film"])
print("silence check, quietest 50 ms:",round(min(D(m[i:i+2400]) for i in range(0,N-2400,2400)),1),"dB")
print("mono fold loss",round(D(m.mean(1))-D(m),2),"dB; DC",m.mean(0).round(5),"; clipped",int((np.abs(m)>=.999).sum()))
o=subprocess.run(["ffmpeg","-hide_banner","-i",str(A/"reel17-audio-r1.wav"),"-af","ebur128=peak=true","-f","null","-"],capture_output=True,text=True).stderr
import re; stt=[float(x) for x in re.findall(r" S:\s*(-?[\d.]+)",o)]; print("max short-term",max(stt),o[o.rindex("Summary"):].split()[2:5])
o=subprocess.run(["ffmpeg","-hide_banner","-i",str(A/"reel17-audio-r1.mp3"),"-af","ebur128=peak=true","-f","null","-"],capture_output=True,text=True).stderr; print("mp3",re.findall(r"(?:I|Peak):\s+(-?[\d.]+)",o[o.rindex("Summary"):]))

# phone file for Whisper: mono, 500-8000 Hz, small-speaker bump
subprocess.run(["ffmpeg","-v","error","-y","-i",str(A/"reel17-audio-r1.wav"),"-af","pan=mono|c0=0.5*c0+0.5*c1,highpass=f=500:p=2,lowpass=f=8000:p=2,equalizer=f=6000:t=q:w=1.5:g=4",sys.argv[1]],check=True)
