"""word-level contour: cont.py who file[:from:to] ...  every 40 ms pitch/level, words from <file>.words.json"""
import sys, json, subprocess, numpy as np, parselmouth
lo, hi = {"P": (75, 330), "M": (130, 420), "C": (160, 520)}[sys.argv[1]]
for a in sys.argv[2:]:
    p, *r = a.split(":"); x = np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","1","-ar","48000","-f","f32le","-"],capture_output=True).stdout, np.float32).astype(float)
    f0, f1 = (float(r[0]), float(r[1])) if r else (0, len(x)/48000); pt = parselmouth.Sound(x, 48000).to_pitch_ac(time_step=.01, pitch_floor=lo, pitch_ceiling=hi); t, f = pt.xs(), pt.selected_array["frequency"]; print("==", p.split("/")[-1]); o = ""
    for q in np.arange(f0, f1 - .04, .05):
        y = x[int(q*48000):int((q+.05)*48000)]; l = 20*np.log10(np.sqrt((y**2).mean())+1e-9); j = f[(t >= q) & (t < q+.05) & (f > 0)]
        if l > -52: o += f"{q:.2f}:{np.median(j):.0f}/{l:.0f} " if len(j) else f"{q:.2f}:-/{l:.0f} "
    print("  ", o)
