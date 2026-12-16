"""Per phrase (split at silences > 0.22 s): times, pitch median and p10..p90, F3, loudness, clipping. <py with parselmouth> measure.py <files>"""
import sys, subprocess, numpy as np, parselmouth
for p in sys.argv[1:]:
    x = np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","1","-ar","44100","-f","f32le","-"],capture_output=True).stdout,np.float32).astype(float); sr=44100
    h=441; n=len(x)//h; db=20*np.log10(np.sqrt((x[:n*h].reshape(n,h)**2).mean(1))+1e-9); act=db>max(db.max()-38,-60)
    seg=[]; i=0
    while i<n:
        if act[i]:
            j=i
            while j<n and act[i:j+1][-22:].any(): j+=1
            e=max(k for k in range(i,min(j+1,n)) if act[k])+1
            if e-i>5: seg.append((i,e))
            i=j
        i+=1
    s=parselmouth.Sound(x,sr); pt=s.to_pitch_ac(time_step=.01,pitch_floor=75,pitch_ceiling=600); f=pt.selected_array['frequency']; t=pt.xs(); fm=s.to_formant_burg(.01,5,5500)
    print(p.split('/')[-1], f"len {len(x)/sr:.2f} peak {20*np.log10(abs(x).max()):.1f} dBFS clipped {int((abs(x)>.999).sum())}")
    for a,b in seg:
        m=(t>=a/100)&(t<b/100)&(f>0); v=f[m]
        if len(v)<4: print(f"   {a/100:.2f}-{b/100:.2f} unvoiced"); continue
        F3=np.nanmedian([fm.get_value_at_time(3,q) for q in t[m]])
        print(f"   {a/100:.2f}-{b/100:.2f} f0 {np.median(v):.0f} ({np.percentile(v,10):.0f}-{np.percentile(v,90):.0f}) F3 {F3:.0f} rms {20*np.log10(np.sqrt((x[a*h:b*h]**2).mean())):.1f} voiced {m.sum()/max(1,(b-a)):.2f}")
