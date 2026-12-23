"""Whisper every take word by word (whole take, and each line on its own). Devanagari goes to voice/heard-*.json; the terminal gets romanized-safe output.
usage: check_takes.py <take>..."""
import sys,json,re,subprocess,unicodedata,difflib
from pathlib import Path
sys.path.insert(0,"scripts")
from split_take import silences,bare
import mlx_whisper
A=Path(__file__).parent
lines=[re.sub(r"\[[^\]]*\] ?","",l) for l in (A/"script-hi.txt").read_text().splitlines() if l.startswith("[")]
M="mlx-community/whisper-large-v3-turbo"
def ro(t): # crude devanagari to latin for the terminal
    o=[]
    for c in t:
        n=unicodedata.name(c,"")
        if "DEVANAGARI" in n:
            k=n.split()[-1].lower()
            o.append({"virama":"","nukta":"","candrabindu":"n","anusvara":"n","danda":"."}.get(k,k if "VOWEL" in n else k.rstrip("a") or "a"))
        else:o.append(c)
    return "".join(o)
for p in map(Path,sys.argv[1:]):
    tr=mlx_whisper.transcribe(str(p),language="hi",word_timestamps=True,path_or_hf_repo=M)
    w=[{"w":x["word"].strip(),"s":round(float(x["start"]),2),"e":round(float(x["end"]),2),"p":round(float(x["probability"]),2)} for s in tr["segments"] for x in s["words"]]
    sil=[(round(a,2),round(b,2)) for a,b in silences(p,.15)]
    json.dump({"words":w,"silences":sil},open(A/"voice"/f"heard-{p.stem}.json","w"),ensure_ascii=False,indent=1)
    r=difflib.SequenceMatcher(None,bare("".join(lines)),bare("".join(x["w"] for x in w))).ratio()
    print("==",p.name,"match",round(r,2)); print(" | ".join(f"{ro(x['w'])} {x['s']}-{x['e']} p{x['p']}" for x in w)); print("sil",sil)
