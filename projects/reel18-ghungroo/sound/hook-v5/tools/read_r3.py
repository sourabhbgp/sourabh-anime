"""Read-back of a mix: full mix and phone band, from 2.6 s to 10.6 s, and each line alone. read.py wav timing.json"""
import sys,json,numpy as np,mlx_whisper
from scipy.signal import butter,sosfilt
from hear import load
x=load(sys.argv[1]);T=json.load(open(sys.argv[2]))
ph=sosfilt(butter(4,[450,6500],"band",fs=16000,output="sos"),x);ph=(ph+np.random.default_rng(1).normal(0,10**(-45/20),len(ph))).astype(np.float32)
def rd(y):
    y=np.r_[np.zeros(4800),y,np.zeros(8000)].astype(np.float32)
    s=mlx_whisper.transcribe(y,language="hi",path_or_hf_repo="mlx-community/whisper-large-v3-turbo",word_timestamps=True,condition_on_previous_text=False,temperature=0.)["segments"]
    return " ".join(f'{w["word"].strip()}({w["probability"]:.2f})' for q in s for w in q["words"])
for n,y in(("full",x),("phone",ph)):
    print(n,"scene:",rd(y[int(1.8*16000):int(12.4*16000)]))
    for l in T["lines"]:print("  ",l["text"],l["start"],l["end"],"->",rd(y[int((l["start"]-.1)*16000):int((l["end"]+.1)*16000)]))
