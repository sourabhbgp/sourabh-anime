# V3 (2026-10-08): ChatGPT's closing "Perfect nahi chahiye..." removed from the approved v3b take. Cut at 11.00 s, in the clean
# silence after "...aur bachpan wali wahi drawing phir se banao." (speech ends 10.90, under -60 dB from 10.90, -74 to -90 dB
# to 11.21 where "Perfect" starts); 50 ms linear fade 10.95 to 11.00. Writes video-p2/s5/s5-audio-v3-noperfect.wav.
import soundfile as sf, numpy as np
x, sr = sf.read("media/voice/s5/v2/approved/s5-audio-v3b.wav")
k = int(round(11.00 * sr)); f = int(round(0.05 * sr)); y = x[:k].copy()
y[k - f:] *= np.linspace(1, 0, f)[:, None] if y.ndim > 1 else np.linspace(1, 0, f)
sf.write("video-p2/s5/s5-audio-v3-noperfect.wav", y, sr, subtype="PCM_16")
print("cut at 11.00 s, faded 10.95-11.00:", len(y) / sr, "s")
