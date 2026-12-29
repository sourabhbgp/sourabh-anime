"""Adds word times (Whisper on the voice stems, edges held to the line) and writes timing.json."""
import json,os,numpy as np,mlx_whisper
from hear import load
if "\"words\"" in open("timing-r2.json").read():raise SystemExit("timing.json exists")
J=json.load(open("timing-r2.json"));x=load("stems/r2-sourabh.wav")+load("stems/r2-mummy.wav")
W=[w for s in mlx_whisper.transcribe((x/abs(x).max()*.7)[int(1.8*16000):int(10.5*16000)],language="hi",path_or_hf_repo="mlx-community/whisper-large-v3-turbo",word_timestamps=True,condition_on_previous_text=False,temperature=0.)["segments"] for w in s["words"]]
for w in W:w["start"]=float(w["start"])+1.8;w["end"]=float(w["end"])+1.8
print([(w["word"],w["start"],w["end"]) for w in W]);words=[w for l in J["lines"] for w in l["text"].split()];assert len(W)==len(words)==21,(len(W),len(words))
J["lines"].sort(key=lambda l:l["start"]);k=0
for l in J["lines"]:
    t=l["text"].split();l["words"]=[]
    for i,a in enumerate(t):
        w=W[k];k+=1;l["words"].append({"w":a,"start":l["start"] if i==0 else round(max(l["start"],w["start"]),2),"end":l["end"] if i==len(t)-1 else round(min(l["end"],w["end"]),2)})
J["note"]="word times from Whisper, about 0.1 s accurate"
json.dump(J,open("timing-r2.json","w"),indent=1,ensure_ascii=False)
for l in J["lines"]:print(l)
