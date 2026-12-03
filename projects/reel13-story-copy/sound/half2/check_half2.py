"""Measurements for media/half2 and the full-reel check join media/full (run after build_half2.py, from the repo root).
Writes media/half2/checks.json. Method as check_half1.py: music K-weighted level in 1 s windows (hop 0.1 s) against its
running level (median of a centred 10 s window), measured on the whole reel's music (HALF1 + HALF2 stems)."""
import json, subprocess, tempfile
from pathlib import Path
import numpy as np, soundfile as sf
from scipy.signal import lfilter, butter, sosfilt
from scipy.ndimage import median_filter

P = Path("projects/reel13-story-copy"); M = P / "media"; H = M / "half2"; F = M / "full"; SR = 48000; T0 = 81.0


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
    return np.arange(len(c)) * hop + win / 2, -0.691 + 10 * np.log10(c + 1e-15)


cues = json.load(open(H / "cues.json"))
h1m, h2m = rd(M / "half1/stems/HALF1-music.wav"), rd(H / "stems/HALF2-music.wav")
mus = np.concatenate([h1m, h2m])
t, l = short(mus); run = median_filter(l, size=101, mode="nearest"); d = run - l
TAIL0 = cues["music"]["tail_fade"][0]
sel = (t > T0 - 2) & (t < T0 + TAIL0)            # the second half up to the end fade
i = np.flatnonzero(sel)[int(np.argmax(d[sel]))]
over = [round(float(tt - T0), 1) for tt, dd, s in zip(t, d, sel) if s and dd > 10]
music_deficit = dict(max_db_under_running=round(float(d[i]), 1), at_half2_s=round(float(t[i] - T0), 1),
                     level=round(float(l[i]), 1), running=round(float(run[i]), 1), times_over_10db_half2=over)
per_half_second = [dict(t=round(float(tt - T0), 1), db=round(float(a), 1), running=round(float(r), 1))
                   for tt, a, r in zip(t, l, run) if tt >= T0 - 1 and abs(tt * 2 - round(tt * 2)) < 1e-6]
# the drawn envelope alone, continued from the first half's
e1 = json.load(open(M / "half1/cues.json"))["music"]["envelope_new_db_vs_speech_half_time"]
e2 = [(a + T0, b) for a, b in cues["music"]["envelope_db_vs_speech_half2_time"]]
ee = sorted(dict([tuple(p) for p in e1] + e2).items())
te = np.arange(0, T0 + TAIL0, 0.1); de = np.interp(te, [a for a, b in ee], [b for a, b in ee])
re = median_filter(de, size=101, mode="nearest"); dd = np.where(te > T0 - 2, re - de, 0)
env_def = dict(max_db_under_running=round(float(dd.max()), 1), at_half2_s=round(float(te[int(dd.argmax())] - T0), 1),
               deepest_db_vs_speech=round(float(de[te > T0].min()), 1),
               deepest_vs_level_entering_half2=round(float(de[te > T0].min() - (-8.5)), 1))

# speech levels: every scene of the reel on the joined voice stems
v = np.concatenate([rd(M / "half1/stems/HALF1-voice.wav"), rd(H / "stems/HALF2-voice.wav")])
sp = {k: round(lufs(v[int(a * SR):int(b * SR)]), 2) for k, (a, b) in
      dict(S1=(0, 28), S2=(29, 55.5), S3=(55.5, 81), S4=(81, 102.43), S6=(111.5, 129.5)).items()}
lines = {c["id"]: round(lufs(v[int((T0 + c["words"][0] - 0.05) * SR):int((T0 + c["words"][1] + 0.1) * SR)]), 2)
         for c in cues["cues"] if c["stem"] == "voice" and "words" in c}

full = rd(F / "FULL-mix.wav"); h1 = rd(M / "half1/HALF1-mix.wav"); h2 = rd(H / "HALF2-mix.wav")


def step(x, tt):
    j = int(tt * SR); ms = int(0.01 * SR)
    loc = float(np.abs(np.diff(x[j - ms:j + ms], axis=0)).max())
    wins = [np.abs(np.diff(x[j - SR + k:j - SR + k + 960], axis=0)).max() for k in range(0, 2 * SR, 960)]
    return dict(step_within_10ms=round(loc, 4), median_20ms_max_step=round(float(np.median(wins)), 4),
                p90=round(float(np.percentile(wins, 90)), 4))


joins = {f"{tt}": step(full, tt) for tt in [T0, T0 + 0.35, T0 + 21.43, T0 + 30.5]}


def mom(x, a, b):     # momentary (0.4 s) K-weighted level of a stretch
    return round(-0.691 + 10 * np.log10((kw(x[int(a * SR):int(b * SR)]) ** 2).sum(1).mean() + 1e-15), 1)


across = dict(mix=[mom(full, T0 - 0.4, T0), mom(full, T0, T0 + 0.4)],
              music=[mom(mus, T0 - 0.4, T0), mom(mus, T0, T0 + 0.4)],
              amb=[mom(np.concatenate([rd(M / "half1/stems/HALF1-amb.wav"), rd(H / "stems/HALF2-amb.wav")]), T0 - 0.4, T0),
                   mom(np.concatenate([rd(M / "half1/stems/HALF1-amb.wav"), rd(H / "stems/HALF2-amb.wav")]), T0, T0 + 0.4)])
first80 = full[:int((T0 - 0.2) * SR)] - h1[:int((T0 - 0.2) * SR)]
full_vs_half1 = round(float(20 * np.log10(np.sqrt((first80 ** 2).mean()) / np.sqrt((h1 ** 2).mean()))), 1)

# music over the beds, 300 Hz to 4 kHz, 1 s windows (half 2, up to the tail fade)
amb2 = rd(H / "stems/HALF2-amb.wav"); sos = butter(4, [300, 4000], "bandpass", fs=SR, output="sos")


def band_db(x):
    b = sosfilt(sos, x.mean(1)); return 10 * np.log10(np.convolve(b ** 2, np.ones(SR) / SR, "valid")[::SR // 10] + 1e-15)


mo = band_db(h2m) - band_db(amb2); tb = np.arange(len(mo)) * 0.1 + 0.5
under = [(round(float(a), 1), round(float(x), 1)) for a, x in zip(tb, mo) if a < TAIL0 and x < 0]


def ebu(f):
    r = subprocess.run(["ffmpeg", "-nostats", "-i", str(f), "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True).stderr.split("Summary:")[-1]
    g = lambda key: float(r.split(key)[1].split()[0])
    return dict(I=g("I:"), LRA=g("LRA:"), true_peak=g("Peak:"))


st_t, st_l = short(full, 3.0, 0.1); st2_t, st2_l = short(h2, 3.0, 0.1)
mono = h2.mean(1, keepdims=True); mono_loss = round(lufs(mono) - lufs(h2), 2)

# Whisper on a phone simulation (mono, 500 Hz to 8 kHz) of each line in the final half-2 mix
import mlx_whisper
heard = {}
with tempfile.TemporaryDirectory() as dtmp:
    for c in cues["cues"]:
        if c["stem"] != "voice" or "words" not in c: continue
        a, b = c["words"][0] - 0.4, c["words"][1] + 0.4
        sf.write(f"{dtmp}/x.wav", h2[int(a * SR):int(b * SR)], SR)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{dtmp}/x.wav", "-af", "highpass=f=500,lowpass=f=8000",
                        "-ac", "1", "-ar", "16000", f"{dtmp}/p.wav"], check=True)
        heard[c["id"]] = {m: mlx_whisper.transcribe(f"{dtmp}/p.wav", language="hi", temperature=0.0,
                                                    path_or_hf_repo="mlx-community/" + m)["text"].strip()
                          for m in ["whisper-large-v3-turbo", "whisper-large-v3-mlx"]}

out = dict(music_deficit=music_deficit, music_envelope=env_def, speech_lufs_per_scene=sp, speech_lufs_per_line=lines,
           joins=joins, across_80s_momentary=across, full_first_80s_vs_half1_mix_db=full_vs_half1,
           music_minus_beds_300_4k_negative=under, half2_mix=ebu(H / "HALF2-mix.wav"), full_mix=ebu(F / "FULL-mix.wav"),
           max_short_term_3s_full=round(float(st_l.max()), 1), max_short_term_3s_half2=round(float(st2_l.max()), 1),
           max_short_term_3s_half2_at=round(float(st2_t[st2_l.argmax()]), 1), mono_fold_loss_lu=mono_loss,
           whisper_phone_sim=heard, music_per_half_second=per_half_second)
json.dump(out, open(H / "checks.json", "w"), indent=1, ensure_ascii=False)
for k in [k for k in out if k != "music_per_half_second"]: print(k, out[k])
