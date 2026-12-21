"""How his breath trembles: level every 0.05 s. trem.py file:from:to"""
import sys, subprocess, numpy as np
for a in sys.argv[1:]:
    p, s, e = a.split(":"); x = np.frombuffer(subprocess.run(["ffmpeg","-v","error","-ss",s,"-to",e,"-i",p,"-ac","1","-ar","48000","-f","f32le","-"],capture_output=True).stdout, np.float32); n = 2400
    print(a, " ".join("%.0f" % (20*np.log10(np.sqrt((x[i:i+n]**2).mean())+1e-9)) for i in range(0, len(x)-n, n)))
