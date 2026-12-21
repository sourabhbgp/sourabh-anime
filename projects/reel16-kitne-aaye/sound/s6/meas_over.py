"""The eight papa-over takes: phrases, silences, pitch path of each phrase, level. run.sh meas_over.py"""
import subprocess, sys, numpy as np, parselmouth
def show(n, p, a=0, b=99):
    x = np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","1","-ar","48000","-f","f32le","-"],capture_output=True).stdout,np.float32).astype(float)[int(a*48000):int(b*48000)]
    h=480; e=20*np.log10(np.sqrt((x[:len(x)//h*h].reshape(-1,h)**2).mean(1))+1e-9); on=np.flatnonzero(e>e.max()-32); G=np.split(on,np.flatnonzero(np.diff(on)>9)+1)
    pt=parselmouth.Sound(x,48000).to_pitch_ac(time_step=.01,pitch_floor=75,pitch_ceiling=400); f=pt.selected_array["frequency"]; t=pt.xs(); v=f[f>0]
    print(f"{n:12s} f0 med {np.median(v):.0f} p10-90 {np.percentile(v,10):.0f}-{np.percentile(v,90):.0f}  end {on[-1]/100+.01+a:.2f}  loud p95-p30 {np.percentile(e[on],95)-np.percentile(e[on],30):.1f}")
    for g in G:
        if len(g)<4: continue
        s,q=g[0]/100,g[-1]/100+.01; k=(t>=s)&(t<q)&(f>0); ff=f[k]; m=max(1,int(np.ceil(len(ff)/8))); print(f"    {s+a:5.2f}-{q+a:5.2f} ({q-s:.2f}) {e[g].max():4.0f} dB  "+" ".join("%.0f"%np.median(ff[i:i+m]) for i in range(0,len(ff),m)))
if __name__=="__main__":
    show("subah-2 now","takes/papa-subah-2.mp3"); show("exam-5","takes/papa-exam-5.mp3",3.7,6.4)
    for i in range(1,9): show(f"over-{i}",f"takes/papa-over-{i}.mp3")
