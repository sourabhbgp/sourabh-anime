import json,sys; sys.path.insert(0,"voice")
import numpy as np, soundfile as sf
from prosody import stats
from scipy.signal import resample_poly
v=sf.read("bed/voice.wav",always_2d=True)[0].mean(1)
for d in json.load(open("lines.json"))["lines"]:
    x=v[int(d["start"]*48000):int(d["end"]*48000)]; s=stats(resample_poly(x,1,3))
    fr=20*np.log10(np.sqrt(np.mean(x[:len(x)//480*480].reshape(-1,480)**2,1))+1e-9); g=fr[fr>fr.max()-40]
    print("HI",d["id"],"dyn %.1f"%(np.percentile(g,95)-np.percentile(g,30)),s["dur"],"f0",s["f0_med"],"rng",s["range_st"],"end",s["end_vs_start_st"],"voiced",s["voiced_ratio"])
