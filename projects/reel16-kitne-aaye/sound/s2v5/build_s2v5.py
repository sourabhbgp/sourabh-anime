"""Reel 16 scene 2 v5 "Teen shaamein": sound, 16.90 s. Run from sound/s2v5:
uv run --no-project --python 3.12 --with numpy,scipy,soundfile,pyloudnorm python build_s2v5.py
All times: cues-s2v5.json (SCENE seconds, 0.00 = end of scene 1 round 7 = film 29.80). Plan: director/PLAN-S2-V5.md.
Uses the code of ../s1/mix_s1_r2.py (room, voice chain, levels) and ../music/build_music.py (the Schubert performance and its ride);
changes nothing there. Writes s2-r1.wav (takes set 1), s2-r1-take2.wav (set 2), s2-r1-nomusic.wav (set 1, no music) and stems/."""
import os, sys, json, contextlib, io
HERE = os.path.dirname(os.path.abspath(__file__)); Q = json.load(open(f"{HERE}/cues-s2v5.json")); sys.argv = sys.argv[:1]; F0 = Q["film_start"]; LEN = Q["length"]
M = {}; os.chdir(f"{HERE}/../s1"); s = open("mix_s1_r2.py").read()
with contextlib.redirect_stdout(io.StringIO()): exec(s[:s.index("assert len(cut) == NE")], M)
np, sf, SR, g, db, filt, fade, load, pan, room, tame, comp, lufs, butter, sosfiltfilt = (M[k] for k in "np sf SR g db filt fade load pan room tame comp lufs butter sosfiltfilt".split())
rf, cutp, chain, kb, SP = M["rf"], M["cutp"], M["chain"], M["kb"], M["SPEECH"]; G = db(g)
from scipy.ndimage import gaussian_filter1d
NE, TL = round(LEN * SR), Q["tail_s"]; N = NE + round(TL * SR); os.chdir(f"{HERE}/../..")                 # cwd = the reel folder
VT, SRC = "voice/s2v5/takes/", "sound/s2v5/src/"
def put(x, t): y = np.zeros(N); i = round(t * SR); x = x[:N - i]; y[i:i + len(x)] = x; return y
def env(p): t, v = zip(*p); return db(np.interp(np.arange(N) / SR, t, v))
def piece(f, a, b, i=.005, o=.03): return fade(load(f, a, b), i, o)
peak = lambda x, sec=.03: np.sqrt(np.convolve(x ** 2, np.ones(int(sec * SR)) / int(sec * SR), "same").max())
def at(x, t, lev, sec=.03): return put(x * db(SP + lev) / peak(x, sec), t)                                # loudest `sec` of it, dB against speech
band = lambda x, lo, hi: filt(filt(x, lo, "high"), hi, "low")

# ---- voices: one gain per line, the chain of scene 1 (say() in mix_s1_r2.py). Papa stands in the arch behind the boy, picture left
def line(T):
    y = sum(put(piece(VT + T["file"], a, b), t) for a, b, t in T["parts"]); y = filt(y, 85, "high"); y *= db(SP - lufs(y))
    y = tame(comp(y, SP + 1), SP + 14); return y * db(SP - lufs(y) + T["gain"])
papa = lambda y: pan(room(filt(y, 7000, "low", 1), -13), -.35)                     # across the room, a little more of the room
boy = lambda y: pan(room(y, -18), .12)
VL = {k: {n: (boy if n == "BETA" else papa)(line(S[n])) * G for n in ("A", "BETA", "B")} for k, S in Q["sets"].items()}; V = {k: sum(x.values()) for k, x in VL.items()}

# ---- the front door in the lobby, behind a wall: keys, the lock, the door shut. One built sound, played three times, 3 dB lower each evening
def loudest(f, a, b, pre, post):
    x = load(f, a, b); n = int(.03 * SR); k = int(np.argmax(np.convolve(x ** 2, np.ones(n), "same"))) / SR + a; return k - pre, k + post
keys = piece(SRC + "fs-884124.mp3", 31.00, 31.36, .005, .05); latch = piece(SRC + "fs-32938.mp3", 7.15, 7.55, .003, .08); shut = piece(SRC + "fs-32938.mp3", 7.70, 8.15, .002, .20)
nrm = lambda x, d: x * db(d) / peak(x); wall = lambda x, f: filt(filt(x, 90, "high"), f, "low", 2)                  # the metal keeps a little more top than the wood
door = np.zeros(int(1.2 * SR)); door[:len(keys)] += nrm(wall(keys, 5000), -5); door[int(.30 * SR):int(.30 * SR) + len(latch)] += nrm(wall(latch, 3000), -5); door[int(.55 * SR):int(.55 * SR) + len(shut)] += nrm(wall(shut, 2200), 0)
fx = {"door": sum(pan(room(at(door, t, d), -8), -.45) for t, d in zip(Q["door"], Q["door_dB"]))}
# ---- (no bag strap creak: no free recording read as a creak to the sound checker) the far ball on a bat (evening 1), Mummy's needles (two ticks, evenings 1 and 2)
fx["ball"] = pan(room(at(band(piece(SRC + "fs-594342.mp3", 2.80, 2.98, .002, .08), 250, 2000), Q["ball"], -27), -6), -.6)
tk = [(8.155, 8.42), (8.565, 8.83)]                                                     # a click with a little needle rub after it, so it reads as metal needles, not a clock tick
fx["needles"] = sum(pan(room(at(band(piece(SRC + "fs-505487.mp3", *tk[i], .002, .08), 1000, 9000), t - .025, -24 - .8 * i), -20), .55) for p in Q["needles"] for i, t in enumerate(p))
# ---- the hold: the plate pushed (small, dry, the only near sound), then far off a ladle on a pot
fx["scrape"] = pan(room(at(band(piece(SRC + "fs-264757.mp3", 12.40, 13.05, .06, .14), 700, 7000), Q["scrape"], -21, .1), -22), -.2)
fx["ladle"] = pan(room(at(band(piece(SRC + "fs-848446.mp3", 28.53, 28.70, .002, .08), 200, 2500), Q["ladle"], -27), -7), -.45)
fx = {n: v * G for n, v in fx.items()}

# ---- room: scene 1's own room recording runs on (its next stretch); the street, children far, a neighbour's TV; thinner each evening
n0 = round(25.6 * SR); long = chain([cutp(24.0, 32.5), cutp(.5, 12.0), cutp(23.0, 32.4)[::-1].copy(), cutp(.5, 12.0)[::-1].copy(), cutp(.5, 12.0)])
sl = np.sqrt(np.convolve(np.pad(long ** 2, 2 * SR, "reflect"), np.ones(4 * SR) / (4 * SR), "same")[2 * SR:-2 * SR]); hall = (long * sl[0] / sl * kb * db(2))[n0:n0 + N]; assert len(hall) == N
hall = hall * env(Q["hall_dB"])
stf = lambda a, d: filt(filt(load("sound/s1/src/fs-686846.mp3", a, a + d), 180, "high", 4), 1400, "low")
r = stf(315, 26.6); k = db(SP - 30) / np.sqrt(np.mean(r ** 2)); x = stf(313, 27.6 + N / SR)[round(27.6 * SR):][:N] * k; x = np.pad(x, (0, N - len(x))); d = filt(x, 900, "low")
a, b = Q["street_dull_at"][0]; w = np.clip((np.arange(N) / SR - a) / (b - a), 0, 1); street = pan((x * np.cos(w * np.pi / 2) + d * np.sin(w * np.pi / 2)) * env(Q["street_dB"]), -.2)
def layer(f, a, lo, hi, dbs, p):
    y = band(load(SRC + f, a, a + N / SR), lo, hi); y = np.pad(y, (0, N - len(y))); return pan(y * db(SP) / np.sqrt(np.mean(y[:int(6 * SR)] ** 2)) * env(dbs), p)
kids = layer("fs-634978.mp3", 2.0, 250, 2200, Q["children_dB"], -.5); tv = layer("fs-765157.mp3", 6.5, 150, 700, Q["tv_dB"], .45)
h0 = sf.read(Q["s1_room_stem"].replace("../", "sound/"))[0]; print("room at the join: scene 1's last 0.2 s %.1f dB, ours first 0.2 s %.1f dB" % (20 * np.log10(np.sqrt(np.mean(h0[-round(.2 * SR):] ** 2))), 20 * np.log10(np.sqrt(np.mean((pan(hall, 0) + street * G)[:round(.2 * SR)] ** 2)))))
bed = {"hall": pan(hall, 0), "street": street * G, "kids": kids * G, "tv": tv * G}

# ---- music: scene 1's own cue file, two more joins (the opening phrase again at each melt); the last note rings out, then nothing
S1 = json.load(open(os.path.join(HERE, Q["s1_cues"]))); o = S1["options"]["2"]; S1 = {**S1, "shift_s": 0.0, "scene_end": F0 + LEN, "music_tail_s": TL}
o["segments"] = o["segments"] + [{"src": 2.53, "film": round(F0 + t, 4), "xf": .15} for t in Q["music_restart"]]
S1["level"] = [p for p in S1["level"] if p[0] < F0 - .01] + [[F0 + t, v] for t, v in Q["music_level_under_voice_dB"]]
os.chdir(f"{HERE}/../music"); B = {"Q": S1}; exec(open("build_music.py").read().split('if __name__')[0].replace('json.load(open("cues.json"))', "Q"), B)
f = o["file"]; a0 = B["attack"](f, 2.53); cut = B["attack"](f, 5.97) - .02; src0 = B["src"]
def ringing(x, a):                                        # keep the playing up to just before the next note, then a held copy of the sound that is ringing
    i = int((cut - a) * SR); w = x[i - int(.25 * SR):i]; n, h = 4096, 1024; win = np.hanning(n)[:, None]
    mag = np.mean([np.abs(np.fft.rfft(w[j:j + n] * win, axis=0)) for j in range(0, len(w) - n, 512)], 0); rng = np.random.default_rng(5); L = int(1.2 * SR); y = np.zeros((L + n, 2))
    for j in range(0, L, h): y[j:j + n] += np.fft.irfft(mag * np.exp(2j * np.pi * rng.random(mag.shape)), n, axis=0) * win
    y = y[:L]; y *= np.sqrt(np.mean(x[i - int(.06 * SR):i] ** 2)) / np.sqrt(np.mean(y[:int(.3 * SR)] ** 2)); y *= np.exp(-np.arange(L) / SR / .35)[:, None]
    k = int(.08 * SR); q = np.linspace(0, np.pi / 2, k)[:, None]; out = x.copy(); out[i:] = 0; out[i - k:i] *= np.cos(q) ** 2
    y[:k] *= np.sin(q) ** 2; m = min(L, len(out) - (i - k)); out[i - k:i - k + m] += y[:m]; return out
def src(ff, a, b, tempo=1.0):
    x = src0(ff, a, b, tempo); return ringing(x, a) if b - a > 8 and abs(a - (a0 - .012 - .15)) < .02 else x
B["src"] = src; y, log = B["music"](o); C = B["C"]; T0 = B["T0"]; NT = B["NT"]; loud, up = B["loud"], B["up"]
VS = B["pl"].Meter(SR).integrated_loudness(sf.read(os.path.join(HERE, Q["s1_voice_stem"]), always_2d=True)[0])
def ride(y, o):                                           # build_music.ride, with the gain held from the last note on (no lift of the ring)
    t, gl = zip(*C["level"]); tg = np.interp(np.arange(NT // 480) / 100 + T0, t, gl); q = o["trim"]; tg = tg + np.interp(np.arange(len(tg)) / 100 + T0, *zip(*q)); tg = gaussian_filter1d(tg, 25, mode="nearest")
    gd = V0 = VS + tg - loud(y, o["level_s"])[:len(tg)]
    for _ in range(2): z = y * db(up(gd, NT))[:, None]; gd = gd + gaussian_filter1d(VS + tg - loud(z, 1.5)[:len(tg)], 90, mode="nearest") * .8
    h = int((F0 + Q["music_hold_from"] - T0) * 100); gd[h:] = gd[h]; return y * db(up(gd, NT))[:, None]
z = ride(y, o); c = round((F0 - T0) * SR); old = sf.read(os.path.join(HERE, Q["s1_music_stem"]))[0]; e = slice(c - SR // 10, c)
qq = np.sqrt(np.mean(old[e] ** 2) / np.mean(z[e] ** 2)); cor = np.corrcoef(old[e].mean(1), z[e].mean(1))[0, 1]
mus = z[c:c + N] * (1 + (qq - 1) * np.clip(1 - np.arange(N) / SR, 0, 1))[:, None]
lo = sosfiltfilt(butter(2, 250, "low", fs=SR, output="sos"), mus, axis=0); thin = np.clip((np.arange(N) / SR - 8.6) / .8, 0, 1)[:, None]
mus = mus - lo * (1 - db(-4)) * thin                                                                          # evening 3: a little thinner (less low piano)
ln = Q["last_note_dB"]; mus *= db(np.interp(np.arange(N) / SR, [ln[0], ln[0] + .12], [0, ln[1]]))[:, None]          # the last note as soft as the notes before it
fa, fb = Q["music_fade"]; ev = np.cos(np.clip((np.arange(N) / SR - fa) / (fb - fa), 0, 1) * np.pi / 2) ** 2; mus *= ev[:, None]
print("music joins (file s, film s, speed)", log, "| last 0.1 s of scene 1's music: same notes %.4f, level step %.2f dB (ramped away over 1 s)" % (cor, 20 * np.log10(qq)))
on = [B["attack"](f, s) for s in (2.53, 3.37, 4.23, 5.09)]; print("notes after each restart, scene s:", [[round(r + s - on[0], 2) for s in on] for r in Q["music_restart"]], "| next note cut at file %.3f" % cut)
os.chdir(HERE); lim = B["limit"]; os.makedirs("stems", exist_ok=True)
rest = sum(fx.values()) + sum(bed.values())
def out(n, x):
    p = 20 * np.log10(np.abs(x[:NE]).max()); y = lim(x)[:NE]; sf.write(n, np.round(np.clip(y, -1, 1 - 2 ** -23) * 2 ** 23) / 2 ** 23, SR, subtype="PCM_24"); print(n, "peak before limiter %.1f" % p)
out("s2-r1.wav", V["1"] + rest + mus); out("s2-r1-take2.wav", V["2"] + rest + mus); out("s2-r1-nomusic.wav", V["1"] + rest)
for n, x in {"voice-1": V["1"], "voice-2": V["2"], **{f"line-{k}-{n}": x for k, L in VL.items() for n, x in L.items()}, "effects": sum(fx.values()), "room": sum(bed.values()), "music-with-tail": mus, **{"fx-" + k: v for k, v in fx.items()}, **{"bed-" + k: v for k, v in bed.items()}}.items():
    sf.write(f"stems/{n}.wav", x.astype("float32"), SR, subtype="FLOAT")
print("scene 1 voice level", round(VS, 2), "| scene 2 voices", {k: round(lufs(x[:NE]), 2) for k, x in V.items()}, "| g", round(g, 2))
