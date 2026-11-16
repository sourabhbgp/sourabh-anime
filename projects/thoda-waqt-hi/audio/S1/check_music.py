"""Round-6 music check from stems-<name>: voice margin over music+rain per line; music level per part."""
import sys, json, subprocess, numpy as np
SR = 48000
T = json.load(open("timing.json")); B = T["beats"]
def load(p): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout,np.float32)
rms = lambda x: 20*np.log10(np.sqrt(np.mean(x**2))+1e-12)
for name in sys.argv[1:]:
    d = f"stems-{name}"; v, r, m = (load(f"{d}/{n}.wav") for n in ["voice","rain","music"])
    lm = []
    for l in T["lines"]:
        a, b = int(l["voice_on"]*SR), int((l["end"]-0.2)*SR)
        lm.append(f'{rms(v[a:b]) - rms(m[a:b] + r[a:b]):4.1f}/{rms(m[a:b]):5.1f}')
    sec = {"p1 gaps": [(4.98, 6.5), (10.2, 11.2)], "exit": [(17.1, 21.3)], "alone": [(21.3, 24.2)], "knees": [(24.2, 30.3)],
           "after tear": [(31.0, 36.6)], "tail": [(36.7, 41.6)]}
    out = [f"{k} {rms(np.concatenate([m[int(a*SR):int(b*SR)] for a, b in ws])):5.1f}" for k, ws in sec.items()]
    print(f"{name[6:20]:14} lines(margin/music) " + " ".join(lm) + " | " + "  ".join(out))
