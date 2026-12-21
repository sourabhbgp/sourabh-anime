"""Bursts in a take: start, end, peak dB, median pitch. events.py file ..."""
import sys,subprocess,numpy as np,parselmouth
for p in sys.argv[1:]:
    x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","1","-ar","48000","-f","f32le","-"],capture_output=True).stdout,np.float32).astype(float)
    h=480;n=len(x)//h;e=20*np.log10(np.sqrt((x[:n*h].reshape(n,h)**2).mean(1))+1e-6);on=e>-40
    pt=parselmouth.Sound(x,48000).to_pitch_ac(time_step=.01,pitch_floor=75,pitch_ceiling=700);t=pt.xs();f=pt.selected_array['frequency'];i=0;o=[]
    while i<n:
        if on[i]:
            j=i
            while j<n and on[j:j+3].any(): j+=1
            if j-i>2:
                v=f[(t>=i/100)&(t<j/100)&(f>0)];o.append(f"{i/100:.2f}-{j/100:.2f}({e[i:j].max():.0f},{np.median(v) if len(v) else 0:.0f})")
            i=j
        i+=1
    print(p.split('/')[-1],f"{len(x)/48000:.2f}s"," ".join(o))
