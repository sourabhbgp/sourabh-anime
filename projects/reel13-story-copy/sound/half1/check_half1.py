"""Measurements for media/half1 (run after build_half1.py, from the repo root). Writes media/half1/checks.json.
Music: K-weighted level in 1 s windows (hop 0.1 s) against its running level (median of a centred 10 s window);
the same for the old music (the approved stems as joined in the S1S2S3 preview) for the before/after table."""
import json, subprocess
from pathlib import Path
import numpy as np, soundfile as sf
from scipy.signal import lfilter, butter, sosfilt
from scipy.ndimage import median_filter

P = Path("projects/reel13-story-copy"); M = P / "media"; H = M / "half1"; SR = 48000


def rd(f): return sf.read(f, always_2d=True)[0]


def kw(x):
    b1, a1 = [1.53512485958697, -2.69169618940638, 1.19839281085285], [1.0, -1.69065929318241, 0.73248077421585]
    b2, a2 = [1.0, -2.0, 1.0], [1.0, -1.99004745483398, 0.99007225036621]
    return lfilter(b2, a2, lfilter(b1, a1, x, axis=0), axis=0)


def lufs(x):
    y = kw(x); blk, hop = int(0.4 * SR), int(0.1 * SR)
    ms = np.array([(y[i:i + blk] ** 2).mean(0).sum() for i in range(0, max(1, len(y) - blk + 1), hop)])
    l = -0.691 + 10 * np.log10(ms + 1e-12); ms = ms[l > -70]
    rel = -0.691 + 10 * np.log10(ms.mean()) - 10
    return float(-0.691 + 10 * np.log10(ms[(-0.691 + 10 * np.log10(ms)) > rel].mean()))


def short(x, win=1.0, hop=0.1):
    p = (kw(x) ** 2).sum(1); w = int(win * SR); c = np.convolve(p, np.ones(w) / w, "valid")[::int(hop * SR)]
    t = np.arange(len(c)) * hop + win / 2
    return t, -0.691 + 10 * np.log10(c + 1e-15)


def deficit(x, skip_to):
    t, l = short(x); run = median_filter(l, size=101, mode="nearest")      # 10 s centred
    d = run - l; d[t < skip_to] = 0
    i = int(np.argmax(d))
    over = [round(float(tt), 1) for tt, dd in zip(t, d) if dd > 10]
    # group the times over 10 dB into stretches
    spans = []
    for tt in over:
        if spans and tt - spans[-1][1] <= 0.15: spans[-1][1] = tt
        else: spans.append([tt, tt])
    return dict(max_db_under_running=round(float(d[i]), 1), at_s=round(float(t[i]), 1),
                level_there=round(float(l[i]), 1), running_there=round(float(run[i]), 1),
                spans_over_10db=spans), t, l, run


new = rd(H / "stems/HALF1-music.wav")
old = np.concatenate([rd(M / "s1/stems/S1-music.wav")[:28 * SR], rd(M / "s2/stems/T-music.wav")[:SR],
                      rd(M / "s2/stems/S2-music.wav")[:int(26.5 * SR)], rd(M / "s3/stems/S3-music.wav")])
dn, tn, ln, rn = deficit(new, 3.2); do, to, lo, ro = deficit(old, 3.2)
per_second = [dict(t=round(float(tt), 1), new_db=round(float(a), 1), new_running=round(float(r), 1))
              for tt, a, r in zip(tn, ln, rn) if abs(tt * 2 - round(tt * 2)) < 1e-6]
per_second_old = [dict(t=round(float(tt), 1), old_db=round(float(a), 1)) for tt, a in zip(to, lo) if abs(tt * 2 - round(tt * 2)) < 1e-6]

# the drawn envelope (what the music would do on a steady track): its own dips under its running level
cues = json.load(open(H / "cues.json")); env = cues["music"]["envelope_new_db_vs_speech_half_time"]
te = np.arange(0, cues["duration"], 0.1); de = np.interp(te, [a for a, b in env], [b for a, b in env])
re = median_filter(de, size=101, mode="nearest"); dd = np.where(te > 3.2, re - de, 0)
env_def = dict(max_db_under_running=round(float(dd.max()), 1), at_s=round(float(te[int(dd.argmax())]), 1),
               min_db_vs_speech_after_hook=round(float(de[te > 3.2].min()), 1))

# speech per scene
voice = rd(H / "stems/HALF1-voice.wav")
sp = {k: round(lufs(voice[int(a * SR):int(b * SR)]), 2) for k, (a, b) in
      dict(S1=(0, 28), S2=(29, 55.5), S3=(55.5, 81.0)).items()}   # fix 2: Scene 3 is 25.5 s

# joins: largest sample step within 10 ms of each join vs the median of 20 ms window maxima over +-1 s
mix = rd(H / "HALF1-mix.wav")


def join(t):
    j = int(t * SR); ms = int(0.01 * SR)
    loc = float(np.abs(np.diff(mix[j - ms:j + ms], axis=0)).max())
    wins = [np.abs(np.diff(mix[j - SR + i:j - SR + i + 960], axis=0)).max() for i in range(0, 2 * SR, 960)]
    return dict(step_within_10ms=round(loc, 4), median_20ms_max_step=round(float(np.median(wins)), 4),
                p90=round(float(np.percentile(wins, 90)), 4))


joins = {f"{t}": join(t) for t in [28.0, 29.0, 55.2, 55.5]}

# music over the beds, 300 Hz to 4 kHz, 1 s windows (where the music must be heard: everywhere after 3.2 s)
amb = rd(H / "stems/HALF1-amb.wav")
sos = butter(4, [300, 4000], "bandpass", fs=SR, output="sos")


def band_db(x):
    b = sosfilt(sos, x.mean(1)); w = SR; return 10 * np.log10(np.convolve(b ** 2, np.ones(w) / w, "valid")[::SR // 10] + 1e-15)


mo = band_db(new) - band_db(amb); tb = np.arange(len(mo)) * 0.1 + 0.5
under = [(round(float(a), 1), round(float(v), 1)) for a, v in zip(tb, mo) if a > 3.2 and v < 0]


def ebu(f):
    r = subprocess.run(["ffmpeg", "-nostats", "-i", str(f), "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True).stderr.split("Summary:")[-1]
    g = lambda key: float(r.split(key)[1].split()[0])
    return dict(I=g("I:"), LRA=g("LRA:"), true_peak=g("Peak:"))


st_t, st_l = short(mix, 3.0, 0.1)
out = dict(music_new=dn, music_old=do, music_envelope_new=env_def, speech_lufs_per_scene=sp, joins=joins,
           music_minus_beds_300_4k_negative=under, half_mix=ebu(H / "HALF1-mix.wav"), s3_mix=ebu(H / "S3-mix.wav"),
           max_short_term_3s=round(float(st_l.max()), 1), music_per_half_second=per_second, music_old_per_half_second=per_second_old)
json.dump(out, open(H / "checks.json", "w"), indent=1)
for k in ["music_new", "music_old", "music_envelope_new", "speech_lufs_per_scene", "joins", "half_mix", "s3_mix", "max_short_term_3s"]:
    print(k, out[k])
print("music under beds (300-4k):", under[:40], len(under))
