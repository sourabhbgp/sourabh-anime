"""Words read back from the film's sound, in pieces with no line cut. ../../.venv-voice/bin/python video/film/work/readback_r4.py FILE"""
import subprocess,sys,numpy as np,mlx_whisper
al="";R=[]
for a,b in ((0,5.3),(5.8,15.5),(15.8,30.5),(31,40.5),(50,63.7),(63.8,83.8),(86.9,90.6),(99.6,105.6),(108,117.3),(118,123)):
    x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-ss",str(a),"-t",str(b-a),"-i",sys.argv[1],"-vn","-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout,np.float32); x=np.concatenate([np.zeros(6000),x,np.zeros(8000)]).astype(np.float32)
    s=mlx_whisper.transcribe(x,language="hi",path_or_hf_repo="mlx-community/whisper-large-v3-turbo",condition_on_previous_text=False,temperature=0.0)["text"].strip(); R.append((a,b,s))
from unicodedata import name
def rom(s): return "".join(c if ord(c)<128 else (lambda n:"" if "VIRAMA" in n or "NUKTA" in n else "~" if "CANDRABINDU" in n or "ANUSVARA" in n else n.split()[-1].lower().replace("aa","A") if "LETTER" in n else ":"+n.split()[-1].lower())(name(c,"?")) for c in s)
for a,b,s in R: print("%6.1f %6.1f |"%(a,b),rom(s))
