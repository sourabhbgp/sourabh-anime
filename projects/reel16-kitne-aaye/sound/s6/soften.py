"""Turns the breaths between the words down by 9 dB, words untouched: takes/x.mp3 -> <folder>/x.wav. run.sh soften.py folder P|M:take ..."""
import sys, subprocess, os, numpy as np, soundfile as sf, parselmouth
from scipy.ndimage import binary_dilation, binary_opening, gaussian_filter1d
os.makedirs(sys.argv[1], exist_ok=True)
for q in sys.argv[2:]:
    w, t = q.split(":"); x = np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f"takes/{t}.mp3","-ac","1","-ar","48000","-f","f32le","-"],capture_output=True).stdout, np.float32).astype(float)
    lo, hi = {"P": (75, 500), "M": (130, 700)}[w]; s = parselmouth.Sound(x, 48000); pt = s.to_pitch_ac(time_step=.01, pitch_floor=lo, pitch_ceiling=hi); H = s.to_harmonicity_cc(.01, lo)
    n = len(x)//480; T = (np.arange(n)+.5)/100; f = np.nan_to_num([pt.get_value_at_time(a) or 0 for a in T]); h = np.nan_to_num([H.get_value(a) for a in T], nan=-200); e = np.array([20*np.log10(np.sqrt((x[i*480:(i+1)*480]**2).mean())+1e-9) for i in range(n)])
    v = binary_opening((f > 0) & (h > 4) & (e > e.max()-28), iterations=2); keep = binary_dilation(v, iterations=13); g = gaussian_filter1d(np.where(keep, 0., -9.), 3)
    sf.write(f"{sys.argv[1]}/{t}.wav", x*10**(np.interp(np.arange(len(x))/48000, T, g)/20), 48000, subtype="PCM_24"); print(t, "softened %.1f of %.1f s" % ((~keep).sum()/100, n/100))
