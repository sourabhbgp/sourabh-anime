"""Per-line pitch, loudness, pace for each take against the website takes. usage: lines_measure.py <take stem>..."""
import json,sys,os,glob,numpy as np
from concurrent.futures import ThreadPoolExecutor
from measure_voice import load,pitch,R
from pathlib import Path
A=Path(__file__).parent
def stats(x):
    f,l=pitch(x); act=l[l>l.max()-25]
    return dict(f0=round(float(np.median(f))),lo=round(float(np.percentile(f,10))),hi=round(float(np.percentile(f,90))),rms=round(float(10*np.log10(np.mean(10**(act/10)))),1),end=round(float(np.median(f[-max(5,len(f)//6):]))))
def bounds(t):
    h=json.load(open(A/f"voice/heard-{t}.json")); s=[q for q in h["silences"]]
    w=h["words"]; # 5 lines: gaps nearest to line changes, found by word counts 2,8? use known line starts from words
    return h
def job(p): return Path(p).name,stats(load(p))
web=sorted(glob.glob(os.path.expanduser("~/Desktop/sourabh-website/assets/voice-takes/final/[gm][ra]*.mp3")))
with ThreadPoolExecutor(6) as ex:
    for n,s in ex.map(job,web): print("web",n,s)
for t in sys.argv[1:]:
    x=load(str(A/f"voice/{t}.mp3")); cuts=json.load(open(A/("voice/cuts-r2.json" if t.startswith("r2") else "voice/cuts.json")))[t]
    r=[stats(x[int(a*R):int(b*R)]) for a,b in cuts]
    print(t); [print("  L",i+1,f"{b-a:.2f}s",s) for i,((a,b),s) in enumerate(zip(cuts,r))]
    print("  line loudness spread",round(max(q['rms'] for q in r)-min(q['rms'] for q in r),1),"dB; line f0 spread",round(12*np.log2(max(q['f0'] for q in r)/min(q['f0'] for q in r)),1),"st")
