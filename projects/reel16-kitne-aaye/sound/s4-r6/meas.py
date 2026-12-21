"""Length, pauses, pitch, level, voicing of every take beside the old line; and the word "entrance". run: bash ../s6/run.sh meas.py [w3 ...]"""
import sys, json, subprocess, numpy as np, parselmouth, pyloudnorm as pl
from lines import *
SR = 44100
def load(f, a, b): x = np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout, np.float32).astype(float); return x[int(a*SR):int(b*SR)]
def look(f, a, b):
    x = load(f, a, b); h = 441; m = len(x)//h; e = 20*np.log10(np.sqrt((x[:m*h].reshape(m,h)**2).mean(1))+1e-9); on = np.where(e > e.max()-28)[0]; s, t1 = on[0]/100, (on[-1]+1)/100
    gaps = [(on[i]/100+.01, on[i+1]/100) for i in range(len(on)-1) if on[i+1]-on[i] > 12]; S = parselmouth.Sound(x, SR); p = S.to_pitch_ac(time_step=.01, pitch_floor=75, pitch_ceiling=500); t = p.xs(); F = p.selected_array["frequency"]; k = (t >= s)&(t <= t1)
    v = F[k&(F>0)]; hn = S.to_harmonicity_cc(.01, 75).values[0]; hn = np.median(hn[hn > -100]); T = t[k&(F>0)]; z = T > T[-1]-.25; sl = np.polyfit(T[z], 12*np.log2(v[z]/100), 1)[0]
    y = x[int(s*SR):int(t1*SR)]; L = pl.Meter(SR, block_size=.2).integrated_loudness(y); act = e[int(s*100):int(t1*100)]
    return dict(a=round(a+s, 2), b=round(a+t1, 2), len=round(t1-s, 2), gaps=[(round(a+g, 2), round(a+q, 2)) for g, q in gaps], f0=np.median(v), sp=12*np.log2(np.percentile(v, 90)/np.percentile(v, 10)), sl=sl, last=np.median(v[z]), voiced=(F[k]>0).mean(), hnr=hn, lufs=L, floor=np.percentile(e, 3)-e.max(), S=S, a0=a)
def entr(r, n):
    w = [q for q in json.load(open(f"takes/{n}.mp3.words.json")) if q[0].startswith("एंट") or "ntranc" in q[0].lower()]
    if not w: return "entrance not found"
    A, B = w[-1][1]-r["a0"], w[-1][2]-r["a0"]; S = r["S"]; I = S.to_intensity(100, .005); fm = S.to_formant_burg(.005, 5, 5000 if n[1] in "236" or n.startswith("w3") else 5500, .025); A = max(A-.05, r["a"]-r["a0"], 0); T = np.arange(A, B+.12, .01)
    P = S.to_pitch_ac(time_step=.01, pitch_floor=75, pitch_ceiling=500); vo = [not np.isnan(P.get_value_at_time(q)) for q in T]
    segs, i = [], 0
    while i < len(T):
        if vo[i]:
            j = i
            while j+1 < len(T) and vo[j+1]: j += 1
            if j-i >= 4: segs.append((T[i], T[j]))
            i = j
        i += 1
    g = lambda s: "F1/F2 %.0f/%.0f %.2fs" % (np.nanmedian([fm.get_value_at_time(1, q) for q in np.linspace(s[0]+.2*(s[1]-s[0]), s[0]+.6*(s[1]-s[0]), 9)]), np.nanmedian([fm.get_value_at_time(2, q) for q in np.linspace(s[0]+.2*(s[1]-s[0]), s[0]+.6*(s[1]-s[0]), 9)]), s[1]-s[0])
    return "entrance: " + " | ".join(f"{r['a0']+s[0]:.2f} {g(s)}" for s in segs)
if __name__ == "__main__":
    for k in sys.argv[1:] or O:
        o = look(*O[k])
        for n in ["OLD"] + TK[k]:
            r = o if n == "OLD" else look(*spec(n))
            print(f"{k} {n:6} {r['a']:.2f}-{r['b']:.2f} len {r['len']:.2f} ({r['len']-o['len']:+.2f}) f0 {r['f0']:.0f} ({12*np.log2(r['f0']/o['f0']):+.1f} st) spread {r['sp']:.1f} end {r['last']:.0f} {r['sl']:+.0f}st/s voiced {r['voiced']:.2f} hnr {r['hnr']:.1f} LUFS {r['lufs']:.1f} floor {r['floor']:.0f} gaps {r['gaps']}")
            if n != "OLD" and k in ("w2", "w3", "w4a", "w6"): print("          ", entr(r, n))
