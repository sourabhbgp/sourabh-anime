"""Reel 16 scene 2 sound, 7.90 s. Run from sound/s2:
uv run --no-project --python 3.12 --with numpy,scipy,soundfile,pyloudnorm python build_s2.py
All times are in cues-s2.json (scene seconds). Uses the code of ../s1/mix_s1_r2.py (room, levels) and ../music/build_music.py (music); changes nothing there."""
import os, sys, json, contextlib, io
HERE = os.path.dirname(os.path.abspath(__file__)); Q = json.load(open(f"{HERE}/cues-s2.json")); sys.argv = sys.argv[:1]; F0 = Q["film_start"]; LEN = Q["length"]
M = {}; os.chdir(f"{HERE}/../s1"); s = open("mix_s1_r2.py").read()
with contextlib.redirect_stdout(io.StringIO()): exec(s[:s.index("assert len(cut) == NE")], M)
np, sf, SR, g, db, filt, fade, load, pan, room, tame, comp, lufs, sosfiltfilt, butter = (M[k] for k in "np sf SR g db filt fade load pan room tame comp lufs sosfiltfilt butter".split())
hall0, rf, cutp, chain, kb, SP = M["st"]["hall"], M["rf"], M["cutp"], M["chain"], M["kb"], M["SPEECH"]; G = db(g)
NE, TL = round(LEN * SR), 4.0; N = NE + round(TL * SR)                                             # stems run 4 s on
V1, V2 = "../voice/s1/takes/", "../voice/s2/takes/"; os.chdir(f"{HERE}/..")
def put(x, t): y = np.zeros(N); i = round(t * SR); x = x[:N - i]; y[i:i + len(x)] = x; return y
def env(*p): t, v = zip(*p); return db(np.interp(np.arange(N) / SR, t, v))
def piece(f, a, b, i=.005, o=.03): return fade(load(f, a, b), i, o)
peak = lambda x, sec=.1: np.sqrt(np.convolve(x ** 2, np.ones(int(sec * SR)) / int(sec * SR), "same").max())
def at(x, t, lev, sec=.1): return put(x * db(SP + lev) / peak(x, sec), t)                           # loudest `sec` of it, dB against speech
# ---- Mummy: one take; every word group brought near one level (the softness of "mannat hai" is in the voice, but it must be heard)
PER = {"sirf": (.05, -19, None), "tumhare": (.30, -15, 7500), "mannat": (.30, -15, 7500)}             # on screen, then off screen near right
def mummy(k):
    T = Q["takes"][k]; out = 0
    for n, (a, b, t) in T["parts"].items():
        y = filt(put(piece(V2 + T["file"], a, b, .012, .04), t), 85, "high"); y *= db(SP - lufs(y)); y = tame(comp(y, SP + 1), SP + 14); y *= db(SP - lufs(y) + Q["line_level_dB"][n])
        p, w, top = PER[n]; out = out + pan(room(filt(y, top, "low", 1) if top else y, w), p)
    return out
# ---- breaths
inh = piece(V2 + "breath-mum-1.mp3", .04, .84, .18, .28); inh = filt(filt(inh, 450, "high"), 4500, "low")
mm = piece(V2 + "breath-mum-1.mp3", 1.14, 1.50, .05, .12); mm = mm + filt(filt(mm, 350, "high"), 3000, "low") * db(8)      # its upper tones lifted, or a phone loses it
boy = filt(filt(piece(V1 + "r2-breath-2.mp3", 2.94, 3.28, .06, .12), 200, "high"), 3000, "low")
breath = pan(room(at(inh, Q["breath_in"], -5), -20), .05); hum = pan(room(at(mm, Q["mmm"], -6), -19), .05); by = pan(room(at(boy, Q["boy_breath"], -14), -18), -.15)
# ---- Papa's throat (off left), the laugh: near, 8 dB down under her words, dull and far after them
thr = pan(room(filt(at(filt(piece(V2 + "papa-1.mp3", .03, .53, .004, .05), 100, "high"), Q["papa_throat"], -5), 7000, "low", 1), -13), -.35)
L = Q["laugh"]; LF = Q["laugh_far"]
def lg(f, segs, lev, p):
    x = sum(put(piece(V2 + f, a, b, .01, .06), t) for a, b, t in segs); x = filt(x, 120, "high"); x = tame(x * db(SP + lev - lufs(x)), SP + lev + 12)
    near = pan(room(x, -14), p); far = pan(room(filt(x, 2600, "low", 1) * db(-6), -11), p); q = np.interp(np.arange(N) / SR, [0, 5.3, 6.2, 99], [0, 0, 1, 1])[:, None]; return near * np.sqrt(1 - q) + far * np.sqrt(q)
laugh = lg("papa-3.mp3", [(2.06, 3.98, L)], -4, .25) + lg("papa-2.mp3", [(2.10, 2.94, LF)], -5, .25) + lg("sis-2.mp3", [(3.48, 3.84, L + .16), (4.23, 5.20, L + .62), (5.28, 5.66, LF + .14)], -7, .1)
laugh = laugh * env((0, 0), (L + .16, 0), (L + .30, -8), (5.45, -8), (6.36, -3), (7.1, -4), (7.5, -14), (7.75, -60), (99, -60))[:, None]
# ---- bangles: one real ring; clock: real ticks, off right as in the hook, very soft
ban = pan(room(at(filt(filt(piece("s2/src/175435_3263046-hq.mp3", 18.65, 19.10, .001, .15), 700, "high"), 9000, "low", 1), Q["bangles"], -13, .03), -16), .1)
def tick(i): return filt(filt(piece("hook/src/clock-tick.mp3", *[(.975, 1.135), (.475, .635)][i % 2], .002, .08), 1200, "high"), 8000, "low")
ck = pan(room(sum(at(tick(i), t, -17 + 1.5 * i, .03) for i, t in enumerate(Q["clock"])), -8), .35)
# ---- room: scene 1's own room recording runs on (its next stretch); the street too, but further off: another evening
n0 = round(25.6 * SR); long = chain([cutp(24.0, 32.5), cutp(.5, 12.0), cutp(23.0, 32.4)[::-1].copy(), cutp(.5, 12.0)[::-1].copy()]); sl = M["np"].sqrt(np.convolve(np.pad(long ** 2, 2 * SR, "reflect"), np.ones(4 * SR) / (4 * SR), "same")[2 * SR:-2 * SR])
hall = (long * sl[0] / sl * kb * db(2))[n0:n0 + N]; assert len(hall) == N
h0 = hall0.mean(1)[n0:n0 + SR // 2]; print("room runs on: scene 1's last stretch against ours over 0.5 s, difference %.1f dB below it" % (20 * np.log10(np.sqrt(np.mean(h0 ** 2)) / (np.sqrt(np.mean((h0 - hall[:SR // 2]) ** 2)) + 1e-12))))
stf = lambda a, d: filt(filt(load("s1/src/fs-686846.mp3", a, a + d), 180, "high", 4), 1400, "low")
r = stf(315, 26.6); k = db(SP - 30) / np.sqrt(np.mean(r ** 2)); x = stf(313, 27.6 + N / SR)[round(27.6 * SR):][:N] * k; x = np.pad(x, (0, N - len(x))); d = filt(x, 900, "low"); w = np.clip(np.arange(N) / SR / .4, 0, 1)
street = pan((x * (1 - w) + d * w) * env((0, -3), (.4, -7), (99, -7)), -.2)
fx = {"breath-in": breath, "mmm": hum, "papa-throat": thr, "bangles": ban, "laugh": laugh, "boy-breath": by, "clock": ck}; fx = {n: v * G for n, v in fx.items()}; bed = pan(hall, 0) + street * G
# ---- music: scene 1's own cue file, one more join, one more stretch; so it is the same unbroken performance up to the join
S1 = json.load(open(os.path.join(HERE, Q["s1_cues"]))); o = S1["options"]["2"]; m = Q["music_segment"]; S1 = {**S1, "shift_s": 0.0, "scene_end": F0 + LEN, "music_tail_s": TL}
o["segments"] = o["segments"] + [{"src": m["src"], "film": round(F0 + m["at"], 4), "xf": m["xf"]}]
S1["level"] = [p for p in S1["level"] if p[0] < F0 - .01] + [[F0 + t, v] for t, v in Q["music_level_under_voice_dB"]]
o["trim"] = [p for p in o["trim"] if p[0] < F0] + [[F0 + t, x] for t, x in Q["music_trim_dB"]]
os.chdir(f"{HERE}/../music"); B = {"Q": S1}; exec(open("build_music.py").read().split('if __name__')[0].replace('json.load(open("cues.json"))', "Q"), B)
V = B["pl"].Meter(SR).integrated_loudness(sf.read(os.path.join(HERE, Q["s1_voice_stem"]), always_2d=True)[0]); y, log = B["music"](o); z = B["ride"](y, V, o); os.chdir(f"{HERE}/..")
v = {k: mummy(k) * G for k in Q["takes"]}; rest = sum(fx.values()) + bed; os.chdir(HERE)
c = round((F0 - 4.0) * SR); old = sf.read(Q["s1_music_stem"])[0]; e = slice(c - SR // 10, c); q = np.sqrt(np.mean(old[e] ** 2) / np.mean(z[e] ** 2)); cor = np.corrcoef(old[e].mean(1), z[e].mean(1))[0, 1]
mus = z[c:c + N] * (1 + (q - 1) * np.clip(1 - np.arange(N) / SR, 0, 1))[:, None]; print("music joins (file s, film s, speed)", log, "| last 0.1 s of scene 1's music: same notes %.4f, level step %.2f dB (ramped away over 1 s)" % (cor, 20 * np.log10(q)))
lim = B["limit"]; out = lambda n, x: (sf.write(n, np.round(np.clip(lim(x)[:NE], -1, 1 - 2 ** -23) * 2 ** 23) / 2 ** 23, SR, subtype="PCM_24"), print(n, "peak before limiter %.1f" % (20 * np.log10(np.abs(x[:NE]).max()))))
out("s2-r1-nomusic.wav", v["1"] + rest); out("s2-r1-m2.wav", v["1"] + rest + mus); out("s2-r1-m2-take2.wav", v["2"] + rest + mus)
for n, x in {"voice-1": v["1"], "voice-2": v["2"], "room": bed, "music-2-with-tail": mus, **fx}.items(): sf.write(f"stems/{n}.wav", x.astype("float32"), SR, subtype="FLOAT")
print("scene 1 voice level", round(V, 2), "| scene 2 voice", {k: round(lufs(x[:NE]), 2) for k, x in v.items()})
