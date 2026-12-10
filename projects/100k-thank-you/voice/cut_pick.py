"""Pick = take i. One wav per line in media/voice/lines/: trim, tighten Mummy's beat after 'pyaaz', house tempo, -20 LUFS, quiet edges."""
import subprocess
from pathlib import Path
T="media/voice/takes/take-i.mp3"; O=Path("media/voice/lines"); R="48000"
# id: (pieces of the take, tempo)
L={"01-sourabh-followers":([(0.10,3.36)],0.92),
   "02-mummy-drama":([(3.60,4.90),(5.04,6.97)],1.0),
   "03-sourabh-thank-you":([(7.10,11.90)],0.95),
   "04-mummy-pyaaz-kaat":([(12.04,14.52),(14.64,15.40)],1.0)}
def lufs(f):
    e=subprocess.run(["ffmpeg","-i",str(f),"-af","ebur128","-f","null","-"],capture_output=True,text=True).stderr.split("Summary:")[-1]
    return float([l.split()[1] for l in e.splitlines() if l.strip().startswith("I:")][0])
for n,(ps,tp) in L.items():
    f=";".join(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS[p{i}]" for i,(a,b) in enumerate(ps))
    d=sum(b-a for a,b in ps)-(0.02*(len(ps)-1))
    j="[p0]anull[j]" if len(ps)==1 else "[p0][p1]acrossfade=d=0.02:c1=tri:c2=tri[j]"
    f+=f";{j};[j]afade=t=in:d=0.02,afade=t=out:st={d-0.04:.3f}:d=0.04,atempo={tp}[o]"
    tmp=O/"_t.wav"; subprocess.run(["ffmpeg","-v","error","-y","-i",T,"-filter_complex",f,"-map","[o]","-ac","1","-ar",R,str(tmp)],check=True)
    g=-20-lufs(tmp); subprocess.run(["ffmpeg","-v","error","-y","-i",str(tmp),"-af",f"volume={g:.2f}dB,alimiter=limit=0.794:attack=2:release=40:level=false","-c:a","pcm_s24le",str(O/f"{n}.wav")],check=True); tmp.unlink()
    print(n,f"gain {g:+.1f}")
