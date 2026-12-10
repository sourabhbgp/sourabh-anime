"""Line 1 redo (take b9, or argv 1): same trim, tempo, level as cut_pick.py -> lines/01b, pick-joined-b.wav. Touches nothing else."""
import subprocess, sys
src=sys.argv[1] if len(sys.argv)>1 else "b9"; a,b={"b9":(0.15,2.78),"b8":(0.08,2.62)}[src]; d=b-a
out="media/voice/lines/01b-sourabh-followers.wav" if src=="b9" else f"/tmp/claude-501/s/408676939672/scratchpad/01{src}.wav"
t="/tmp/claude-501/s/408676939672/scratchpad/t.wav"
run=lambda *x:subprocess.run(["ffmpeg","-v","error","-y",*x],check=True)
run("-i",f"media/voice/takes/take-{src}.mp3","-af",f"atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={d-.04:.3f}:d=0.04,atempo=0.92","-ac","1","-ar","48000",t)
e=subprocess.run(["ffmpeg","-i",t,"-af","ebur128","-f","null","-"],capture_output=True,text=True).stderr.split("Summary:")[-1]
g=-20-float([l.split()[1] for l in e.splitlines() if l.strip().startswith("I:")][0])
run("-i",t,"-af",f"volume={g:.2f}dB,alimiter=limit=0.794:attack=2:release=40:level=false","-c:a","pcm_s24le",out); print(src,f"gain {g:+.1f}")
if src=="b9":
    L="media/voice/lines/"
    run("-i",out,"-i",L+"02-mummy-drama.wav","-i",L+"03-sourabh-thank-you.wav","-i",L+"04-mummy-pyaaz-kaat.wav","-filter_complex","[0]apad=pad_dur=0.2[a];[1]apad=pad_dur=0.2[b];[2]apad=pad_dur=0.2[c];[a][b][c][3]concat=n=4:v=0:a=1","-c:a","pcm_s24le","media/voice/pick-joined-b.wav")
