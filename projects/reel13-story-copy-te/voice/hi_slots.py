"""Hindi slots: energy phrases + Whisper words on the posted voice stem; Whisper on fx and amb for baked words."""
import sys, numpy as np, soundfile as sf, mlx_whisper, json
from scipy.signal import resample_poly
SR=48000
v=sf.read("bed/voice.wav",always_2d=True)[0].mean(1)
h=240; n=len(v)//h; e=20*np.log10(np.sqrt(np.mean(v[:n*h].reshape(n,h)**2,1))+1e-9)
def phr(a,b,th,gap=.10):
    s=[]
    for k in np.nonzero(e[int(a/.005):int(b/.005)]>th)[0]:
        t=a+k*.005
        if s and t-s[-1][1]<gap: s[-1][1]=t+.005
        else: s.append([t,t+.005])
    return [(round(p,2),round(q,2),round(float(e[int(p/.005):int(q/.005)].max()),0)) for p,q in s if q-p>.03]
print("phrases -42:",phr(0,129.4,-42))
def w(x,**k): return mlx_whisper.transcribe(resample_poly(x,1,3).astype(np.float32),path_or_hf_repo="mlx-community/whisper-large-v3-turbo",temperature=0.0,condition_on_previous_text=False,**k)
for a,b in [(2.8,6.6),(7.3,10),(9.9,12.1),(12,15.8),(30.8,34.15),(33.9,38.6),(60,62.5),(62.3,68.8),(68.9,72.8),(73,74.6),(74.8,76.2),(81.5,85.5),(98.4,102.6),(113,115.6),(116,118.5),(118.8,123.6)]:
    r=w(np.pad(v[int(a*SR):int(b*SR)],14400),language="hi",word_timestamps=True)
    print(a,[(x["word"].strip(),round(x["start"]+a-.3,2),round(x["end"]+a-.3,2)) for s in r["segments"] for x in s["words"]],flush=True)
for st in ("fx","amb"):
    x=sf.read(f"bed/{st}.wav",always_2d=True)[0].mean(1); x=x/np.abs(x).max()*.9
    for lang in ("hi","en"):
        r=w(x,language=lang); print(st,lang,[(round(s["start"],1),round(s["end"],1),s["text"],round(s["no_speech_prob"],2),round(s["avg_logprob"],2)) for s in r["segments"]][:40],flush=True)
