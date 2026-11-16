"""Voice vs rain vs fx per line and per section, from the stems (dB RMS)."""
import json, subprocess, numpy as np
def load(p):
    return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","1","-ar","48000","-f","f32le","-"],capture_output=True).stdout,np.float32)
v, r, f = load("stems/voice.wav"), load("stems/rain.wav"), load("stems/fx.wav")
T = json.load(open("timing.json"))
rms = lambda x: 20*np.log10(np.sqrt(np.mean(x**2))+1e-12)
for l in T["lines"]:
    a, b = int(l["voice_on"]*48000), int(l["end"]*48000)
    print(f'{l["id"]:8} voice {rms(v[a:b]):6.1f}  rain {rms(r[a:b]):6.1f}  margin {rms(v[a:b])-rms(r[a:b]):5.1f} dB')
for name,(a,b) in {"open 0-0.3":(0,0.3),"hand 2.4-6":(2.4,6),"wait 14.5-19.4":(14.5,19.4),"muffle 23-25.3":(23,25.3),"snap 25.4-27":(25.4,27),"colder 30-33":(30,33),"alone 32-36":(32,36),"hold 42-47.6":(42,47.6)}.items():
    a,b=int(a*48000),int(b*48000); print(f'{name:16} rain {rms(r[a:b]):6.1f}  voice {rms(v[a:b]):6.1f}  fx {rms(f[a:b]):6.1f}')
