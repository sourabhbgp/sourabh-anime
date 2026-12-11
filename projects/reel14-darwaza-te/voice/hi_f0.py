import json,sys; sys.path.insert(0,"voice")
import soundfile as sf,numpy as np
from prosody import stats
from scipy.signal import resample_poly
v=sf.read("../reel14-darwaza/sound/r14n/stems-r14n-voice.wav",always_2d=True)[0].mean(1); b=sf.read("bed/boy-hindi.wav",always_2d=True)[0].mean(1)
for d in json.load(open("lines.json"))["lines"]:
    x=(b if d["id"]=="12" else v)[int(d["start"]*48000):int(d["end"]*48000)]; s=stats(resample_poly(x,1,3)); print("HI",d["id"],d["speaker"],d["age"],s["dur"],"f0",s["f0_med"],"rng",s["range_st"],"end",s["end_vs_start_st"],"voiced",s["voiced_ratio"])
