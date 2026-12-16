"""Round 3: pitch and level track per word, from takes/<take>.mp3.words.json. contour.py take[:from_s] ... ; end slope = last 0.25 s voiced, semitones/s"""
import sys, json, subprocess, numpy as np, parselmouth
for a in sys.argv[1:]:
    n, _, f0 = a.partition(":"); f0 = float(f0 or 0); p = f"takes/{n}.mp3"
    x = np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","1","-ar","44100","-f","f32le","-"],capture_output=True).stdout,np.float32).astype(float); sr = 44100
    pt = parselmouth.Sound(x, sr).to_pitch_ac(time_step=.01, pitch_floor=75, pitch_ceiling=500); t = pt.xs(); f = pt.selected_array["frequency"]
    h = 441; m = len(x) // h; e = 20*np.log10(np.sqrt((x[:m*h].reshape(m,h)**2).mean(1))+1e-9)
    k = (t >= f0) & (f > 0); T, F = t[k], f[k]; on = np.where(e[int(f0*100):] > max(e[int(f0*100):].max()-35, -60))[0]/100+f0
    print(f"== {n} file {len(x)/sr:.2f} s, sound {on[0]:.2f} to {on[-1]:.2f}, median {np.median(F):.0f} Hz, peak {20*np.log10(abs(x).max()):.1f}")
    W = [w for w in json.load(open(p + ".words.json")) if w[1] >= f0 - .05]; print("   heard:", " ".join(w[0] for w in W))
    line = ""                                    # every 60 ms: pitch/level
    for q in np.arange(on[0], on[-1] + .03, .06):
        j = (T >= q) & (T < q + .06); lv = e[int(q*100):int(q*100)+6].max(); line += f"{q:.2f}:{np.median(F[j]):.0f}/{lv:.0f} " if j.any() else f"{q:.2f}:--/{lv:.0f} "
    print("   " + line); z = T > T[-1] - .25
    print(f"   end slope {np.polyfit(T[z], 12*np.log2(F[z]/100), 1)[0]:+.1f} st/s, last 0.25 s {np.median(F[z]):.0f} Hz")
