"""Garbage version: Mummy's two new lines -> lines/02c, 04c (same level as cut_pick.py), pick-joined-c.wav = 01b, 02c, 03, 04c."""
import subprocess
L="media/voice/lines/"; run=lambda *x:subprocess.run(["ffmpeg","-v","error","-y",*x],check=True)
for n,(t,a,b) in {"02c-mummy-hero":("c3",2.50,6.92),"04c-mummy-kachra":("c1",12.06,14.70)}.items():
    d=b-a; fx=f"atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={d-.04:.3f}:d=0.04"; src=f"media/voice/takes/take-{t}.mp3"
    e=subprocess.run(["ffmpeg","-i",src,"-af",fx+",ebur128","-f","null","-"],capture_output=True,text=True).stderr.split("Summary:")[-1]
    g=-20-float([l.split()[1] for l in e.splitlines() if l.strip().startswith("I:")][0])
    run("-i",src,"-af",fx+f",volume={g:.2f}dB,alimiter=limit=0.794:attack=2:release=40:level=false","-ac","1","-ar","48000","-c:a","pcm_s24le",L+n+".wav"); print(n,t,f"{g:+.1f}")
run(*sum((["-i",L+f+".wav"] for f in ("01b-sourabh-followers","02c-mummy-hero","03-sourabh-thank-you","04c-mummy-kachra")),[]),"-filter_complex","[0]apad=pad_dur=0.2[a];[1]apad=pad_dur=0.2[b];[2]apad=pad_dur=0.2[c];[a][b][c][3]concat=n=4:v=0:a=1","-c:a","pcm_s24le","media/voice/pick-joined-c.wav")
