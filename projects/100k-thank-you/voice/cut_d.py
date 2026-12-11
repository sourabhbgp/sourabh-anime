"""Line 1 with the new words (takes d1 to d3): same trim, tempo, level as cut_b.py. argv: take, out wav."""
import subprocess, sys
src,out=sys.argv[1:3]; a,b={"d1":(0.0,2.62),"d2":(0.0,2.74),"d3":(0.0,2.75)}[src]; d=b-a
t=out+".t.wav"
run=lambda *x:subprocess.run(["ffmpeg","-v","error","-y",*x],check=True)
run("-i",f"media/voice/takes/take-{src}.mp3","-af",f"atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={d-.04:.3f}:d=0.04,atempo=0.92","-ac","1","-ar","48000",t)
e=subprocess.run(["ffmpeg","-i",t,"-af","ebur128","-f","null","-"],capture_output=True,text=True).stderr.split("Summary:")[-1]
g=-20-float([l.split()[1] for l in e.splitlines() if l.strip().startswith("I:")][0])
run("-i",t,"-af",f"volume={g:.2f}dB,alimiter=limit=0.794:attack=2:release=40:level=false","-c:a","pcm_s24le",out); print(src,f"gain {g:+.1f}")
import os; os.remove(t)
