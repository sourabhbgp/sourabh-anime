"""Is there real voice in a wordless take? run.sh voiced.py P|M file[:a:b] ...  voiced share counts only frames with pitch AND harmonicity over 5 dB"""
import sys, subprocess, numpy as np, parselmouth
lo, hi = {"P": (75, 500), "M": (130, 700)}[sys.argv[1]]
for q in sys.argv[2:]:
    p, *r = q.split(":"); x = np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","1","-ar","48000","-f","f32le","-"],capture_output=True).stdout, np.float32).astype(float); L = len(x)/48000
    if r: x = x[int(float(r[0])*48000):int(float(r[1])*48000)]
    s = parselmouth.Sound(x, 48000); pt = s.to_pitch_ac(time_step=.01, pitch_floor=lo, pitch_ceiling=hi); t, f = pt.xs(), pt.selected_array["frequency"]; H = s.to_harmonicity_cc(.01, lo); h = np.array([H.get_value(a) for a in t]); h = np.nan_to_num(h, nan=-200)
    e = np.array([20*np.log10(np.sqrt((x[int(a*48000)-240:int(a*48000)+240]**2).mean())+1e-9) for a in t]); act = e > e.max()-30; v = act & (f > 0) & (h > 5)
    line = " ".join(f"{a:.1f}:{(('%.0f' % np.median(f[(t>=a)&(t<a+.2)&v])) if (v[(t>=a)&(t<a+.2)]).sum()>4 else ('~' if act[(t>=a)&(t<a+.2)].any() else '.'))}/{e[(t>=a)&(t<a+.2)].max():.0f}" for a in np.arange(0, t[-1]-.1, .2))
    print(f"== {p.split('/')[-1]} file {L:.2f} s | sound {act.sum()/100:.1f} s, with voice {v.sum()/100:.1f} s ({v.sum()/max(1,act.sum()):.2f}) f0 {np.median(f[v]) if v.any() else 0:.0f} ({np.percentile(f[v],10) if v.any() else 0:.0f}-{np.percentile(f[v],90) if v.any() else 0:.0f})\n   {line}")
