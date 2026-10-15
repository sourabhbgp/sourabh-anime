"""S2 + S3 audio, draft 1 (script v6.5, 2026-10-12).
S2 "Her logic" (reel 12.988 to 24.862) and S3 "online price" (24.862 to 37.622), voice from media/voice/full-v6.wav.

Shop bed: the SAME layers, sources and levels as S1 draft 7 (s1_v7_mix.py): street through the open front (two Commons
PD street recordings, 6 kHz top cut, the shop's short room, panned 62/38) + the CC0 crowd murmur as a mono centre layer,
both 23 LU under S1's speech, thinned -4 dB while they talk. It is rebuilt here as ONE continuous bed on the shop clock
(0 = the cut into the shop, reel OP = 2.727 s) from the same source offsets, with every normalization (drift curves,
flatten median, loudness scale) taken from the S1 stretch only, so the first 10.26 s match s1-shop-bed-v7.wav and S2
simply continues the same recordings from where S1 stops. When the music enters (S2 start) the bed glides a further
-2 dB over 1.5 s (bed -6 dB total, never gone).
Music: "Fluffing a Duck" (Kevin MacLeod, incompetech.com, CC BY 4.0), from 0 s of the track at S2's first frame,
0.9 s fade in, 17 LU under speech while anyone talks (2.5 dB extra dip at 1 to 4 kHz under words), up to 13 LU in
non-cleared gaps of 0.6 s or more; punchline pauses cleared (it stays down, nothing new): after "Toh phailo na" and
after "Sab XL hi le rahe hain". One continuous stem for S2+S3; S4 continues it at track offset 24.634 s.
Foley (visible cause only, in gaps, never on a word): phone camera shutter on the tag photo (S3 3.42 s, Freesound
819602 CC0), a soft packet crinkle as Mummy leans in to read the phone on the cut to shot 6 (S3 6.10 s, Commons
"Plastic bag.ogg" PD). No street hits.
Writes video/assets/audio/s2-mix.wav, s3-mix.wav, and media/sfx/s2s3-shop-bed.wav, media/music/s2s3-music.wav.
Usage: .venv-parler/bin/python media/sfx/make/s2s3_mix.py"""
import json, subprocess, wave
from pathlib import Path
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve, lfilter
M = Path(__file__).resolve().parent; SFX = M.parent; VOICE = SFX.parent / "voice"; SRC = SFX / "src"
MUS = SFX.parent / "music"; R = SFX.parent.parent
SR = 48000
OP, S1_END, S2_END, S3_END = 2.727, 12.988, 24.862, 37.622
def rd(f, ch=2):
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-ac", str(ch), "-ar", str(SR), "-f", "f32le", "-"],
                                        capture_output=True, check=True).stdout, "<f4").reshape(-1, ch).astype(np.float64)
def wr(f, x):
    x = x if x.ndim == 2 else x[:, None]
    with wave.open(str(f), "wb") as o:
        o.setnchannels(x.shape[1]); o.setframerate(SR); o.setsampwidth(2)
        o.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes())
def smooth(n, rate_hz, seed, n_pref, ctrl=50):     # S1's smooth(), stats from the S1 prefix so S1 stays identical
    rng = np.random.default_rng(seed); m = int(n / SR * ctrl) + 8; mp = int(n_pref / SR * ctrl) + 8
    c = sosfilt(butter(2, rate_hz, fs=ctrl, output="sos"), rng.standard_normal(m + 200))[200:]
    c = (c - c[:mp].mean()) / (c[:mp].std() + 1e-12); return np.interp(np.arange(n) / SR * ctrl, np.arange(m), c)
def band(x, lo, hi, order=2):
    sos = []
    if lo: sos.append(butter(order, lo, "highpass", fs=SR, output="sos"))
    if hi: sos.append(butter(order, hi, "lowpass", fs=SR, output="sos"))
    return sosfilt(np.vstack(sos), x, axis=0)
_B1, _A1 = [1.53512485958697, -2.69169618940638, 1.19839281085285], [1.0, -1.69065929318241, 0.73248077421585]
_B2, _A2 = [1.0, -2.0, 1.0], [1.0, -1.99004745483398, 0.99007225036621]
def lufs(x):
    x = x if x.ndim == 2 else x[:, None]; k = lfilter(_B2, _A2, lfilter(_B1, _A1, x, axis=0), axis=0)
    return -0.691 + 10 * np.log10((k ** 2).mean(axis=0).sum() + 1e-20)
def room(x, rt=0.35, wet=0.25, seed=9):
    n = int(rt * SR); ir = np.random.default_rng(seed).standard_normal((n, 2)) * np.exp(-6.9 * np.arange(n) / n)[:, None]
    ir = band(ir, 200, 5000); ir /= np.sqrt((ir ** 2).sum(0))
    x = x if x.ndim == 2 else np.stack([x, x], 1)
    return (1 - wet) * x + wet * np.stack([fftconvolve(x[:, c], ir[:, c])[:len(x)] for c in range(2)], 1)
def flatten(x, win, n_pref):
    m = x.mean(1); k = int(win * SR); e = np.sqrt(np.convolve(m ** 2, np.ones(k) / k, "same") + 1e-12)
    return x / (e / np.median(e[:n_pref]))[:, None]
def place(dst, x, t):
    a = int(round(t * SR)); x = x if x.ndim == 2 else np.stack([x, x], 1) / np.sqrt(2)
    b = min(len(dst), a + len(x)); dst[a:b] += x[:b - a]

# ---------- speech reference exactly as S1 (its lines' loudness) ----------
full = rd(VOICE / "full-v6.wav", 1)[:, 0]
tv6 = json.loads((VOICE / "timing-v6.json").read_text()); bt = {b["id"]: b for b in tv6["beats"]}
voice1 = full[int(OP * SR):int(S1_END * SR)]
spans1 = [(bt[k]["words"][0]["s"] + bt[k]["start"] - OP - 0.05, bt[k]["words"][-1]["e"] + bt[k]["start"] - OP + 0.1)
          for k in ("01-ekdum-fit", "02-papa-dono")]
ref = lufs(np.concatenate([voice1[int(a * SR):int(b * SR)] for a, b in spans1]))

# ---------- the shop bed, continuous on the shop clock ----------
P = int(SR / 30)
NB1 = len(voice1) + P                                  # S1's bed length (its normalizations use only this stretch)
NB = int((S3_END - OP) * SR) + P + int(0.5 * SR)
st0 = int(19.0 * SR) - P; sb0 = int(145.0 * SR) - P
sa = rd(SRC / "Sunday_in_the_city_street_noise1.ogg")[st0:st0 + NB]
sb = rd(SRC / "Sunday_in_the_city_street_noise2.ogg")[sb0:sb0 + NB]
street_in = flatten(band(sa, 80, 6000, 2), 0.6, NB1) + 0.7 * flatten(band(sb, 80, 6000, 2), 0.6, NB1)[:, ::-1]
street_in = flatten(street_in, 1.0, NB1) * (10 ** (1.0 * smooth(NB, 0.2, 21, NB1) / 20))[:, None]
street_in = room(street_in, 0.4, 0.22, 5)
sm = street_in.mean(1); sd_ = (street_in[:, 0] - street_in[:, 1]) / 2; pl = 0.62
street_in = np.stack([(sm * np.sqrt(pl) * np.sqrt(2) + sd_ * 0.6), (sm * np.sqrt(1 - pl) * np.sqrt(2) - sd_ * 0.6)], 1)
street_in = street_in * 10 ** ((ref - 23 - lufs(street_in[:NB1])) / 20)
crs = rd(SRC / "442697-SBssa-Crowd_Talking_003.wav")
c0 = int(41 * SR) - P; c1 = int(77 * SR) - P
cm = band(crs[c0:c0 + NB], 180, 5000).mean(1) + 0.6 * band(crs[c1:c1 + NB], 180, 5000).mean(1)
cm = cm * 10 ** (2.0 * smooth(NB, 0.3, 31, NB1) / 20)
cm = room(cm, 0.4, 0.2).mean(1)
cm = np.stack([cm, cm], 1) / np.sqrt(2); cm = cm * 10 ** ((ref - 23 - lufs(cm[:NB1])) / 20)
shop = band(street_in + cm, 40, None)
t_shop = np.arange(NB) / SR - P / SR                     # shop clock
s2_shop = S1_END - OP
thin = np.interp(t_shop, [0, s2_shop, s2_shop + 1.5], [-4, -4, -6])     # S1 holds -4; music enters: a further -2 glide
shop_thin = shop * (10 ** (thin / 20))[:, None]
# check: our S1 stretch against S1's own bed (its last 0.6 s differs: S1's flatten saw zero padding there, and a 50 ms fade)
s1bed = rd(SFX / "s1-shop-bed-v7.wav"); k = len(s1bed) - int(0.7 * SR)
ref_seg = s1bed[int(1.7 * SR):k]; ours = (shop * 10 ** (-4 / 20))[int(1.7 * SR):k]
print(f"S1 bed match (1.7 s to end-0.7 s): our {lufs(ours):.2f} vs S1 {lufs(ref_seg):.2f} LUFS, "
      f"max abs diff {np.abs(ours - ref_seg).max():.4f} (16-bit step {1/32767:.4f})")
wr(SFX / "s2s3-shop-bed.wav", shop_thin[int((s2_shop) * SR) + P:])

# ---------- S2+S3 stems on the S2 clock ----------
T0 = S1_END; L = int((S3_END - T0) * SR)
bed = shop_thin[int((T0 - OP) * SR) + P:][:L]
voice = full[int(T0 * SR):int(T0 * SR) + L]
# word clusters (S2 clock), from the beats' word times
ids = ["03-bada-lag", "04-phail", "05-phailo", "08-price-check", "09-half-price", "10-sold-out", "11-dekha"]
words = sorted((w["s"] + bt[i]["start"] - T0, w["e"] + bt[i]["start"] - T0) for i in ids for w in bt[i]["words"])
spans = []
for s, e in words:
    if spans and s - spans[-1][1] < 0.35: spans[-1][1] = e
    else: spans.append([s, e])
vref = lufs(np.concatenate([voice[int(a * SR):int(b * SR)] for a, b in spans]))
cleared = [(bt["05-phailo"]["words"][-1]["e"] + bt["05-phailo"]["start"] - T0, S2_END - T0),     # after "Toh phailo na"
           (bt["11-dekha"]["words"][-1]["e"] + bt["11-dekha"]["start"] - T0, S3_END - T0)]       # after "Sab XL hi le rahe hain"
# music envelope in dB under speech: -17 under words, -13 in non-cleared gaps >= 0.6 s; dip 0.25 s ahead, back over 0.6 s
t = np.arange(L) / SR
pts = [(0.0, -17.0)]
for (a0, a1), (b0, b1) in zip(spans, spans[1:]):
    g0, g1 = a1 + 0.3, b0 - 0.25
    if b0 - a1 >= 0.6 and not any(c0_ <= a1 + 0.05 and b0 <= c1_ + 0.05 for c0_, c1_ in cleared) and g1 - g0 > 0.8:
        pts += [(g0, -17.0), (min(g0 + 0.6, g1), -13.0), (g1, -13.0), (b0 - 0.02, -17.0)]
pts.append((L / SR, -17.0))
ts, ds = zip(*sorted(pts)); env_db = np.interp(t, ts, ds)
speech = np.zeros(L)
for a, b in spans: speech[int(max(0, a - 0.2) * SR):int((b + 0.25) * SR)] = 1
speech = np.convolve(speech, np.ones(int(0.12 * SR)) / int(0.12 * SR), "same")
mus_src = rd(MUS / "fluffing-a-duck.mp3")[:L]
m_lo = band(mus_src, None, 1000, 2) + band(mus_src, 4000, None, 2); m_mid = mus_src - m_lo   # crude 1-4 kHz split
mus = m_lo + m_mid * (10 ** (-2.5 * speech / 20))[:, None]
mus = mus * 10 ** ((vref - lufs(mus_src[:int(8 * SR)])) / 20) * (10 ** (env_db / 20))[:, None]
fi = int(0.9 * SR); mus[:fi] *= (np.sin(np.linspace(0, np.pi / 2, fi)) ** 2)[:, None]
wr(MUS / "s2s3-music.wav", mus)

fx = np.zeros((L, 2)); lv = {}
S3 = S2_END - T0
sh = rd(SRC / "freesound/fs-819602_9141240.mp3")[int(0.57 * SR):int(0.95 * SR)]
sh = band(sh, 350, 9000); f_ = int(0.008 * SR); sh[:f_] *= np.linspace(0, 1, f_)[:, None]; sh[-int(0.1 * SR):] *= np.linspace(1, 0, int(0.1 * SR))[:, None]
sh = room(sh, 0.35, 0.15, 9)
on = int(np.argmax(np.abs(sh).mean(1) > 0.3 * np.abs(sh).max()))          # onset align: transient on the flash
sh = sh * 10 ** ((vref - 12 - lufs(sh[max(0, on - int(0.02 * SR)):on + int(0.08 * SR)])) / 20)
place(fx, sh, S3 + 3.42 - on / SR); lv["shutter S3 3.42 (flash)"] = "-12 LU (transient)"
pb = rd(SRC / "Plastic_bag.ogg")[int(10.6 * SR):int(10.95 * SR)]
pb = band(pb, 500, 7000); fw = int(0.08 * SR)
pb[:fw] *= np.linspace(0, 1, fw)[:, None]; pb[-int(0.15 * SR):] *= np.linspace(1, 0, int(0.15 * SR))[:, None]
pb = room(pb, 0.35, 0.2, 9); pb = pb * 10 ** ((vref - 18 - lufs(pb)) / 20)
place(fx, pb * np.array([0.6, 0.8]), S3 + 5.96); lv["packet crinkle S3 5.96 to 6.31 (Mummy leans in, cut 6.07)"] = "-18 LU"

out = bed + mus + fx
out[:, 0] += voice; out[:, 1] += voice
pk = np.abs(out).max(); print(f"peak {20*np.log10(pk):.1f} dBFS (no gain change below 0.99, so the lines match S1)")
if pk > 0.99: out *= 0.99 / pk
s2 = out[:int((S2_END - T0) * SR)]; s3 = out[int((S2_END - T0) * SR):]
wr(R / "video/assets/audio/s2-mix.wav", s2); wr(R / "video/assets/audio/s3-mix.wav", s3)
print(f"speech ref S1 {ref:.1f}, S2/S3 lines {vref:.1f} LUFS; bed {lufs(bed):.1f}; music {lufs(mus):.1f}")
print("music envelope points:", [(round(a, 2), b) for a, b in sorted(pts)])
print("cleared:", [(round(a, 2), round(b, 2)) for a, b in cleared]); print(json.dumps(lv))
print(f"S2 {len(s2)/SR:.3f} s, S3 {len(s3)/SR:.3f} s; S2 LUFS {lufs(s2):.1f}, S3 LUFS {lufs(s3):.1f}")
