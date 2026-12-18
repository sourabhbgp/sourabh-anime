"""Reel 16 hook + scene 1, round 7 sound (round 6 without the pat): 29.80 s, one music (Schubert). Run from sound/s1r7:
uv run --no-project --python 3.12 --with numpy,scipy,soundfile,pyloudnorm python build_r7.py
Uses ../s1/mix_s1_r2.py (placing and room), ../s1/stems-* (round 3) and the music functions of ../music/build_music.py; changes none of them. All times: cues-r7.json."""
import os, sys, json, contextlib, io
HERE = os.path.dirname(os.path.abspath(__file__)); Q = json.load(open(f"{HERE}/cues-r7.json")); FX = Q["effects"]; A0 = sys.argv[1:]; sys.argv = sys.argv[:1]
M = {}; os.chdir(f"{HERE}/../s1"); s = open("mix_s1_r2.py").read()
with contextlib.redirect_stdout(io.StringIO()): exec(s[:s.index("assert len(cut) == NE")], M)   # round 2's own code: gives hit(), the stems and the gain
np, sf, SR, g, hit, st = M["np"], M["sf"], M["SR"], M["g"], M["hit"], M["st"]; db = M["db"]
NE, T0 = round(25.8 * SR), 4.0; fit = lambda x, n: np.vstack([x[:n], np.zeros((max(0, n - len(x)), 2))]); smp = lambda t: int(round((t - T0) * SR)); ONE = round(.2 * SR)
late = lambda x: fit(np.vstack([np.zeros((ONE, 2)), x]), NE)                                      # round 3 + 0.20 s
def ramp(a, b, up=True):
    q = np.clip((np.arange(NE) / SR + T0 - a) / (b - a), 0, 1); return (np.sin(q * np.pi / 2) if up else np.cos(q * np.pi / 2))[:, None]
# ---- voices: round 3, 0.20 s later
v = st["voice"].copy(); v[smp(25.50):] = 0; v = late(v + sf.read("stems-r3/last-1.wav")[0])
# ---- effects: the old ones 0.20 s later, the spoon of the way in re-placed, three small new ones. hit() works in round 3 time, so new time - 0.2
ks = ("breath", "laugh", "paper", "ball", "batoff", "slide"); G = db(g); n = lambda t: t - 0.2
spoon = hit("fs-181716.mp3", .55, 1.06, n(FX["spoon_1"]), -15, 400, 6000, .3, -12, o=.15) + hit("fs-181716.mp3", 1.69, 2.20, n(FX["spoon_2"]), -16, 400, 6000, .3, -12, o=.2) + hit("fs-181716.mp3", 2.41, 2.95, 7.80, -13, 400, 6000, .35, -12, o=.2)
new = {"fingers": hit("fs-802602.mp3", 8.23, 8.36, n(FX["fingers_on_grip"]) - .02, -20, 250, 5000, .05, -12, i=.02, o=.05, soft=6),
       "toe": hit("fs-802602.mp3", 14.86, 15.02, n(FX["toe_on_rug"]) - .05, -21.5, 120, 2500, -.1, -16, i=.05, o=.08),
       "papa-grip": hit("fs-802602.mp3", .03, .30, n(FX["papa_on_grip"]) - .02, -20, 200, 2500, .1, -14, i=.02, o=.08)}
fx = late(sum(st[k] for k in ks) + (spoon + sum(new.values())) * G) + fit(st["buzz-tail"], NE)
# ---- room: the hook's room runs on; then changes to the stretch of round 3 + 0.20 s. The street comes in with the gold light
a, b = FX["evening_in"]; bed = fit(st["hall"], NE) * ramp(*FX["hall_change"], False) + late(st["hall"]) * ramp(*FX["hall_change"]) + late(st["street"]) * ramp(a, b) ** 2
os.chdir(f"{HERE}/../music"); B = {}; s = open("build_music.py").read().split('if __name__')[0].replace('json.load(open("cues.json"))', "Q"); B["Q"] = Q; exec(s, B)
assert NE == B["NE"]; V = B["pl"].Meter(SR).integrated_loudness(v); hook = sf.read("../s1/hook-plus-s1-r3.wav", dtype="int32")[0][:4 * SR]; os.chdir(HERE)
for k, x in (("voice", v), ("effects", fx), ("room", bed), ("new-sounds", late(sum(new.values()) * G))): sf.write(f"stems/{k}.wav", x.astype("float32"), SR, subtype="FLOAT")
print("voice level", round(V, 2))
for k in A0 or list(Q["options"]):
    os.chdir(f"{HERE}/../music"); y, log = B["music"](Q["options"][k]); os.chdir(HERE); z = B["ride"](y, V, Q["options"][k]); mix = v + fx + bed + z[:NE]; out = B["limit"](mix)
    print("option", k, log, "| peak before limiter %.1f" % (20 * np.log10(np.abs(mix).max())))
    s24 = (np.round(np.clip(out, -1, 1 - 2 ** -23) * 2 ** 23) * 256).astype(np.int32)
    sf.write(f"hook-plus-s1-r7.wav", np.vstack([hook, s24]), SR, subtype="PCM_24"); sf.write(f"stems/music-with-tail.wav", z, SR, subtype="PCM_24")
