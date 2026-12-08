"""Reel 14 Darwaza r10 reel mix (BUILD-R10-BRIEF.md, 2026-12-08; mix_r9.py untouched): r9 to the end of scene 7's
hold unchanged (same stems, ducks, glue, limiter), then scene 8 (s8/mix_s8_r10.py), scene 9 (s9/mix_s9_r10.py) and
scene 10 (s10/mix_s10_r10.py), each trimmed to the 5.3 dB master as scenes 3 to 7, and score v7 (scene 7 > 8 into her
memory theme, silent from the S8 > S9 dissolve to his first sob, the peak on the last picture). Phone lines of scene 9
get the 7 dB duck as scene 5's phone line.
  .venv-voice/bin/python projects/reel14-darwaza/sound/r10/mix_r10.py --s2 6.733333 --s3 18.333333 --s4 46.6 \
      --s5 60.8 --s6 81.466667 --s7 88.666667 --s8 96.6 --s9 112.1 --s10 132.2 --end 185.6
r9 docstring follows:
Reel 14 Darwaza r9 reel mix (BUILD-R9-BRIEF.md, 2026-12-05; mix_r8.py untouched): r8 to the end of scene 4
unchanged (same stems, ducks, glue, limiter, -14 LUFS), then scene 5 (s5/mix_s5_r9.py stems, trimmed to the 5.3 dB
master as scenes 3 and 4), scene 6 (s6/mix_s6_r9.py: the hook's own r6 stems for the echo and v7c's own mix for the
outside, both at the hook gain with no glue, as the hook), scene 7 (s7/mix_s7_r9.py) and score v6 (continued through
scene 5, silent through scene 6, back softly under her smile in scene 7).
  .venv-voice/bin/python projects/reel14-darwaza/sound/r9/mix_r9.py --s2 6.733333 --s3 18.333333 --s4 46.6 \
      --s5 60.8 --s6 81.466667 --s7 88.666667 --end 97.6
r8 docstring follows:
Reel 14 Darwaza r8 reel mix (BUILD-R8-BRIEF.md #10 #11, 2026-12-05; mix_r7.py untouched). r7 logic with the scene 4
r8 stems (mix_s4_r8.py: shot 1 2 s shorter, the new phone line "Aur haan, khaana bhi kha liya!") and score v5 (one
rest-to-rest skip in scene 4 so her shots keep their phrases). Same ducks, glue, limiter and -14 LUFS target.
  .venv-voice/bin/python projects/reel14-darwaza/sound/r8/mix_r8.py --s2 6.733333 --s3 18.333333 --s4 46.6 --end 61.8
r7 docstring follows:
Reel 14 Darwaza r7 reel mix (BUILD-R7-BRIEF.md, qa-r6-audio.md minors #1-#3, 2026-12-05; mix_r6.py untouched).
r6 logic with: scene 2/3/4 r7 stems (bolt on the new cut; thumps 6 dB down; scene 4 +0.4 s flight), score v4 (P3 swell
from its real attack, one slow fall into the time jump), the LA duck with no look-ahead ramped 7 dB over 20.20-20.55,
and a glue compressor (2:1, 10/100 ms, peak, threshold --glue dBFS) before the limiter. Prints the glue and limiter
gain reduction (pass: glued peak <= +1.1 dBFS and limiter <= 3 dB after 6.7 s).
  .venv-voice/bin/python projects/reel14-darwaza/sound/r7/mix_r7.py --s2 6.733 --s3 18.333 --s4 46.6 --end <s>
r6 docstring follows:
Reel 14 Darwaza r6 reel mix (FIX-R6-SOUND-BRIEF.md, 2026-12-05): hook + scene 2 + time jump + scene 3 + scene 4,
the score (score_v3, rebuilt here from the same offsets) ducked under every line, the scene sound on top, one
limiter, -14 LUFS. The builder owns the clock: pass the final scene offsets (reel seconds of each scene's t = 0).
  hook  sound/hook/stems/r6/ (mix_hook_r6.py, 202 frames, master 4.70)   at 0
  s2    sound/s2/stems/r6/   (mix_s2_r6.py, 348 frames + 1.0 s fade)     at --s2   (default 6.733 = 202 f)
  s3    sound/s3/stems/r6/   (mix_s3_r6.py; t = 0 the S2-04b > b1 fade)  at --s3   (default s2 + 11.600 = 348 f)
        trimmed to r3's master (5.3 dB) as r4 did, so the dialogue sits as before
  s4    sound/s4/stems/r6/   (mix_s4_r6.py; t = 0 the S3 > S4 dissolve)  at --s4   (default s3 + scene 3 "out")
  end   --end (default s4 + scene 4 end + 1.0 s dissolve to black)
Run from the repo root:
  .venv-voice/bin/python projects/reel14-darwaza/sound/r6/mix_r6.py --s2 6.733 --s3 18.333 --s4 46.583 --end 63.317
Writes sound/r6/reel-r6.wav, stems/ (music, voice, scene), reel-r6.json (offsets, levels, lines, dip table, checks).
Ducks (reviews/qa-r5b-audio.md): 5 dB under every line (measured 15-18 under speech), 0.4 s look-ahead, back over 1.5 s;
#3 "Mummy, flight chhoot jayegi!" 7 dB; #4 the tease (L3) 8 dB starting ON its first syllable over 0.5 s (no look-ahead).
The breath catch (#9) is gone. Then: .venv-voice/bin/python projects/reel14-darwaza/sound/r6/measure_r6.py (Whisper).
"""
import argparse, json, subprocess
from pathlib import Path
import numpy as np
import soundfile as sf
from scipy.signal import butter, sosfilt

P = Path("projects/reel14-darwaza/sound")
D = P / "r10"; (D / "stems").mkdir(parents=True, exist_ok=True)
SR, FPS = 48000, 30
J3 = json.load(open(P / "s3/scene3-r7.json")); J4 = json.load(open(P / "s4/scene4-r8.json"))
J2 = json.load(open(P / "s2/scene2-r7.json")); JH = json.load(open(P / "hook/hook-r6.json"))
ap = argparse.ArgumentParser()
ap.add_argument("--s2", type=float, default=202 / FPS)
ap.add_argument("--s3", type=float, default=None)
ap.add_argument("--s4", type=float, default=None)
ap.add_argument("--end", type=float, default=None)
ap.add_argument("--s5", type=float, required=True); ap.add_argument("--s6", type=float, required=True); ap.add_argument("--s7", type=float, required=True)
ap.add_argument("--s8", type=float, required=True); ap.add_argument("--s9", type=float, required=True); ap.add_argument("--s10", type=float, required=True)
ap.add_argument("--glue", type=float, default=-9.0, help="glue compressor threshold, dBFS (after the master gain)")
ap.add_argument("--vcrest", type=float, default=12.0); ap.add_argument("--attack", type=float, default=10.0); ap.add_argument("--ratio", type=float, default=2.0)
A = ap.parse_args()
GLUE_DB = A.glue
ap_ = None
T_S2 = A.s2
T_S3 = A.s3 if A.s3 is not None else T_S2 + 348 / FPS
T_S4 = A.s4 if A.s4 is not None else T_S3 + J3["times"]["out"]
END = A.end if A.end is not None else T_S4 + J4["picture_end_s"] + J4["tail_s"]
N = int(round(END * SR))
S3_TRIM = 5.3 - J3["master_db"]; S4_TRIM = 5.3 - J4["master_db"]
J5 = json.load(open(P / "s5/scene5-r9.json")); J6 = json.load(open(P / "s6/scene6-r9.json")); J7 = json.load(open(P / "s7/scene7-r9.json"))
T_S5, T_S6, T_S7 = A.s5, A.s6, A.s7
S5_TRIM = 5.3 - J5["master_db"]; S7_TRIM = 5.3 - J7["master_db"]
J8 = json.load(open(P / "s8/scene8-r10.json")); J9 = json.load(open(P / "s9/scene9-r10.json")); J10 = json.load(open(P / "s10/scene10-r10.json"))
T_S8, T_S9, T_S10 = A.s8, A.s9, A.s10
S8_TRIM = 5.3 - J8["master_db"]; S9_TRIM = 5.3 - J9["master_db"]; S10_TRIM = 5.3 - J10["master_db"]


def db(g): return 10 ** (g / 20)
def rdb(x): return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12)
def band(x, a, b): return sosfilt(butter(4, [a, b], "band", fs=SR, output="sos"), x)


def put(bus, x, t):
    i = int(round(t * SR)); n = min(len(x), N - i)
    if n > 0: bus[i:i + n] += x[:n]


def st(path):
    x, sr = sf.read(path, always_2d=True); assert sr == SR, path
    return x


scene = np.zeros((N, 2)); voice = np.zeros((N, 2))
for k in ("bell", "beds", "fx", "swell"):
    put(scene, st(P / f"hook/stems/r6/{k}.wav"), 0.0)
put(voice, st(P / "hook/stems/r6/voice.wav"), 0.0)
for k in ("bell", "beds", "fx", "swell"):
    put(scene, st(P / f"s2/stems/r7/{k}.wav"), T_S2)
put(voice, st(P / "s2/stems/r7/voice.wav"), T_S2)
for k in ("beds", "fx"):
    put(scene, st(P / f"s3/stems/r7/{k}.wav") * db(S3_TRIM), T_S3)
for k in ("voice-mummy", "voice-beta"):
    put(voice, st(P / f"s3/stems/r7/{k}.wav") * db(S3_TRIM), T_S3)
for k in ("beds", "fx"):
    put(scene, st(P / f"s4/stems/r8/{k}.wav") * db(S4_TRIM), T_S4)
for k in ("voice-mummy", "voice-beta"):
    put(voice, st(P / f"s4/stems/r8/{k}.wav") * db(S4_TRIM), T_S4)
for k in ("beds", "fx"):
    put(scene, st(P / f"s5/stems/r9/{k}.wav") * db(S5_TRIM), T_S5)
for k in ("voice-mummy", "voice-beta"):
    put(voice, st(P / f"s5/stems/r9/{k}.wav") * db(S5_TRIM), T_S5)
put(voice, st(P / "s6/stems/r9/hook-voice.wav"), T_S6)                 # the hook echo: hook r6 stems, as the hook
for k in ("hook-scene", "outside"):
    put(scene, st(P / f"s6/stems/r9/{k}.wav"), T_S6)
put(scene, st(P / "s7/stems/r9/beds.wav") * db(S7_TRIM), T_S7)
put(voice, st(P / "s7/stems/r9/voice-mummy.wav") * db(S7_TRIM - 3.5), T_S7)   # the aged clip normalises 3.5-4 dB hot: level with her other lines
for sc_, tr_, t_, vs_ in (("s8", S8_TRIM, T_S8, ("voice-mummy", "voice-boy")), ("s9", S9_TRIM, T_S9, ("voice-mummy", "voice-beta")),
                          ("s10", S10_TRIM, T_S10, ("voice-mummy", "voice-beta"))):
    for k in ("beds", "fx"):
        put(scene, st(P / f"{sc_}/stems/r10/{k}.wav") * db(tr_), t_)
    for k in vs_:
        put(voice, st(P / f"{sc_}/stems/r10/{k}.wav") * db(tr_), t_)

# ---- r7 (qa-r6 #1): voice-only peak control, so consonant peaks do not drive the bus limiter (music and room stay) ----
from scipy.ndimage import maximum_filter1d, minimum_filter1d
_e = np.abs(voice).max(1)
_vh = int(0.02 * SR); _ve = np.array([np.sqrt(np.mean(_e[i:i + _vh] ** 2)) for i in range(0, N - _vh, _vh)])
_vdb = 20 * np.log10(_ve + 1e-12); _sp = 20 * np.log10(np.sqrt(np.mean(_ve[_vdb > _vdb.max() - 30] ** 2)))
VCREST = A.vcrest                                                   # peaks held to speech RMS + VCREST dB
_thr = db(_sp + VCREST)
_la = int(0.004 * SR)
_pk = maximum_filter1d(_e, 2 * _la + 1)                              # 4 ms look-ahead (centred)
_g = np.minimum(1.0, _thr / (_pk + 1e-12))
_g = minimum_filter1d(_g, 2 * _la + 1)
_rel = np.exp(-1 / (0.08 * SR)); _gs = _g.copy()
for i in range(1, N):                                                # 80 ms release
    _gs[i] = min(_g[i], _gs[i - 1] * _rel + (1 - _rel) * _g[i]) if _g[i] > _gs[i - 1] else _g[i]
VPC_MAX = float(-20 * np.log10(_gs.min()))
voice = voice * _gs[:, None]
print("voice peak control: thr speech %+.1f dB, max %.1f dB, %.2f %% of samples under 1 dB" % (VCREST, VPC_MAX, 100 * np.mean(_gs < db(-1))))

# ---- every line on the reel clock (for the ducks and the checks) ----
t3, t4 = J3["times"], J4["times"]
LINES = [
    ("hook", "aa rahi hoon!", JH["lines"][0]["words"][0], JH["lines"][0]["words"][1]),
    ("s2", "Ghanti tod doge kya! Ungli hatao!", T_S2 + J2["sounds"]["line"] if "sounds" in J2 else T_S2 + 2.20, T_S2 + 4.86),
    ("s3 LA", "Mummy, flight chhoot jayegi!", T_S3 + t3["LA"], T_S3 + t3["LA_end"]),
    ("s3 L1", "Beta, ek baar gale toh...", T_S3 + t3["L1"], T_S3 + t3["L1_end"]),
    ("s3 LB", "Pahunch ke phone karta hoon.", T_S3 + t3["LB"], T_S3 + t3["LB_end"]),
    ("s3 L3", "Aaoge toh ghanti aaram se bajana!", T_S3 + t3["L3"], T_S3 + t3["L3_end"]),
    ("s3 L4a", "(laugh) Bilkul nahi!", T_S3 + t3["L4"], T_S3 + t3["wide"]),
    ("s3 L4b", "Jab tak daantogi nahi, ungli nahi hataunga!", T_S3 + t3["wide"], T_S3 + t3["L4_end"]),
    ("s4 A", "Mummy! Pahunch gaya!", T_S4 + t4["L"], T_S4 + t4["gaya_end"]),
    ("s4 B", "Aur haan, khaana bhi kha liya!", T_S4 + t4["aur"], T_S4 + t4["phone_end"]),
] + [(l["key"], l["text"], T_S5 + l["at"], T_S5 + l["end"]) for l in J5["lines"]] \
  + [(l["key"], l["text"], T_S6 + l["at"], T_S6 + l["end"]) for l in J6["lines"]] \
  + [(l["key"], l["text"], T_S7 + l["at"], T_S7 + l["end"]) for l in J7["lines"]] \
  + [(l["key"], l["text"], T_S8 + l["at"], T_S8 + l["end"]) for l in J8["lines"]] \
  + [(l["key"], l["text"], T_S9 + l["at"], T_S9 + l["end"]) for l in J9["lines"]] \
  + [(l["key"], l["text"], T_S10 + l["at"], T_S10 + l["end"]) for l in J10["lines"]]

# ---- speech activity (lines and laughs; the hook breaths sit under -30 so they do not count) ----
H = int(0.02 * SR)
vm = voice.mean(1)
e = np.array([np.sqrt(np.mean(vm[i:i + H] ** 2)) + 1e-12 for i in range(0, N - H, H)])
edb = 20 * np.log10(e)
act = edb > edb.max() - 30
speech_db = 20 * np.log10(np.sqrt(np.mean(e[act] ** 2)))
fr = np.arange(len(act)) * 0.02
on = act.copy()
idx = np.where(act)[0]
for a, b in zip(idx[:-1], idx[1:]):
    if 1 < b - a <= int(2.0 / 0.02):
        on[a:b] = True
L1e = T_S3 + J3["times"]["L1_end"]; LBs = T_S3 + J3["times"]["LB"]
on[(fr > L1e + 0.05) & (fr < LBs - 0.15)] = False                                  # #2: her arms open: the score comes up
on = np.convolve(on.astype(float), np.ones(15), "same") > 0
DEPTH = 5.0
d = DEPTH * on
L = {k: (a, b) for k, _, a, b in LINES}
LAa = L["s3 LA"][0]
d[(fr >= LAa - 0.23) & (fr <= L["s3 LA"][1] + 0.1)] = 7.0                            # r7 (qa-r6 #3): from 20.20, ramped below
for k_ in ("s3 LB", "s4 A", "s4 B", "s5 phone", "s9 phone1", "s9 phone2"):                                               # measured 11.5-13.4 under at 5 dB
    d[(fr >= L[k_][0] - 0.2) & (fr <= L[k_][1] + 0.1) & on] = 7.0
L3a, L3b = L["s3 L3"]
d[(fr >= L3a) & (fr <= L3b + 0.1) & on] = 8.0                                     # #4
look = int(0.4 / 0.02)
dl = np.array([d[i:i + look + 1].max() for i in range(len(d))])
nolook = (fr >= L3a - 0.6) & (fr < L3a)                                            # #4: no look-ahead into the tease
dl[nolook] = np.minimum(dl[nolook], d[nolook])
nolookA = (fr >= LAa - 0.9) & (fr < LAa - 0.23)                                    # r7: no look-ahead into "flight"
dl[nolookA] = np.minimum(dl[nolookA], d[nolookA])
out = np.zeros_like(dl)
for i in range(len(dl)):
    prev = out[i - 1] if i else 0
    rel = DEPTH / 0.6 if L1e < fr[i] < LBs else DEPTH / 1.5                          # #2: quick release on 02f
    v = max(dl[i], prev - rel * 0.02)
    if L3a <= fr[i] <= L3a + 0.6:                                                    # #4: 8 dB over 0.5 s from the word
        v = min(v, prev + 8.0 / 0.5 * 0.02)
    if LAa - 0.23 <= fr[i] <= LAa + 0.15:                                           # r7: 7 dB over 0.35 s (20.20-20.55)
        v = min(v, prev + 7.0 / 0.35 * 0.02)
    out[i] = v
k = int(0.15 / 0.02); out = np.convolve(np.pad(out, k, mode="edge"), np.hanning(2 * k + 1) / np.hanning(2 * k + 1).sum(), "same")[k:-k]
t = np.arange(N) / SR
duck = np.interp(t, fr + 0.01, -out)

# ---- the score: rebuilt from the same offsets, 0 dB contour sections 8 dB under the dialogue level ----
subprocess.run([str(Path(".venv-voice/bin/python")), str(P / "score/build_score_v7.py"), "--s8", str(T_S8), "--s9", str(T_S9), "--s10", str(T_S10), "--s2", str(T_S2), "--s3", str(T_S3),
                "--s4", str(T_S4), "--s5", str(T_S5), "--s6", str(T_S6), "--s7", str(T_S7), "--end", str(END)], check=True, capture_output=True)
SJ = json.load(open(P / "score/score_v7.json"))
sc, sr = sf.read(P / "score/score_v7.wav", always_2d=True); assert sr == SR
sc = np.pad(sc, ((0, max(0, N - len(sc))), (0, 0)))[:N]
ref = sc[int((T_S3 + 0.17) * SR):int((T_S3 + 2.0) * SR)].mean(1)
ref_db = rdb(ref) - SJ["ref_correction_db"]        # r7: score v4 rise 2 falls earlier; keep v3's music level
LIFT = 1.3                     # r4's 2.8 gave 6.4 dB under speech in gaps (rule about 8)
mgain = speech_db - 8.0 - ref_db + LIFT
MGAIN_AUTO = mgain
mgain = -2.0                   # r9: r8's music gain (the stems sit at the same absolute level), so scenes 1-4 keep r8's balance
music = sc * db(mgain) * db(duck)[:, None]


def write(path, a, sub="FLOAT"):
    sf.write(path, a, SR, subtype=sub)


def lufs(path):
    r = subprocess.run(["ffmpeg", "-nostats", "-i", str(path), "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    tail = r[r.rfind("Summary:"):]
    return float(tail.split("I:")[1].split("LUFS")[0]), float(tail.split("Peak:")[1].split("dBFS")[0])


ap2 = None


def glue(pi, po):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(pi), "-af",
                    "acompressor=threshold=%f:ratio=%g:attack=%g:release=100:knee=2:makeup=1:detection=peak" % (10 ** (GLUE_DB / 20), A.ratio, A.attack),
                    "-c:a", "pcm_f32le", str(po)], check=True)


def limit(pi, po):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(pi), "-af",
                    "aresample=192000,alimiter=limit=0.8035:attack=1:release=150:asc=1:level=0:latency=1,aresample=48000",
                    "-c:a", "pcm_s24le", str(po)], check=True)


mix0 = scene + voice + music
HOOK_GAIN = 4.3                # r6 master gain: the approved hook goes into the limiter exactly as in r6
gain = 4.3
for it in range(6):
    write(D / "_pre.wav", mix0 * db(gain)); glue(D / "_pre.wav", D / "_glue.wav")
    _gl, _ = sf.read(D / "_glue.wav", always_2d=True); _gl = np.pad(_gl, ((0, max(0, N - len(_gl))), (0, 0)))[:N]
    _tw = np.arange(N) / SR
    _w = np.clip((_tw - 6.2) / 0.5, 0, 1)                                 # the approved hook: r6's gain, no glue
    _w = (_w * (1 - np.clip((_tw - (T_S6 - 0.08)) / 0.06, 0, 1) * np.clip((T_S7 + 0.012 - _tw) / 0.006, 0, 1)))[:, None]   # r9: scene 6 too
    write(D / "_glue.wav", (1 - _w) * mix0 * db(HOOK_GAIN) + _w * _gl); limit(D / "_glue.wav", D / "_lim.wav")
    I, TP = lufs(D / "_lim.wav")
    print("  gain %+.2f dB > %.2f LUFS, true peak %.2f dBTP" % (gain, I, TP))
    if abs(I + 14.0) < 0.15:
        break
    gain += -14.0 - I
lim, _ = sf.read(D / "_lim.wav", always_2d=True); glued, _ = sf.read(D / "_glue.wav", always_2d=True)
write(D / "reel-r10.wav", lim[:N], "PCM_24")
(D / "_pre.wav").unlink(); (D / "_lim.wav").unlink(); (D / "_glue.wav").unlink()
write(D / "stems/music.wav", music * db(gain)); write(D / "stems/voice.wav", voice * db(gain))
write(D / "stems/scene.wav", scene * db(gain))
pre_peak = 20 * np.log10(np.abs(mix0 * db(gain)).max())
HK_END = 6.7
W10 = SR // 100
def pk10(a): n = len(a) // W10; return 20 * np.log10(np.abs(a[:n * W10]).max(1).reshape(n, W10).max(1) + 1e-9)
gp, lp_ = pk10(glued[:N]), pk10(lim[:N]); gr = gp - lp_; t10 = np.arange(len(gr)) / 100
pre_peak_after_hook = float(gp[t10 >= HK_END].max())
gr_after_hook = float(gr[t10 >= HK_END].max()); gr_at = float(t10[t10 >= HK_END][np.argmax(gr[t10 >= HK_END])])
raw_pk = pk10((mix0 * db(gain)).max(1) if False else np.abs(mix0 * db(gain)).max(1)[:, None]); glue_gr = raw_pk[:len(gp)] - gp
_bad = [(round(float(x), 2), round(float(g_), 1)) for x, g_ in zip(t10, gr) if x >= HK_END and g_ > 3.0]
print("limiter > 3 dB after 6.7 s (t, dB):", _bad[:40])
print("glue: max %.1f dB at %.2f s; after 6.7 s: glued peak %.1f dBFS, limiter max %.1f dB at %.2f s" % (glue_gr.max(), np.argmax(glue_gr) / 100, pre_peak_after_hook, gr_after_hook, gr_at))

# ---- checks ----
m1 = music.mean(1) * db(gain); s1 = scene.mean(1) * db(gain); v1 = voice.mean(1) * db(gain)
sp_level = speech_db + gain
l1 = np.array([rdb(m1[i * SR:(i + 1) * SR]) for i in range(int(END))])
lo, hi = T_S2 + 2.0, END - 1.2
rows = []
for i in range(int(END)):
    c = i + 0.5
    if c < lo or c > hi:
        continue
    nb = l1[max(int(lo), i - 5):min(int(hi), i + 6)]
    sp = on[int(i / 0.02):int((i + 1) / 0.02)].mean()
    rows.append(dict(sec=f"{i}-{i + 1}", music_db=round(float(l1[i]), 1), median10=round(float(np.median(nb)), 1),
                     dip=round(float(np.median(nb) - l1[i]), 1), speech_share=round(float(sp), 2),
                     duck_db=round(float(duck[int(c * SR)]), 1)))
lines = []
for key, text, a, b in LINES:
    sa, sb = int(a * SR), int(b * SR)
    vs = v1[sa:sb]; vact = vs[np.abs(vs) > 0.05 * np.abs(vs).max()]
    vdb = rdb(vact)
    mm = m1[sa:sb]; ss = s1[sa:sb]
    vpb, rpb = rdb(band(vs, 300, 3400)), rdb(band(mm + ss, 300, 3400))
    env = np.array([rdb(mm[j:j + SR // 10]) for j in range(0, len(mm) - SR // 10, SR // 10)])
    lines.append(dict(line=key, text=text, at=round(a, 3), end=round(b, 3), voice_db=round(vdb, 1),
                      music_under=round(vdb - rdb(mm), 1), scene_under=round(vdb - rdb(ss), 1),
                      phone_band_snr=round(vpb - rpb, 1),
                      music_100ms_max_step=round(float(np.max(np.abs(np.diff(env)))) if len(env) > 1 else 0.0, 1)))
# music over the scene bed in 300 Hz-4 kHz (issue 2 windows and the scene 4 holds)
mb, sb_ = band(m1, 300, 4000), band(s1, 300, 4000)
def over(a, b): return round(rdb(mb[int(a * SR):int(b * SR)]) - rdb(sb_[int(a * SR):int(b * SR)]), 1)
WIN = {"S3 arms open (02f, no line)": (T_S3 + t3["L1_end"] + 0.1, T_S3 + t3["s02b"]),
       "S3 empty step to slam": (T_S3 + t3["s03a"], T_S3 + t3["cab_door"]),
       "S3 05c hold": (T_S3 + t3["s05c"], T_S3 + t3["out"]),
       "S4 plane (1)": (T_S4 + 0.4, T_S4 + t4["d1b"][0]), "S4 flight (1b)": (T_S4 + t4["d1b"][1], T_S4 + t4["cut2"]),
       "S4 her silent relief": (T_S4 + t4["cut3"], T_S4 + t4["aur"]),
       "S4 relief hold": (T_S4 + t4["mat_end"], T_S4 + t4["end"]),
       "S5 waiting (shot 1)": (T_S5 + 1.0, T_S5 + 2.2), "S5 screen + next evening hold": (T_S5 + J5["times"]["cut5"], T_S5 + J5["times"]["dis56"]),
       "S7 hold": (T_S7 + J7["times"]["line_end"], T_S7 + J7["times"]["end"]),
       "S8 trunk + face (no line)": (T_S8 + 1.0, T_S8 + 4.0), "S8 her hold": (T_S8 + J8["times"]["hold"], T_S8 + J8["times"]["end"]),
       "S10 bow (sobs)": (T_S10 + J10["times"]["sobs"] + 2.0, T_S10 + J10["times"]["s15_pallu"]),
       "S10 lane look": (T_S10 + J10["times"]["s16_lane"], T_S10 + J10["times"]["s17_last"]),
       "S10 last picture": (T_S10 + J10["times"]["s17_last"], T_S10 + J10["times"]["fade"])}
music_over_scene = {k: dict(window=[round(a, 2), round(b, 2)], music_over_scene_db=over(a, b)) for k, (a, b) in WIN.items()}
sp_on = [rdb(m1[int(a * SR):int((a + 0.02) * SR)]) for a in fr[act] if a < END - 0.02]
gap_mask = ~on & (fr > T_S2 + 2) & (fr < END - 1.2)
mus_gap = [rdb(m1[int(a * SR):int((a + 0.02) * SR)]) for a in fr[gap_mask]]
meta = dict(version="r10 reel mix (BUILD-R10-BRIEF.md)", glue=dict(threshold_dbfs=GLUE_DB, ratio=A.ratio, attack_ms=A.attack, release_ms=100, max_gr_db=round(float(glue_gr.max()), 1)), voice_peak_control=dict(over_speech_rms_db=A.vcrest, max_gr_db=round(VPC_MAX, 1)), limiter_after_hook=dict(glued_peak_dbfs=round(pre_peak_after_hook, 1), max_gr_db=round(gr_after_hook, 1), at=round(gr_at, 2)), length_s=round(END, 3), frames=int(round(END * FPS)),
            offsets=dict(hook=0.0, s2=round(T_S2, 3), s3=round(T_S3, 3), s4=round(T_S4, 3), s5=round(T_S5, 3), s6=round(T_S6, 3), s7=round(T_S7, 3), s8=round(T_S8, 3), s9=round(T_S9, 3), s10=round(T_S10, 3), end=round(END, 3)),
            trims_db=dict(s3=round(S3_TRIM, 2), s4=round(S4_TRIM, 2), s5=round(S5_TRIM, 2), s7=round(S7_TRIM, 2), s8=round(S8_TRIM, 2), s9=round(S9_TRIM, 2), s10=round(S10_TRIM, 2)), master_gain_db=round(gain, 2),
            pre_limiter_peak_dbfs=round(float(pre_peak), 1), lufs=I, true_peak_dbtp=TP,
            speech_rms_db=round(float(sp_level), 1), music_gain_db=round(float(mgain), 1),
            music_under_speech_db=round(float(sp_level - np.median(sp_on)), 1),
            music_in_gaps_under_speech_db=round(float(sp_level - np.median(mus_gap)), 1),
            lines=lines, music_over_scene_300_4k=music_over_scene,
            worst_dip=max(rows, key=lambda r: r["dip"]), dip_table=rows, score=dict(file="score/score_v7.wav",
            clock=SJ["clock"], splices=SJ["splice"]),
            files=dict(mix="reel-r10.wav", stems=["stems/music.wav", "stems/voice.wav", "stems/scene.wav"]))
json.dump(meta, open(D / "reel-r10.json", "w"), indent=1)
print({k: v for k, v in meta.items() if k not in ("dip_table", "lines", "music_over_scene_300_4k", "score")})
for r in lines: print(r)
for k_, v in music_over_scene.items(): print(k_, v)
