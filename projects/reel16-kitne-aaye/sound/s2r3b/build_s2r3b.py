"""Reel 16 scene 2 round 3b "Teen shaamein": sound, 19.05 s. Run from sound/s2r3b:
uv run --no-project --python 3.12 --with numpy,scipy,soundfile,pyloudnorm,pedalboard python build_s2r3b.py
All times: params-s2r3b.json (SCENE seconds, 0.00 = end of scene 1 r7/r7b = film 29.80). Plan: director/PLAN-S2-R3b.md.
Made from ../s2v5/build_s2v5.py (same voice chain, takes, room, door, scrape and Schubert ride); changes nothing in s2v5, s1 or music.
Writes s2-r3b.wav, s2-r3b-nomusic.wav and stems/."""
import os, sys, json, contextlib, io
HERE = os.path.dirname(os.path.abspath(__file__)); Q = json.load(open(f"{HERE}/params-s2r3b.json")); sys.argv = sys.argv[:1]; F0 = Q["film_start"]; LEN = Q["length"]
M = {}; os.chdir(f"{HERE}/../s1"); s = open("mix_s1_r2.py").read()
with contextlib.redirect_stdout(io.StringIO()): exec(s[:s.index("assert len(cut) == NE")], M)
np, sf, SR, g, db, filt, fade, load, pan, room, tame, comp, lufs, butter, sosfiltfilt = (M[k] for k in "np sf SR g db filt fade load pan room tame comp lufs butter sosfiltfilt".split())
rf, cutp, chain, kb, SP, fr = M["rf"], M["cutp"], M["chain"], M["kb"], M["SPEECH"], M["fr"]; G = db(g)
from scipy.ndimage import gaussian_filter1d
NE, TL = round(LEN * SR), Q["tail_s"]; N = NE + round(TL * SR); os.chdir(f"{HERE}/../..")                 # cwd = the reel folder
VT, SRC, NEW = "voice/s2v5/takes/", "sound/s2v5/src/", "sound/s2r3b/src/"
T = np.arange(N) / SR
def put(x, t): y = np.zeros(N); i = round(t * SR); x = x[:N - i]; y[i:i + len(x)] = x; return y
def env(p): t, v = zip(*p); return db(np.interp(T, t, v))
def piece(f, a, b, i=.005, o=.03): return fade(load(f, a, b), i, o)
peak = lambda x, sec=.03: np.sqrt(np.convolve(x ** 2, np.ones(int(sec * SR)) / int(sec * SR), "same").max())
def at(x, t, lev, sec=.03): return put(x * db(SP + lev) / peak(x, sec), t)                                # loudest `sec` of it, dB against speech
band = lambda x, lo, hi: filt(filt(x, lo, "high"), hi, "low")

# ---- voices: the approved takes and chain of s2v5 set 1 (one gain per line); Papa's "Aur, taiyaari?" now at 8.05
def line(L):
    y = sum(put(piece(VT + L["file"], a, b), t) for a, b, t in L["parts"]); y = filt(y, 85, "high"); y *= db(SP - lufs(y))
    y = tame(comp(y, SP + 1), SP + 14); return y * db(SP - lufs(y) + L["gain"])
papa = lambda y: pan(room(filt(y, 7000, "low", 1), -13), -.35)
boy = lambda y: pan(room(y, -18), .12)
VL = {n: (boy if n == "BETA" else papa)(line(Q["voices"][n])) * G for n in ("A", "BETA", "B")}
def approved(n):                                          # the approved line itself (s2v5 stem, set 1), moved by whole samples: a rebuilt line can differ by 0.2 dB (the meter's block grid)
    a = sf.read(f"sound/s2v5/stems/line-1-{n}.wav")[0]; s = round((Q["voices"][n]["parts"][0][2] - {"A": 1.225, "BETA": 3.405, "B": 6.455}[n]) * SR); y = np.zeros((N, 2)); L = min(N - s, len(a)); y[s:s + L] = a[:L]; return y
for n in VL: print("line", n, "rebuilt vs approved stem: gain %.2f dB" % (10 * np.log10(np.sum(VL[n] * approved(n)) / np.sum(approved(n) ** 2)))); VL[n] = approved(n)
V = sum(VL.values())

# ---- the front door in the lobby, behind a wall (s2v5's built sound): E1 keys, latch, shut as approved; E2 latch and shut with the rain; E3 the latch alone, far
keys = piece(SRC + "fs-884124.mp3", 31.00, 31.36, .005, .05); latch = piece(SRC + "fs-32938.mp3", 7.15, 7.55, .003, .08); shut = piece(SRC + "fs-32938.mp3", 7.70, 8.15, .002, .20)
nrm = lambda x, d: x * db(d) / peak(x); wall = lambda x, f: filt(filt(x, 90, "high"), f, "low", 2)
door = np.zeros(int(1.2 * SR)); door[:len(keys)] += nrm(wall(keys, 5000), -5); door[int(.30 * SR):int(.30 * SR) + len(latch)] += nrm(wall(latch, 3000), -5); door[int(.55 * SR):int(.55 * SR) + len(shut)] += nrm(wall(shut, 2200), 0)
dside = lambda x: pan(room(x, -8), -.45)
fx = {"door": dside(at(door, *Q["door_e1"]))}
e2 = Q["door_e2"]; fx["door-rain"] = dside(at(nrm(wall(latch, 3000), -5), e2["latch"], e2["dB"] - 5) + at(nrm(wall(shut, 2200), 0), e2["shut"], e2["dB"]))
fx["latch"] = dside(at(wall(latch, 2600), *Q["latch_e3"]))
fx["ball"] = pan(room(at(band(piece(SRC + "fs-594342.mp3", 2.80, 2.98, .002, .08), 250, 2000), Q["ball"], -27), -6), -.6)
tk = [(8.155, 8.42), (8.565, 8.83)]
fx["needles"] = sum(pan(room(at(band(piece(SRC + "fs-505487.mp3", *tk[i], .002, .08), 1000, 9000), t - .025, -24 - .8 * i), -20), .55) for i, t in enumerate(Q["needles"]))
# ---- day changes: a neighbour's cooker far off (M1), a broom in a yard far off (M2), one far two-wheeler (E3)
fx["cooker"] = pan(room(at(band(piece(NEW + "fs-536520.mp3", 1.55, 2.45, .04, .25), 600, 3000), Q["cooker"][0], Q["cooker"][1]), -6), -.5)
B_ = Q["broom"]; fx["broom"] = pan(room(sum(at(band(piece(NEW + "fs-503665.mp3", a, b, .03, .12), 250, 3500), t, B_["dB"] + (0, -1.5, -.5)[i], .1) for i, ((a, b), t) in enumerate(zip(B_["strokes_file_s"], B_["at"]))), -6), .45)
fx["bike"] = pan(room(at(band(piece(NEW + "fs-828204.mp3", 1.0, 2.6, .30, .50), 150, 1500), Q["bike"][0], Q["bike"][1], .3), -8), .3)
# ---- the push: s2-r2's scrape (same source, same chain, +5 dB, same envelope), its loudest part on the slide; then the far ladle
scr = pan(room(at(band(piece(SRC + "fs-264757.mp3", 12.40, 13.05, .06, .14), 700, 7000), Q["scrape_place"], -21, .1), -22), -.2)
ramp = lambda a, b: np.clip((T - a) / (b - a), 0, 1) * np.pi / 2; (ra, rb), (fa_, fb_) = Q["scrape_env"]
fx["scrape"] = scr * (db(5) * np.sin(ramp(ra, rb)) ** 2 * np.cos(ramp(fa_, fb_)) ** 2)[:, None]
fx["ladle"] = pan(room(at(band(piece(SRC + "fs-848446.mp3", 28.53, 28.70, .002, .08), 200, 2500), *Q["ladle"]), -7), -.45)
fx = {n: v * G for n, v in fx.items()}

# ---- room: scene 1's room recording runs on (as s2v5) to scene 14.8; from there a night window recording, so nothing repeats
n0 = round(25.6 * SR); nf = fr(load(NEW + "fs-844678.mp3", 0, 16.5)); nc = lambda a, b: nf[int(a * SR):int(b * SR)].copy()      # the even parts only (a far car at 6 s and a swell at 10 to 11.5 s are left out)
night = chain([nc(2.0, 5.9), nc(7.0, 9.9), nc(12.5, 16.0), nc(12.5, 16.0)[::-1].copy(), nc(7.0, 9.9)[::-1].copy()]); ref = cutp(.5, 3.5); night *= np.sqrt(np.mean(ref ** 2) / np.mean(night[:3 * SR] ** 2))     # same level at the join, no swell
long = chain([cutp(24.0, 32.5), cutp(.5, 12.0), cutp(23.0, 32.4)[::-1].copy(), cutp(.5, 12.0)[::-1].copy(), night])
sl = np.sqrt(np.convolve(np.pad(long ** 2, 2 * SR, "reflect"), np.ones(4 * SR) / (4 * SR), "same")[2 * SR:-2 * SR]); hall = (long * sl[0] / sl * kb * db(2))[n0:n0 + N]; assert len(hall) == N
hall = hall * env(Q["hall_dB"])
stf = lambda a, d: filt(filt(load("sound/s1/src/fs-686846.mp3", a, a + d), 180, "high", 4), 1400, "low")
r = stf(315, 26.6); k = db(SP - 30) / np.sqrt(np.mean(r ** 2)); x = stf(313, 27.6 + N / SR)[round(27.6 * SR):][:N] * k; x = np.pad(x, (0, N - len(x))); d = filt(x, 900, "low")
a, b = Q["street_dull_at"]; w = np.clip((T - a) / (b - a), 0, 1); street = pan((x * np.cos(w * np.pi / 2) + d * np.sin(w * np.pi / 2)) * env(Q["street_dB"]), -.2)
def layer(f, a, lo, hi, dbs, p):
    y = band(load(f, a, a + N / SR), lo, hi); y = np.pad(y, (0, N - len(y))); return pan(y * db(SP) / np.sqrt(np.mean(y[:int(6 * SR)] ** 2)) * env(dbs), p)
kids = layer(SRC + "fs-634978.mp3", 2.0, 250, 2200, Q["children_dB"], -.5)
birds1 = layer(NEW + "fs-690626.mp3", Q["birds_m1"]["file_s"], 1500, 9000, Q["birds_m1"]["dB"], -.35)
birds2 = layer(NEW + "fs-690626.mp3", Q["birds_m2"]["file_s"], 1800, 8000, Q["birds_m2"]["dB"], -.3)
rain = layer(NEW + "fs-557376.mp3", Q["rain_bed"]["file_s"], 300, 6000, Q["rain_bed"]["dB"], .5)            # rain on the big window, picture right
rdoor = layer(NEW + "fs-557376.mp3", Q["rain_door"]["file_s"], 120, 9000, Q["rain_door"]["dB"], -.45)       # the burst through the open front door, picture left
bed = {"hall": pan(hall, 0), "street": street * G, "kids": kids * G, "birds": (birds1 + birds2) * G, "rain": (rain + rdoor) * G}

# ---- music: scene 1's own Schubert cue, ONE unbroken run on from scene 1 (no restarts); the next note after the last is replaced by the ringing chord
S1 = json.load(open(os.path.join(HERE, Q["s1_cues"]))); o = S1["options"]["2"]; S1 = {**S1, "shift_s": 0.0, "scene_end": F0 + LEN, "music_tail_s": TL}
S1["level"] = [p for p in S1["level"] if p[0] < F0 - .01] + [[F0 + t, v] for t, v in Q["music_level_under_voice_dB"]]
os.chdir(f"{HERE}/../music"); B = {"Q": S1}; exec(open("build_music.py").read().split('if __name__')[0].replace('json.load(open("cues.json"))', "Q"), B)
f = o["file"]; a0 = B["attack"](f, o["segments"][0]["src"]); last = B["attack"](f, Q["last_note_file_s"])
nxt = B["attack"](f, 49.88); cut = nxt - .02; src0 = B["src"]
def ringing(x, a):                                        # s2v5's ringing(): keep the playing up to just before the next note, then a held copy of the sound that is ringing
    i = int((cut - a) * SR); w = x[i - int(.25 * SR):i]; n, h = 4096, 1024; win = np.hanning(n)[:, None]
    mag = np.mean([np.abs(np.fft.rfft(w[j:j + n] * win, axis=0)) for j in range(0, len(w) - n, 512)], 0); rng = np.random.default_rng(5); L = int(1.2 * SR); y = np.zeros((L + n, 2))
    for j in range(0, L, h): y[j:j + n] += np.fft.irfft(mag * np.exp(2j * np.pi * rng.random(mag.shape)), n, axis=0) * win
    y = y[:L]; y *= np.sqrt(np.mean(x[i - int(.06 * SR):i] ** 2)) / np.sqrt(np.mean(y[:int(.3 * SR)] ** 2)); y *= np.exp(-np.arange(L) / SR / .35)[:, None]
    k = int(.08 * SR); q = np.linspace(0, np.pi / 2, k)[:, None]; out = x.copy(); out[i:] = 0; out[i - k:i] *= np.cos(q) ** 2
    y[:k] *= np.sin(q) ** 2; m = min(L, len(out) - (i - k)); out[i - k:i - k + m] += y[:m]; return out
def src(ff, a, b, tempo=1.0):
    x = src0(ff, a, b, tempo); return ringing(x, a) if b - a > 8 and a < cut < b else x
B["src"] = src; y, log = B["music"](o); C = B["C"]; T0 = B["T0"]; NT = B["NT"]; loud, up = B["loud"], B["up"]
scene_of = lambda fs: T0 + (fs - (a0 - .012)) - F0                                # the run starts at film T0 on file a0 - PRE; scene = film - F0
LN = scene_of(last); print("last note: file %.3f -> scene %.3f | next note (cut) file %.3f -> scene %.3f" % (last, LN, nxt, scene_of(nxt)))
VS = B["pl"].Meter(SR).integrated_loudness(sf.read(os.path.join(HERE, Q["s1_voice_stem"]), always_2d=True)[0])
def ride(y, o):                                           # s2v5's ride: build_music.ride, gain held from the last note on (no lift of the ring)
    t, gl = zip(*C["level"]); tg = np.interp(np.arange(NT // 480) / 100 + T0, t, gl); q = o["trim"]; tg = tg + np.interp(np.arange(len(tg)) / 100 + T0, *zip(*q)); tg = gaussian_filter1d(tg, 25, mode="nearest")
    gd = VS + tg - loud(y, o["level_s"])[:len(tg)]
    for _ in range(2): z = y * db(up(gd, NT))[:, None]; gd = gd + gaussian_filter1d(VS + tg - loud(z, 1.5)[:len(tg)], 90, mode="nearest") * .8
    h = int((F0 + LN - .05 - T0) * 100); gd[h:] = gd[h]; return y * db(up(gd, NT))[:, None]
z = ride(y, o); c = round((F0 - T0) * SR); old = sf.read(os.path.join(HERE, Q["s1_music_stem"]))[0]; e = slice(c - SR // 10, c)
qq = np.sqrt(np.mean(old[e] ** 2) / np.mean(z[e] ** 2)); cor = np.corrcoef(old[e].mean(1), z[e].mean(1))[0, 1]
mus = z[c:c + N] * (1 + (qq - 1) * np.clip(1 - T, 0, 1))[:, None]
lo = sosfiltfilt(butter(2, 250, "low", fs=SR, output="sos"), mus, axis=0); mus = mus - lo * (1 - env(Q["music_thin_lows"]))[:, None]       # thinner each evening: less low piano
# the last note struck at the plan's 14.75: the long held chord before it (after the note at file 47.0) is played 0.10 s slower; the cut sits just before the note's attack
pv = B["attack"](f, 47.01); ga = scene_of(pv) + .16; gb = LN - .03; want = gb - ga + (Q["last_note_scene_s"] - LN)
from pedalboard import time_stretch
seg = mus[round(ga * SR):round(gb * SR)]; st = time_stretch(seg.T.astype(np.float32).copy(), SR, stretch_factor=(gb - ga) / want, high_quality=True).T.astype(float)
st = st[:round(want * SR)]; k = int(.02 * SR); q = np.linspace(0, np.pi / 2, k)[:, None]; i0, i1 = round(ga * SR), round(gb * SR)
tailpart = mus[i1 - k:].copy(); new = np.vstack([mus[:i0], st, tailpart[k:]]); jn = i0 + len(st)
new[i0:i0 + k] = mus[i0:i0 + k] * np.cos(q) ** 2 + st[:k] * np.sin(q) ** 2; new[jn - k:jn] = st[-k:] * np.cos(q) ** 2 + tailpart[:k] * np.sin(q) ** 2
mus = new[:N]; print("held chord %.2f to %.2f played %.3f s longer; last note now at scene %.3f" % (ga, gb, want - (gb - ga), LN + want - (gb - ga))); LN = LN + want - (gb - ga)
fa, fb = Q["music_fade"]; mus *= (np.cos(np.clip((T - fa) / (fb - fa), 0, 1) * np.pi / 2) ** 2)[:, None]
print("music: one run, joins", log, "| last 0.1 s of scene 1's music: same notes %.4f, level step %.2f dB (ramped away over 1 s)" % (cor, 20 * np.log10(qq)))
os.chdir(HERE); lim = B["limit"]; os.makedirs("stems", exist_ok=True)
rest = sum(fx.values()) + sum(bed.values())
def out(n, x):
    p = 20 * np.log10(np.abs(x[:NE]).max()); y = lim(x)[:NE]; sf.write(n, np.round(np.clip(y, -1, 1 - 2 ** -23) * 2 ** 23) / 2 ** 23, SR, subtype="PCM_24"); print(n, "peak before limiter %.1f" % p)
out("s2-r3b.wav", V + rest + mus); out("s2-r3b-nomusic.wav", V + rest)
for n, x in {"voice": V, **{f"line-{k}": v for k, v in VL.items()}, "effects": sum(fx.values()), "room": sum(bed.values()), "music-with-tail": mus, **{"fx-" + k: v for k, v in fx.items()}, **{"bed-" + k: v for k, v in bed.items()}}.items():
    sf.write(f"stems/{n}.wav", x.astype("float32"), SR, subtype="FLOAT")
json.dump({"last_note_scene_s": round(LN, 3), "next_note_cut_scene_s (replaced by the ring)": round(scene_of(cut) + Q["last_note_scene_s"] - scene_of(last), 3)}, open("stems/music-notes.json", "w"))
print("scene 1 voice level", round(VS, 2), "| scene 2 voices", round(lufs(V[:NE]), 2), "| g", round(g, 2))
