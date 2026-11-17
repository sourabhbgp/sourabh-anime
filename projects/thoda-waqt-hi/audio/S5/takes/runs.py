"""Speech runs in each take (>= gap s of quiet), each run's Whisper text compared with the expected lines (similarity
only; no Devanagari printed). Usage: ../../../../../.venv-voice/bin/python runs.py gap file..."""
import sys, subprocess, difflib, json, numpy as np, mlx_whisper
SR = 16000
EXP = {"him": ["और सुना तेरा क्या चल रहा है", "अच्छा"],
       "reply": ["अरे कुछ खास नहीं यार नया काम पकड़ा है दिन भर भाग-दौड़", "पर सुन ना पहले ही दिन बॉस की कुर्सी पे बैठ गया",
                 "वो बोला भाई एक चाय ला दे", "अच्छा"]}
def load(p):
    return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout,np.float32).copy()
gap = float(sys.argv[1]); res = {}
for p in sys.argv[2:]:
    x = load(p); f = 160
    e = 20*np.log10(np.sqrt(np.mean(x[:len(x)//f*f].reshape(-1,f)**2,1))+1e-9)
    act = e > e.max()-38
    segs, cur, q = [], None, 0
    for i, a in enumerate(act):
        if a:
            if cur is None: cur = i
            q = 0; end = i
        elif cur is not None:
            q += 1
            if q >= gap*100: segs.append((cur*0.01, (end+1)*0.01)); cur = None; q = 0
    if cur is not None: segs.append((cur*0.01, (end+1)*0.01))
    out = []
    for a, b in segs:
        y = x[max(0,int((a-0.05)*SR)):int((b+0.1)*SR)]
        t = mlx_whisper.transcribe(y, language="hi", path_or_hf_repo="mlx-community/whisper-large-v3-turbo")["text"].strip()
        key = p.split("-")[0]
        sims = [round(difflib.SequenceMatcher(None, t.replace("।","").replace(",","").replace("?",""), s).ratio(),2) for s in EXP.get(key, [])]
        out.append({"a": round(a,2), "b": round(b,2), "text": t, "sims": sims})
        print(p, f"{a:5.2f}-{b:5.2f}", "sims", sims, "chars", len(t))
    res[p] = out
json.dump(res, open(f"runs-{sys.argv[2].split('-')[0]}.json","w"), ensure_ascii=False, indent=1)
