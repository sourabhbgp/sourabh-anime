"""Cut Mother's line out of each take (before the guard line), check words with Whisper, measure pitch and clarity."""
import subprocess, numpy as np, json
from pathlib import Path
SR = 48000
def load(p):
    return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",str(p),"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout,np.float32).copy()
def write(p, x):
    subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","1","-i","-","-c:a","pcm_s24le",str(p)],input=x.astype(np.float32).tobytes(),check=True)
import mlx_whisper
def pitch(y):
    fs=[]
    for i in range(0,len(y)-2048,480):
        w=y[i:i+2048]*np.hanning(2048)
        if np.sqrt(np.mean(w**2))<0.01: continue
        ac=np.correlate(w,w,'full')[2047:]
        lo,hi=int(SR/400),int(SR/120)
        j=lo+np.argmax(ac[lo:hi])
        if ac[j]>0.45*ac[0]: fs.append(SR/j)
    return np.array(fs)
out = {}
for k in "ABCD":
    x = load(f"take{k}.mp3")
    f = 480; e = 20*np.log10(np.sqrt(np.mean(x[:len(x)//f*f].reshape(-1,f)**2,1))+1e-9)
    act = e > e.max()-40
    # runs of speech separated by >= 250 ms quiet
    segs, cur, q = [], None, 0
    for i, a in enumerate(act):
        if a:
            if cur is None: cur = i
            q = 0; end = i
        elif cur is not None:
            q += 1
            if q >= 25: segs.append((cur, end)); cur = None; q = 0
    if cur is not None: segs.append((cur, end))
    # her line = everything before the last run (the guard)
    s0, s1 = segs[0][0], segs[-2][1] if len(segs) > 1 else segs[0][1]
    a, b = max(0, s0*f - int(0.12*SR)), min(len(x), (s1+1)*f + int(0.25*SR))
    y = x[a:b].copy()
    n1, n2 = int(0.01*SR), int(0.08*SR)
    y[:n1] *= np.linspace(0,1,n1); y[-n2:] *= np.linspace(1,0,n2)
    write(f"mummy-{k}.wav", y)
    tr = mlx_whisper.transcribe(f"mummy-{k}.wav", language="hi", path_or_hf_repo="mlx-community/whisper-large-v3-turbo")["text"]
    f0 = pitch(y)
    # clarity proxy: 1-4 kHz energy share
    S = np.abs(np.fft.rfft(y)); fr = np.fft.rfftfreq(len(y), 1/SR)
    pres = float(np.sum(S[(fr>1000)&(fr<4000)]**2)/np.sum(S[(fr>80)]**2))
    out[k] = {"len": round(len(y)/SR,2), "runs": len(segs), "whisper": tr, "f0_med": round(float(np.median(f0)),1) if len(f0) else None,
              "f0_range": [round(float(np.percentile(f0,10)),1), round(float(np.percentile(f0,90)),1)] if len(f0) else None, "presence_1_4k": round(pres,3)}
    print(k, json.dumps(out[k], ensure_ascii=False))
Path("takes.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
