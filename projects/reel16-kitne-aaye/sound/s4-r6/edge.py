"""Fine track (10 ms) level, pitch, F1 F2 to find where "main" ends. edge.py take from to"""
import sys; from meas import *
n, a, b = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]); x = load(f"takes/{n}.mp3", a, b); S = parselmouth.Sound(x, SR); p = S.to_pitch_ac(time_step=.01, pitch_floor=75, pitch_ceiling=500); f = S.to_formant_burg(.01, 5, 5000, .025); I = S.to_intensity(120, .005)
print(n); print("\n".join("%.2f  %.0f dB  f0 %.0f  F1 %.0f F2 %.0f F3 %.0f" % (a+t, I.get_value(t) or 0, p.get_value_at_time(t), f.get_value_at_time(1, t), f.get_value_at_time(2, t), f.get_value_at_time(3, t)) for t in np.arange(.03, b-a-.03, .02)))
