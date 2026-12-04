"""Phone band: an fx/voice event's level vs everything else at the same moment (100 ms after the event)."""
import subprocess, json, numpy as np, sys
SR = 48000; AF = "pan=mono|c0=0.5*c0+0.5*c1,highpass=f=300:p=2,lowpass=f=3400:p=2"
def load(p): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-af",AF,"-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout,np.float32).astype(float)
d = lambda a: 20*np.log10(np.sqrt(np.mean(a**2))+1e-12)
st = {k: load(f"stems/v2/{k}.wav") for k in ("bell","beds","fx","voice")}
T = json.load(open("hook-v2.json"))["sounds"]
for k, stem, dur in (("creak","fx",.15),("phone","fx",.1),("slap","fx",.1),("catch","fx",.15),("knee","fx",.1),("gasp","fx",.12),
                     ("thud","fx",.1),("breath","voice",.3),("giggle_muff","fx",.3),("snap","fx",.2),("stop","fx",.05),("run","fx",.5),
                     ("hand","fx",.4),("crow","fx",.3)):
    sl = slice(int(T[k]*SR), int((T[k]+dur)*SR)); a = st[stem][sl]; rest = sum(v for kk,v in st.items() if kk!=stem)[sl]
    print(f"{k:12s} {T[k]:5.2f} {stem:5s} {d(a):6.1f}  rest {d(rest):6.1f}  -> {d(a)-d(rest):+5.1f} dB")
