"""f0, loudness and energy islands of source files: env.py file..."""
import sys,numpy as np
from hear import load
for f in sys.argv[1:]:
    x=load(f);h=800;e=np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0,len(x)-h,h)]);d=20*np.log10(e/e.max()+1e-4)
    print("==",f,round(len(x)/16000,2),"\n","".join(" .:-=+*#%@"[int(np.clip((v+45)/5,0,9))] for v in d))
