"""Self-check of the takes: whole-take Whisper (hi), pauses, pitch, loudness. Romanized printout, Devanagari only to file."""
import sys, json, subprocess, unicodedata, numpy as np
from pathlib import Path
import mlx_whisper
P=Path(__file__).resolve().parent.parent
def rom(t):
    o=""
    for c in t:
        n=unicodedata.name(c,"")
        if n.startswith("DEVANAGARI"):
            if "VIRAMA" in n: o=o[:-1] if o.endswith("a") else o
            elif "VOWEL SIGN" in n: o=(o[:-1] if o.endswith("a") else o)+n.split()[-1].lower()
            elif "LETTER" in n: o+=n.split()[-1].lower()
            elif "ANUSVARA" in n or "CANDRABINDU" in n: o+="n"
            else: o+="."
        else: o+=c
    return o
def load(f):
    raw=subprocess.run(["ffmpeg","-v","error","-i",str(f),"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout
    return np.frombuffer(raw,np.float32)
def f0(x,sr=16000,lo=70,hi=450):
    out=[];w=640;peak=np.sqrt(np.mean(x**2))
    for i in range(0,len(x)-w*2,160):
        s=x[i:i+w*2]-x[i:i+w*2].mean()
        if np.sqrt(np.mean(s**2))<peak*0.5: continue
        s=s*np.hanning(len(s))
        a=np.fft.irfft(np.abs(np.fft.rfft(s,4096))**2); a=a/a[0]
        win=np.hanning(w*2); b=np.fft.irfft(np.abs(np.fft.rfft(win,4096))**2); a=a/(b/b[0]+1e-6)
        l,h=sr//hi,sr//lo; seg=a[l:h]; m=seg.max()
        if m<0.6: continue
        # first strong peak, avoids octave-down errors
        for k in range(1,len(seg)-1):
            if seg[k]>0.88*m and seg[k]>=seg[k-1] and seg[k]>=seg[k+1]: out.append(sr/(l+k));break
    return np.array(out)
def lufs(f):
    e=subprocess.run(["ffmpeg","-i",str(f),"-af","ebur128=peak=true","-f","null","-"],capture_output=True,text=True).stderr.split("Summary:")[-1]
    g=lambda k:[l.split()[1] for l in e.splitlines() if l.strip().startswith(k)][0]
    return g("I:"),g("Peak:")
if __name__=="__main__":
    res={}
    for f in sys.argv[1:]:
        r=mlx_whisper.transcribe(f,language="hi",word_timestamps=True,path_or_hf_repo="mlx-community/whisper-large-v3-turbo")
        ws=[w for s in r["segments"] for w in s["words"]]; res[f]=ws
        print("==",Path(f).name,f"{len(load(f))/16000:.2f}s","LUFS/peak",*lufs(f))
        print(" ".join(f"{rom(w['word'].strip())}({w['start']:.2f}-{w['end']:.2f})" for w in ws))
        e=subprocess.run(["ffmpeg","-i",f,"-af","silencedetect=n=-38dB:d=0.12","-f","null","-"],capture_output=True,text=True).stderr
        import re
        print("pauses",list(zip([round(float(x),2) for x in re.findall(r"silence_start: ([\d.]+)",e)],[round(float(x),2) for x in re.findall(r"silence_end: ([\d.]+)",e)])))
