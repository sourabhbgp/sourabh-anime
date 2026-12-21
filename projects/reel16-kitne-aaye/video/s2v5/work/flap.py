"""Mouth open/closed per scene frame from the voice stems of s2-r1 (set 1). Open on voiced syllables, 1 frame lead."""
import soundfile as sf, numpy as np, json
S='sound/s2v5/stems/'
def env(f):
    x,sr=sf.read(S+f); x=x.mean(1) if x.ndim>1 else x
    n=sr//30; fr=len(x)//n
    e=np.array([np.sqrt(np.mean(x[i*n:(i+1)*n]**2)) for i in range(fr)]); return 20*np.log10(e+1e-9)
def flap(db, th, lead=1, maxrun=6):
    pk=db.max(); o=(db>pk+th).astype(int)
    # break long open runs at the deepest local dip (a syllable edge)
    i=0
    while i<len(o):
        if o[i]:
            j=i
            while j<len(o) and o[j]: j+=1
            if j-i>maxrun:
                seg=db[i+2:j-2]
                if len(seg):
                    k=i+2+int(np.argmin(seg))
                    if db[k]<pk-4: o[k]=0
            i=j
        else: i+=1
    # min run 2 for open and closed (no single-frame flicker, except a bilabial close)
    o=np.roll(o,-lead); o[-lead:]=0
    return [int(v) for v in o]
R={}
R['papaA']=flap(env('line-1-A.wav'),-12)
R['beta']=flap(env('line-1-BETA.wav'),-14,maxrun=99)
R['papaB']=flap(env('line-1-B.wav'),-12)
for k,v in R.items():
    on=[i for i,x in enumerate(v) if x]; runs=[]; s=None
    for i in range(len(v)+1):
        x=v[i] if i<len(v) else 0
        if x and s is None: s=i
        if not x and s is not None: runs.append((s,i-1)); s=None
    print(k, runs)
json.dump(R,open('video/s2v5/work/flap.json','w'))
