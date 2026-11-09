import json, numpy as np, soundfile as sf, mlx_whisper
from indic_transliteration import sanscript
from indic_transliteration.sanscript import transliterate
P='/Users/sourabh/Desktop/sourabh-anime/projects/everyday-ai-totli-zabaan-hi'; Q=f'{P}/render/new1-qa/sound'; SR=48000
x,_=sf.read(f'{Q}/mp4audio.wav',dtype='float32',always_2d=True); m=x.mean(1)
from scipy.signal import resample_poly
segs=[('S1 b1',0.0,3.0),('S1 m1',5.7,9.0),('S1 b2',8.7,13.2),('S1 b4',15.0,18.2),('S4 call',46.6,49.6),('S4 peak',54.6,64.0),
      ('S6 toddler',80.8,83.2),('S6 nani',83.5,87.2),('S6 mummy1',87.1,91.4),('S6 mummy2a',92.1,93.8),('S6 mummy2b',94.9,96.5),
      ('S7 bai',123.1,125.1),('S7 beta',128.7,131.8),('narrator',138.2,147.6)]
out=[]
for nm,a,b in segs:
    y=resample_poly(m[int(a*SR):int(b*SR)],1,3).astype(np.float32)
    best=[]
    for model in ['mlx-community/whisper-large-v3-turbo','mlx-community/whisper-large-v3-mlx']:
        r=mlx_whisper.transcribe(y,path_or_hf_repo=model,language='hi',condition_on_previous_text=False,temperature=0.0)
        t=r['text'].strip(); best.append(dict(model=model.split('/')[-1],deva=t,hk=transliterate(t,sanscript.DEVANAGARI,sanscript.HK)))
    out.append(dict(seg=nm,film=[a,b],runs=best))
json.dump(out,open(f'{Q}/a5-whisper.json','w'),ensure_ascii=False,indent=1)
with open(f'{Q}/a5-whisper-roman.txt','w') as f:
    for o in out:
        for r in o['runs']: f.write(f"{o['seg']:12s} {o['film'][0]:6.1f}-{o['film'][1]:6.1f} {r['model']:24s} {r['hk']}\n")
