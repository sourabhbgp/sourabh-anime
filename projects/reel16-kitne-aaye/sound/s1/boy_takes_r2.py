"""The boy's last line, the takes not used, same level and room as the mix: boy-last-r2-*.wav. Run from sound/s1."""
import re
src = open("mix_s1_r2.py").read(); exec(src[:src.index("# ---- voices")])
hk = sf.read(H + "stems/C-voice.wav")[0]; HV = pl.Meter(SR, block_size=.2).integrated_loudness(hk[:4 * SR])
for out, f, a, b in (("new-2", "r2-beta-2.mp3", .12, 2.85), ("new-3", "r2-beta-3.mp3", .12, 2.78), ("old-3", "beta-3.mp3", 2.42, 4.86), ("old-1", "beta-1.mp3", 2.06, 4.30)):
    y = pan(room(say(f, [(a, b, 4.2)], -1), -19), .08)[:int(3.6 * SR)]; y *= db(HV - 1 - lufs(y)); p = np.abs(y).max(); y *= min(1, db(-1.9) / p); sf.write(f"boy-last-r2-{out}.wav", y, SR, subtype="PCM_24"); print(out, round(lufs(y), 1))
