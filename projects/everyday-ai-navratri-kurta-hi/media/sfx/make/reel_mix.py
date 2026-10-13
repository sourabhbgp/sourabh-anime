"""Reel five, the ONE reel-wide mix (draft 1, 2026-10-12; draft 2 changes 2026-10-13 marked below; v6.6 voice 2026-10-13:
the other mother's new S4 line is 0.623 s shorter, so every time after it moves by SH = -0.623 s; the new narrator close
is 0.66 s longer (v6.6b) and the S5 laugh 0.96 s longer (v6.6c, LSH), so the reel ends at 59.578; the pull-back moves
by LSH and the end fades move with the end (ESH); numbers below are v6.6c). Replaces the per-scene WAVs (mix.wav as a track, s2-mix,
s3-mix, s4-mix, s5s6-mix); s1_v7_mix.py, s2s3_mix.py and s4s6_mix.py stay as the record of how each part was designed.

v6.7 (2026-10-13): S3 is rebuilt (cut "Ruko" line, tag-photo gap with the shutter, Beta's voice question to ChatGPT, an
answer gap, "Half price... M, sold out", Mummy's "Mata Rani" line) and is 4.40 s longer (D3): S3_END, the boy's off-screen
pan and every time after them move by D3 (SH includes it); the reel is 63.98 s; the music fade ends on the bar end
chosen in code. The crowd crossfade (XF_END 43.2) cannot move later and now sits under the boy's line. Reel times quoted below are v6.6c's unless marked; the code is the truth.
Layers (reel clock, 0 to 60.960 s):
- S1 (0 to 12.988): the APPROVED S1 draft 7 exactly. Its opener street, pandal dhol, scooter, bell, pre-lap, Mummy's
  off-screen call, the voice and the whip whoosh are taken from video/assets/audio/mix.wav minus its shop bed
  (media/sfx/s1-shop-bed-v7.wav, placed one frame before the cut). Both files are written by s1_v7_mix.py; do not
  rebuild them here. The only change in S1 is the bed's last ~0.65 s: S1's bed rose there (its flatten window saw the
  file's end) and faded out in 50 ms; the continuous bed below simply carries on.
- Shop bed (OP = 2.727 to the end): ONE continuous bed, the same two Commons PD street recordings (6 kHz top cut, the
  shop's room, panned 62/38 toward the open front) and the CC0 crowd murmur (mono centre), every normalization taken
  from the S1 stretch only (as s2s3_mix.py), so it equals S1's bed and then keeps going. Levels: S1 thin -4 dB as
  approved; S2's first frame glides a further -2 over 1.5 s (music in, bed never gone); flat under all talk, the cleared
  pauses and the "Haye" hold; opens to -3 on the pull-back (53.337 to 54.337, a wide; draft 2); cosine out 58.447 to 59.447 (end-relative, as v6.5).
  Crowd layer 2 (from 77 s) runs out of the 118 s file at reel ~43.7: 1 s equal-power crossfade under the other
  mother's line into the file's 18 s onward (the opener used 12 to 15.5 s). v6.6: NOT shifted (it cannot move later and
  42.2 to 43.2 is still under her new line, 40.518 to 43.824).
- Music "Fluffing a Duck" (Kevin MacLeod, incompetech.com, CC BY 4.0): ONE stem from S2's first frame (track 0 s),
  0.9 s fade in; gain = S2/S3 speech loudness minus the track's first 8 s; -17 dB under words, -13 in non-cleared gaps
  of 0.6 s or more (dip 0.25 s ahead, back over 0.6 s), 2.5 dB carve at 1 to 4 kHz under words; cleared (stays down):
  after "Toh phailo na" and after "Sab XL hi le rahe hain"; soft -5 dB dip from just before "Haye..." (43.427 to 43.777) through the hold
  and "Dono bechare" (no rise in those pauses), back up on the laugh by the pull-back (53.337), +3 dB by 54.137 (v6.6b; draft 2 had +2, draft 1 +3), cosine
  out from 0.14 s before his last word (58.29) to the half-bar at reel 59.176 (v6.6c: the bar ends 58.19 and 60.16 are
  under his words and past the end);
  the last frames are quiet.
- Voice perspective (draft 2): the boy's off-screen whine (37.6 to 39.2, camera still on our pair) sits slightly right
  (constant-power pan 0.25) and a touch duller (70 % blend of a 4 kHz zero-phase low-pass), back to centre by 39.5.
- Foley, visible cause only: the phone shutter on the seen flash (S3 3.42 = reel 28.282, Freesound 819602 CC0).
  REMOVED: the packet crinkle at the S3 shot-6 cut (nothing is seen moving there; Sourabh's no-visible-cause rule).
- Loudness: one static gain for the whole reel, then a 4x-oversampled lookahead limiter (1 ms attack, 150 ms
  release, ceiling CEIL dBTP), iterated to -14 LUFS integrated; check on the rendered MP4 (target TP -1.5 to -2).
Writes video/assets/audio/reel-mix.wav (63.98 s; v6.5's is kept as reel-mix-v65.wav). Usage: .venv-parler/bin/python media/sfx/make/reel_mix.py"""
import json, subprocess, wave
from pathlib import Path
import numpy as np
from numpy.lib.stride_tricks import sliding_window_view
from scipy.signal import butter, sosfilt, sosfiltfilt, fftconvolve, lfilter, resample_poly
M = Path(__file__).resolve().parent; SFX = M.parent; VOICE = SFX.parent / "voice"; SRC = SFX / "src"
MUS = SFX.parent / "music"; R = SFX.parent.parent; AUD = R / "video/assets/audio"
SR = 48000
_TB = {b["id"]: b for b in json.loads((Path(__file__).resolve().parents[2] / "voice/timing-v6.json").read_text())["beats"]}
D3 = _TB["12-boy"]["start"] - 37.622   # v6.7: how far S4 moved (the rebuilt S3 is 4.40 s longer than v6.5's); everything after S3 moves by D3
SH = -0.623 + D3                          # v6.6: the other mother's new line (3.306 s) vs v6.5's (3.929 s), plus D3; times after her line move by SH
with wave.open(str(Path(__file__).resolve().parents[2] / "voice/full-v6.wav")) as _w:
    END = _w.getnframes() / _w.getframerate()   # v6.7: the voice's own length, 63.98 s
ESH = END - 58.581                        # v6.6: the end fades keep their distance to the end (v6.5's end was 58.581)
OP, S1_END, S2_END, S3_END, S4_END = 2.727, 12.988, 24.862, 37.622 + D3, 51.802 + SH
LSH = next(b["duration"] for b in json.loads((Path(__file__).resolve().parents[2] / "voice/timing-v6.json").read_text())["beats"]
           if b["id"] == "16-laugh") - 0.85   # v6.6c: the new S5 laugh (1.81 s) vs v6.5b's 0.85 s; the narrator and the pull-back move by it
PULL = 53.0 + SH + LSH                    # s5s6-close.html T_M (v6.5 reel 53.00, v6.6c 53.337): cut to M, the pull-back starts, 0.64 s into the narrator as before
SNAP = _TB["08-price-check"]["start"] + 3.22 + 0.47   # v6.7: the shutter click in the ~1.0 s gap after "Ruko" (his sound ends
                                          # at 3.22 in the beat, "ChatGPT" starts ~1.0 s later): 0.47 s in, reel 28.552; the picture must follow
VCEIL = -3.5                              # dBFS (S1 units) peak cap on the S2-S6 voice stem
CEIL = -2.0                               # dBTP on the WAV, headroom for AAC
TARGET = -14.0
N = int(round(END * SR))

def rd(f, ch=2):
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-ac", str(ch), "-ar", str(SR), "-f", "f32le", "-"],
                                        capture_output=True, check=True).stdout, "<f4").reshape(-1, ch).astype(np.float64)
def rdwav(f):
    with wave.open(str(f)) as w:
        return np.frombuffer(w.readframes(w.getnframes()), "<i2").reshape(-1, w.getnchannels()).astype(np.float64) / 32767
def wr(f, x):
    with wave.open(str(f), "wb") as o:
        o.setnchannels(x.shape[1]); o.setframerate(SR); o.setsampwidth(2)
        o.writeframes(np.round(np.clip(x, -1, 1) * 32767).astype("<i2").tobytes())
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
def kw(x):
    x = x if x.ndim == 2 else x[:, None]; return lfilter(_B2, _A2, lfilter(_B1, _A1, x, axis=0), axis=0)
def lufs(x):                                         # ungated, as the scene scripts
    return -0.691 + 10 * np.log10((kw(x) ** 2).mean(axis=0).sum() + 1e-20)
def blocks(x, win=0.4, hop=0.1):                     # momentary loudness per block (start times, LUFS)
    p = (kw(x) ** 2).sum(1); c = np.concatenate([[0], np.cumsum(p)]); w, h = int(win * SR), int(hop * SR)
    st = np.arange(0, len(p) - w + 1, h); return st / SR, -0.691 + 10 * np.log10((c[st + w] - c[st]) / w + 1e-20)
def integrated(x):                                   # BS.1770-4 gated
    _, l = blocks(x, 0.4, 0.1); l = l[l > -70]; rel = -0.691 + 10 * np.log10(np.mean(10 ** ((l + 0.691) / 10))) - 10
    l = l[l > rel]; return -0.691 + 10 * np.log10(np.mean(10 ** ((l + 0.691) / 10)))
def room(x, rt=0.35, wet=0.25, seed=9):
    n = int(rt * SR); ir = np.random.default_rng(seed).standard_normal((n, 2)) * np.exp(-6.9 * np.arange(n) / n)[:, None]
    ir = band(ir, 200, 5000); ir /= np.sqrt((ir ** 2).sum(0))
    x = x if x.ndim == 2 else np.stack([x, x], 1)
    return (1 - wet) * x + wet * np.stack([fftconvolve(x[:, c], ir[:, c])[:len(x)] for c in range(2)], 1)
def flatten(x, win, n_pref):
    m = x.mean(1); k = int(win * SR); e = np.sqrt(np.convolve(m ** 2, np.ones(k) / k, "same") + 1e-12)
    return x / (e / np.median(e[:n_pref]))[:, None]
def glide(t, points):                                # cosine-eased dB envelope
    ts, ds = map(np.array, zip(*points)); out = np.empty(len(t))
    for i in range(len(ts) - 1):
        m = (t >= ts[i]) & (t < ts[i + 1]); u = (t[m] - ts[i]) / (ts[i + 1] - ts[i])
        out[m] = ds[i] + (ds[i + 1] - ds[i]) * (1 - np.cos(np.pi * u)) / 2
    out[t < ts[0]] = ds[0]; out[t >= ts[-1]] = ds[-1]; return out
def tp(x):                                           # 4x oversampled true peak, dBTP
    return 20 * np.log10(np.abs(resample_poly(x, 4, 1, axis=0)).max() + 1e-12)
t = np.arange(N) / SR

# ---------- voice and word clusters ----------
full = rd(VOICE / "full-v6.wav", 1)[:, 0]
tv6 = json.loads((VOICE / "timing-v6.json").read_text()); bt = {b["id"]: b for b in tv6["beats"]}
def clusters(ids, join=0.35):
    ws = sorted((w["s"] + bt[i]["start"], w["e"] + bt[i]["start"]) for i in ids for w in bt[i]["words"]); sp = []
    for a, b in ws:
        if sp and a - sp[-1][1] < join: sp[-1][1] = b
        else: sp.append([a, b])
    return sp
def cat(spans): return np.concatenate([full[int(a * SR):int(b * SR)] for a, b in spans])
ref = lufs(cat([(bt[k]["start"] + bt[k]["words"][0]["s"] - 0.05, bt[k]["start"] + bt[k]["words"][-1]["e"] + 0.1)
                for k in ("01-ekdum-fit", "02-papa-dono")]))                     # S1's speech reference (the bed's)
ids23 = ["03-bada-lag", "04-phail", "05-phailo", "08-price-check", "09-ask-chatgpt", "10-half-sold", "11-dekha"]   # v6.7 S3
ids_rest = ["12-boy", "13-othermom", "14-haye", "15-bechara", "17-narrator"]
vref23 = lufs(cat(clusters(ids23)))                  # the music's speech reference (as s2s3/s4s6)
VREF23_V65 = -20.253                                # v6.7: pinned to v6.5's value (full-v65.wav, old S3 lines) so the music sits
vref23 = VREF23_V65                                  # where it was approved; the new S3 lines measured -20.8 and would drop it 0.5 dB
spans = clusters(ids23 + ids_rest)
end_word = lambda k: bt[k]["words"][-1]["e"] + bt[k]["start"]

# ---------- S1, approved, minus its bed ----------
s1 = rdwav(AUD / "mix.wav"); s1bed = rdwav(SFX / "s1-shop-bed-v7.wav")
P = int(SR / 30); o = int(OP * SR); N1 = len(s1); NB1 = len(s1bed)
assert o - P + NB1 == N1, (o, P, NB1, N1)
s1fg = s1.copy(); s1fg[o - P:] -= s1bed

# ---------- the continuous shop bed (shop clock: 0 = the cut, starts one frame early) ----------
NB = N - (o - P)
sa = rd(SRC / "Sunday_in_the_city_street_noise1.ogg")[int(19.0 * SR) - P:][:NB]
sb = rd(SRC / "Sunday_in_the_city_street_noise2.ogg")[int(145.0 * SR) - P:][:NB]
assert len(sa) == NB and len(sb) == NB
street_in = flatten(band(sa, 80, 6000, 2), 0.6, NB1) + 0.7 * flatten(band(sb, 80, 6000, 2), 0.6, NB1)[:, ::-1]
street_in = flatten(street_in, 1.0, NB1) * (10 ** (1.0 * smooth(NB, 0.2, 21, NB1) / 20))[:, None]
street_in = room(street_in, 0.4, 0.22, 5)
sm = street_in.mean(1); sd_ = (street_in[:, 0] - street_in[:, 1]) / 2; pl = 0.62
street_in = np.stack([(sm * np.sqrt(pl) * np.sqrt(2) + sd_ * 0.6), (sm * np.sqrt(1 - pl) * np.sqrt(2) - sd_ * 0.6)], 1)
street_in = street_in * 10 ** ((ref - 23 - lufs(street_in[:NB1])) / 20)
crs = rd(SRC / "442697-SBssa-Crowd_Talking_003.wav")
c0 = int(41 * SR) - P; c1 = int(77 * SR) - P
l1 = crs[c0:c0 + NB]; assert len(l1) == NB
XF_END = 43.2                                        # reel time the crowd layer-2 crossfade ends (under the other mother)
xl = int(1.0 * SR); k2 = int((XF_END - OP) * SR) + P - xl; c2a = crs[c1:c1 + k2 + xl]; c2b = crs[int(18 * SR):][:NB - k2]
assert len(c2a) == k2 + xl and len(c2b) == NB - k2
u = np.linspace(0, np.pi / 2, xl)[:, None]
l2 = np.vstack([c2a[:k2], c2a[k2:] * np.cos(u) + c2b[:xl] * np.sin(u), c2b[xl:]])
cm = band(l1, 180, 5000).mean(1) + 0.6 * band(l2, 180, 5000).mean(1)
cm = cm * 10 ** (2.0 * smooth(NB, 0.3, 31, NB1) / 20)
cm = room(cm, 0.4, 0.2).mean(1)
cm = np.stack([cm, cm], 1) / np.sqrt(2); cm = cm * 10 ** ((ref - 23 - lufs(cm[:NB1])) / 20)
tb = (o - P + np.arange(NB)) / SR                    # reel clock of the bed samples
first = bt["01-ekdum-fit"]["words"][0]["s"] + bt["01-ekdum-fit"]["start"] - 0.05   # S1's thin: into Mummy's first word
bed_db = glide(tb, [(first - 0.7, 0), (first - 0.05, -4), (S1_END, -4), (S1_END + 1.5, -6),
                    (PULL, -6), (PULL + 1.0, -3), (57.45 + ESH, -3), (58.45 + ESH, -40), (END, -60)])
bed = (street_in + cm) * (10 ** (bed_db / 20))[:, None]
bed[:2 * P] *= np.sin(np.linspace(0, np.pi / 2, 2 * P))[:, None]     # S1's 2-frame equal-power fade-in on the cut
bed = band(bed, 40, None)
d = np.abs(bed[:NB1] - s1bed); tail = NB1 - int(0.7 * SR)
print(f"bed vs approved S1 bed: max diff {d[:tail].max():.5f} up to 0.7 s before S1's end (16-bit step {1/32767:.5f}); "
      f"last 0.7 s: S1 {lufs(s1bed[tail:]):.1f} vs continuous {lufs(bed[tail:NB1]):.1f} LUFS")

# ---------- music: one stem from S2's first frame ----------
cleared = [(end_word("05-phailo"), S2_END), (end_word("11-dekha"), S3_END)]
pts = [(S1_END, -17.0)]; rises = []
for (a0, a1), (b0, b1) in zip(spans, spans[1:]):
    g0, g1 = a1 + 0.3, b0 - 0.25
    if b1 > 44.0 + SH: break                              # from the Haye dip on, the S4-S6 cues below rule
    if b0 - a1 >= 0.6 and not any(c0_ <= a1 + 0.05 and b0 <= c1_ + 0.05 for c0_, c1_ in cleared) and g1 - g0 > 0.8:
        pts += [(g0, -17.0), (min(g0 + 0.6, g1), -13.0), (g1, -13.0), (b0 - 0.02, -17.0)]; rises.append((round(a1, 2), round(b0, 2)))
pts.append((END, -17.0))
ts, ds = zip(*sorted(pts)); mdb = np.interp(t, ts, ds)
# lift on the pull-back +2 (was +3: narrator wants music 15 to 18 dB under him); the fade ends on the bar line at
# track 45.204 = reel 58.192 (bars of 1.967 s, 4-bar phrases from track 31.435 / 39.303 / 47.171; the phrase end
# itself, reel 60.16, is past the reel, so the nearest bar end is used). v6.6: unchanged; the narrator's last word ends
# 57.47 and the reel 58.618, so the bar end (0.72 s after his word, 0.43 s before the end) still fits
# v6.6d/v6.7: the fade ends on the last bar end (track 31.435 + k x 1.967; if none fits, half-bar, then beat) at least 0.3 s after the narrator's last word and
# 0.3 s before the reel's end; now track 47.171 = reel 60.159 (a 4-bar phrase end), 0.35 s after his last word (59.81),
# 0.80 s before the end (60.96); it fades over 0.7 s (v6.5: 0.86 s from 0.14 s before his last word ended)
LIFT = 3.0   # v6.6b: was +2 (draft 2); the new narrator take sits ~1 dB hotter, +2.5 left the music 18.0 dB under him (target 15 to 18)
_ne = end_word("17-narrator")
def _grid(step):                                   # reel times of the track's grid (bars, half-bars, beats) in the window
    return [S1_END + 31.435 + k * step for k in range(int(40 / step)) if _ne + 0.3 <= S1_END + 31.435 + k * step <= END - 0.3]
MFADE1 = max(next(g for g in (_grid(1.967), _grid(1.967 / 2), _grid(1.967 / 4)) if g)) - 0.03   # bar, else half-bar, else beat
MFADE0 = MFADE1 - 0.7
mdb += glide(t, [(44.05 + SH, 0), (44.40 + SH, -5), (51.70 + SH, -5), (PULL, 0), (PULL + 0.8, LIFT), (MFADE0, LIFT), (MFADE1, -50), (END, -80)])
speech = np.zeros(N)
for a, b in spans: speech[int(max(0, a - 0.2) * SR):int((b + 0.25) * SR)] = 1
speech = np.convolve(speech, np.ones(int(0.12 * SR)) / int(0.12 * SR), "same")
trk = rd(MUS / "fluffing-a-duck.mp3"); m0 = int(S1_END * SR); Lm = N - m0; mu = trk[:Lm]
m_lo = band(mu, None, 1000, 2) + band(mu, 4000, None, 2); m_mid = mu - m_lo      # crude 1-4 kHz split (as s2s3)
mu = m_lo + m_mid * (10 ** (-2.5 * speech[m0:] / 20))[:, None]
mu = mu * 10 ** ((vref23 - lufs(trk[:int(8 * SR)])) / 20) * (10 ** (mdb[m0:] / 20))[:, None]
fi = int(0.9 * SR); mu[:fi] *= (np.sin(np.linspace(0, np.pi / 2, fi)) ** 2)[:, None]
music = np.zeros((N, 2)); music[m0:] = mu

# ---------- foley: the shutter on the seen flash (packet crinkle removed) ----------
fx = np.zeros((N, 2))
sh = rd(SRC / "freesound/fs-819602_9141240.mp3")[int(0.57 * SR):int(0.95 * SR)]
sh = band(sh, 350, 9000); f_ = int(0.008 * SR); sh[:f_] *= np.linspace(0, 1, f_)[:, None]; sh[-int(0.1 * SR):] *= np.linspace(1, 0, int(0.1 * SR))[:, None]
sh = room(sh, 0.35, 0.15, 9)
on = int(np.argmax(np.abs(sh).mean(1) > 0.3 * np.abs(sh).max()))           # onset align: transient on the flash
sh = sh * 10 ** ((vref23 - 12 - lufs(sh[max(0, on - int(0.02 * SR)):on + int(0.08 * SR)])) / 20)
a = int(round((SNAP - on / SR) * SR)); fx[a:a + len(sh)] += sh

def limiter(x, ceil_db, la_ms=1.0, rel_ms=150.0):
    c = 10 ** (ceil_db / 20); la = int(la_ms / 1000 * SR)
    up = np.abs(resample_poly(x, 4, 1, axis=0)); p = up.max(1)[:len(x) * 4].reshape(-1, 4).max(1)
    g = np.minimum(1.0, c / np.maximum(p, 1e-9))
    gm = sliding_window_view(np.concatenate([g, np.ones(la)]), la + 1).min(1)          # min over [n, n+la]
    ar = np.exp(-1 / (rel_ms / 1000 * SR)); r = np.empty_like(gm); prev = 1.0
    for i, gi in enumerate(gm):                                                         # release
        prev = gi if gi < prev else gi + (prev - gi) * ar; r[i] = prev
    gs = np.convolve(np.concatenate([np.full(la, r[0]), r]), np.ones(la + 1) / (la + 1), "valid")   # attack ramp
    return x * gs[:, None], gs
# ---------- assemble (S1 units: everything at the level the approved S1 was built at) ----------
mix = np.zeros((N, 2)); mix[:N1] += s1fg; mix[o - P:] += bed; mix += music + fx
v = np.zeros(N); v[N1:len(full)] = full[N1:]
# S2-S6 lines peak up to 6 dB harder than S1's loudest syllable (8.81 s, -3.7 dBFS here): tame them on the voice stem
# (sound-mix: pre-limiter peak at most 3 dB over the bus ceiling), so no later line peaks above VCEIL
v_lim, vgr = limiter(np.stack([v, v], 1), VCEIL, 1.0, 60.0); v = v_lim[:, 0]
# the boy's off-screen whine (12-boy) while the camera is still close on our pair: slightly right and a touch duller,
# back to centre and full by the end frame of the S4 move (s4-mirror.html: move 37.90 to 39.50)
w_off = glide(t, [(37.56 + D3, 0), (37.64 + D3, 1), (39.20 + D3, 1), (39.50 + D3, 0)])   # v6.6d: + D3
th = (0.25 * w_off + 1) * np.pi / 4
v_dull = sosfiltfilt(butter(2, 4000, "lowpass", fs=SR, output="sos"), v)
v_off = v + 0.7 * w_off * (v_dull - v)
mix += np.stack([v_off * np.cos(th), v_off * np.sin(th)], 1) * np.sqrt(2)
print(f"S1 reel vs approved mix.wav (before gain): max diff {np.abs(mix[:N1 - int(0.7 * SR)] - s1[:N1 - int(0.7 * SR)]).max():.5f}")

# ---------- loudness: one static gain + 4x true-peak lookahead limiter ----------
G = TARGET - integrated(mix); pre_tp = None
for it in range(4):
    y = mix * 10 ** (G / 20); pre_tp = tp(y)
    out, gr = limiter(y, CEIL - 0.1)
    I = integrated(out); G += TARGET - I
    if abs(TARGET - I) < 0.03: break
for _ in range(3):                                   # resample overshoot guard
    if tp(out) <= CEIL: break
    out *= 10 ** ((CEIL - tp(out) - 0.02) / 20)
wr(AUD / "reel-mix.wav", out)

# ---------- report ----------
print(f"\nlength {N / SR:.3f} s; gain {G:+.2f} dB; pre-limiter TP {pre_tp:.2f} dBTP (ceiling {CEIL}); "
      f"integrated {integrated(out):.2f} LUFS; TP {tp(out):.2f} dBTP")
grdb = 20 * np.log10(gr)
for name, (a_, b_) in {"S1": (0, S1_END), "S2": (S1_END, S2_END), "S3": (S2_END, S3_END), "S4": (S3_END, S4_END),
                       "S5S6": (S4_END, END)}.items():
    seg = out[int(a_ * SR):int(b_ * SR)]
    print(f"{name:5s} worst GR {grdb[int(a_ * SR):int(b_ * SR)].min():5.2f} dB, samples limited "
          f"{(grdb[int(a_ * SR):int(b_ * SR)] < -0.1).mean() * 100:4.1f}%, loudness {lufs(seg):6.1f}")
print(f"voice stem (S2-S6) worst GR {20*np.log10(vgr.min()):.2f} dB, limited {(vgr < 10**(-0.1/20)).mean()*100*N/(N-N1):.1f}% of S2-S6")
_, st3 = blocks(out, 3.0, 0.1); print(f"max short-term (3 s) {st3.max():.1f} LUFS")
gain = 10 ** (G / 20)
print(f"speech refs (pre-gain): S1 lines {ref:.1f}, S2/S3 lines {vref23:.1f}, S4 lines "
      f"{lufs(cat(clusters(['12-boy', '13-othermom', '14-haye', '15-bechara']))):.1f}, narrator {lufs(cat(clusters(['17-narrator']))):.1f} LUFS")
print("music gap rises:", rises); print("cleared:", [(round(a_, 2), round(b_, 2)) for a_, b_ in cleared])
print("\njoins: momentary (400 ms, 100 ms hop) +-1.5 s, max step between adjacent blocks, min over the window")
bed_full = np.vstack([np.zeros((o - P, 2)), bed]) * gain
for name, x in {"bed": bed_full, "music": music * gain, "full": out}.items():
    row = []
    for j in (S1_END, S2_END, S3_END, S4_END, XF_END - 0.5):
        i0 = int((j - 1.5) * SR); seg = x[i0:int((j + 1.5) * SR)]; ts_, l_ = blocks(seg, 0.4, 0.1)
        l_ = l_[l_ > -60] if (l_ > -60).any() else l_
        row.append(f"{j:6.2f}: step {np.abs(np.diff(l_)).max():4.1f} dB, range {l_.min():5.1f}..{l_.max():5.1f}")
    print(f"{name:6s}", " | ".join(row))
nar = clusters(["17-narrator"]); NW0, NW1 = PULL + 0.5, end_word("17-narrator") - 0.4   # v6.6: the narrator after the pull-back lift, to before the fade
nar = [(max(a_, NW0), min(b_, NW1)) for a_, b_ in nar if b_ > NW0 and a_ < NW1]
vs = np.concatenate([v[int(a_ * SR):int(b_ * SR)] for a_, b_ in nar]) * gain
ms = np.concatenate([music[int(a_ * SR):int(b_ * SR)] for a_, b_ in nar]) * gain
print(f"narrator {NW0:.2f} to {NW1:.2f}: voice {lufs(np.stack([vs, vs], 1)):.1f} LUFS, music under it {lufs(ms):.1f} LUFS, "
      f"music {lufs(np.stack([vs, vs], 1)) - lufs(ms):.1f} dB under the narrator")
print(AUD / "reel-mix.wav")
