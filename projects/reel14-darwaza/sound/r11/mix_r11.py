"""Reel 14 Darwaza r11 reel mix (BUILD-R11-BRIEF.md, 2026-12-08; mix_r10.py untouched): the r10 mix's own stems (voice,
scene: every scene mix exactly as r10) cut along video/r11/edl11.py, plus:
- A8: his two scene 4 lines move onto her chair shot as phone voice: "Mummy! Pahunch gaya!" (the direct take, now
  320-3300 Hz with the scene 5 saturation, matched to line B's level) at +0.4 s, her exhale, then "Aur haan, khaana bhi
  kha liya!" (already phone) as edl11.A8_*; the scene 3 tail crossfades into her room under the warm dip (the plane,
  the airport and the car go).
- A1: the hook's bloom swell moves 0.7 s earlier with the bloom; the floor's room loses 0.7 s after her wet breath.
- A6: the honk stays on the 01a cut (scene window after it); A7: "...ungli nahi hataunga!" plays whole over her close;
  A11: "aa rahi hoon!" and the echo's bell stay whole (the S5 > S6 dissolve's room tail goes).
- Scene 10's bell: as r10 to the cut to her face, then one faint far ring (the same chime train, its strike every
  1.24 s continued, low-passed 1.5 kHz, far, about 32 dB under the voices) through "Ji... aap kaun?" to the frame
  his hand slides off the switch (S10-13b), where it stops.
- Score v8 (build_score_v8.py, re-fitted on the r11 clock), ducked exactly as r10 (same depths, the same special
  ducks) on the r11 line clock; glue, limiter, hook gain and -14 LUFS loop as r10.
Run (repo root): .venv-voice/bin/python projects/reel14-darwaza/sound/r11/mix_r11.py
"""
import json, subprocess, sys
from pathlib import Path
import numpy as np
import soundfile as sf
from scipy.signal import butter, sosfilt, fftconvolve

P = Path("projects/reel14-darwaza/sound")
D = P / "r11"; (D / "stems").mkdir(parents=True, exist_ok=True)
sys.path.insert(0, str(P / "../video/r11")); import edl11 as E  # noqa: E402
sys.path.insert(0, str(P / "r10")); import lib10 as LB  # noqa: E402
SR, FPS = 48000, 30
J10 = json.load(open(P / "r10/reel-r10.json"))
G10 = 4.60                                       # r10 master gain (mix.log): the r10 stems are mix0 x db(G10)
END = E.NF11 / FPS; N = int(round(END * SR))
O10 = J10["offsets"]


def db(g): return 10 ** (g / 20)
def rdb(x): return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12)
def band(x, a, b): return sosfilt(butter(4, [a, b], "band", fs=SR, output="sos"), x)
def rd(p):
    x, sr = sf.read(p, always_2d=True); assert sr == SR, p
    return x


voice10 = rd(P / "r10/stems/voice.wav"); scene10 = rd(P / "r10/stems/scene.wav")
J4 = json.load(open(P / "s4/scene4-r8.json")); J3 = json.load(open(P / "s3/scene3-r7.json"))
S3_TRIM = 5.3 - J3["master_db"]; S4_TRIM = 5.3 - J4["master_db"]

# ---------------- scene 10: the faint bell (r10 clock, added before the cut) ----------------
J10s = json.load(open(P / "s10/scene10-r10.json")); T10 = J10s["times"]
craw = LB.load(str(P / "hook/src/fs-709948_3199363.mp3")); ce = np.abs(craw); c_on = int(np.argmax(ce > ce.max() * db(-24)))
chime = LB.fade(LB.hp(craw[c_on - int(0.002 * SR): int(2.86 * SR)], 180), 0.001, 0.35)
b0, b1 = E.BELL_FAINT
nb = int((b1 + 3.0) * SR); train = np.zeros(nb); tk = T10["press"]
while tk < b1:
    i = int(tk * SR); cc = chime[: nb - i]; train[i:i + len(cc)] += cc; tk += 1.24
far = LB.lp(LB.hp(train, 300), 1500, 2)
far = far + LB.wet(far, LB.make_ir(0.6, 0.9, 4000, 111), -6)
tt = np.arange(nb) / SR
env = np.clip((tt - b0) / 0.012, 0, 1) * np.clip((b1 - tt) / 0.010, 0, 1)        # in on the cut, dead on 13b
far = far * env
_lines10 = {l["line"]: l for l in J10["lines"]}
_ak = _lines10["s10 mummy-aap-kaun"]
_va = voice10[int(_ak["at"] * SR):int(_ak["end"] * SR)].mean(1); _va = _va[np.abs(_va) > 0.05 * np.abs(_va).max()]
V_AAP = rdb(_va)                                                                  # her line's level in the r10 stem
_pk = max(rdb(far[i:i + SR // 10]) for i in range(int(b0 * SR), int(b1 * SR) - SR // 10, SR // 20))
BELL_UNDER = 32.0
far = far * db(V_AAP - BELL_UNDER - _pk)                                        # its loudest 100 ms 32 dB under her line
i10 = int(O10["s10"] * SR)
scene10[i10:i10 + nb] += np.stack([far * 0.98, far], 1)[: len(scene10) - i10]

# ---------------- the cuts ----------------
XFV = {round(a, 3): 0.03 for a, _ in E.AUD_VOICE.values()}
XFS = {round(a, 3): 0.08 for a, _ in E.AUD_SCENE.values()}
XFS[round(E.AUD_SCENE["A13"][0], 3)] = 0.30                                      # S7 room > S8 hall under the dip
XFS[round(E.AUD_SCENE["A12"][0], 3)] = 0.06
voice = E.edl_audio(voice10, list(E.AUD_VOICE.values()), SR, N, xfs=XFV)
scene = E.edl_audio(scene10, list(E.AUD_SCENE.values()), SR, N, xfs=XFS)

# A1: the bloom swell 0.7 s earlier (the general cut is after it starts rising)
sw = rd(P / "hook/stems/r6/swell.wav") * db(G10)
a, b = E.SWELL_A1; i0, i1 = int(a * SR), int((b + 0.04) * SR)
k = np.arange(i0, i1); src = np.clip(k + int(0.7 * SR), 0, len(sw) - 1)
w = np.where(k < int((b - 0.04) * SR), 1.0, 1 - np.sin(np.clip((k / SR - (b - 0.04)) / 0.08, 0, 1) * np.pi / 2))
scene[i0:i1] += sw[src] * w[:, None]

# A8: her chair shot
HER = E.r10_to_r11_frame(E.HER) / FPS                                            # r11 s
s4vb = rd(P / "s4/stems/r8/voice-beta.wav") * db(S4_TRIM + G10); s4vm = rd(P / "s4/stems/r8/voice-mummy.wav") * db(S4_TRIM + G10)
t4 = J4["times"]
def cut(x, a, b, fi=0.01, fo=0.04):
    y = x[int(a * SR):int(b * SR)].copy(); n1, n2 = int(fi * SR), int(fo * SR)
    y[:n1] *= np.linspace(0, 1, n1)[:, None]; y[-n2:] *= np.linspace(1, 0, n2)[:, None]
    return y
def scale_to(y, ref_a, ref_b, src_a):
    """gain that puts this s4 stem take at the r10 voice stem's level (r10 also applied its voice peak control)"""
    r = voice10[int(ref_a * SR):int(ref_b * SR)].mean(1); s_ = s4vb[int(src_a * SR):int(src_a * SR) + len(r)].mean(1)
    return y * (np.sqrt(np.mean(r ** 2)) / (np.sqrt(np.mean(s_ ** 2)) + 1e-12))
lineA = cut(s4vb, t4["L"] - 0.05, t4["gaya_end"] + 0.12)
lineA = scale_to(lineA, O10["s4"] + t4["L"], O10["s4"] + t4["gaya_end"], t4["L"])
lineB = cut(s4vb, t4["aur"] - 0.05, t4["phone_end"] + 0.15)
lineB = scale_to(lineB, O10["s4"] + t4["aur"], O10["s4"] + t4["phone_end"], t4["aur"])
def phone(x):                                                                    # scene 5's far side of a call
    y = sosfilt(butter(4, [320, 3300], "band", fs=SR, output="sos"), x, axis=0)
    pk = np.abs(y).max(); return np.tanh(2.0 * y / pk) / np.tanh(2.0) * pk
def act_rms(y):
    m = y.mean(1); return np.sqrt(np.mean(m[np.abs(m) > 0.05 * np.abs(m).max()] ** 2))
lineA = phone(lineA); lineA = lineA * act_rms(lineB) / act_rms(lineA)
exhale = cut(s4vm, t4["exhale"] - 0.15, t4["exhale"] + 0.65, 0.02, 0.1)
iA, iB, iE = HER + E.A8_LINE_A_AT - 0.05, HER + (E.A8_LINE_B_K - 214) / FPS - 0.05, HER + (E.A8_EXHALE_K - 214) / FPS - 0.15
z0, z1 = int((HER - 0.25) * SR), int((HER + 7.0) * SR)
voice[z0:z1] = 0.0                                                               # r10's line B and exhale leave their old place
for y, t0 in ((lineA, iA), (exhale, iE), (lineB, iB)):
    i = int(t0 * SR); voice[i:i + len(y)] += y
s3sc = sum(rd(P / f"s3/stems/r7/{k_}.wav") for k_ in ("beds", "fx")) * db(S3_TRIM + G10)
s4sc = sum(rd(P / f"s4/stems/r8/{k_}.wav") for k_ in ("beds", "fx")) * db(S4_TRIM + G10)
DIP0 = E.r10_to_r11_frame(E.DIP_A8[0]) / FPS                                    # 41.5: the dip starts
ca, cb = int(DIP0 * SR), int((HER + 0.8) * SR)
tt = np.arange(ca, cb) / SR
o3 = tt + (O10["s4"] - DIP0) - O10["s3"]                                          # scene 3 local s (r10 clock)
o4 = tt - HER + t4["cut3"]                                                       # scene 4 local s: her shot
p3 = s3sc[np.clip((o3 * SR).astype(int), 0, len(s3sc) - 1)] * (o3 * SR < len(s3sc))[:, None]
p4 = s4sc[np.clip((o4 * SR).astype(int), 0, len(s4sc) - 1)]
wo = np.cos(np.clip((tt - DIP0) / 0.45, 0, 1) * np.pi / 2)[:, None]
wi = np.sin(np.clip((tt - (DIP0 + 0.1)) / 0.7, 0, 1) * np.pi / 2)[:, None]
scene[ca:cb] = p3 * wo + p4 * wi

# ---------------- every line on the r11 clock ----------------
LINES = []
for l in J10["lines"]:
    key = l["line"]
    if key == "s4 A":
        a_, b_ = HER + E.A8_LINE_A_AT, HER + E.A8_LINE_A_AT + (t4["gaya_end"] - t4["L"])
    elif key == "s4 B":
        a_, b_ = HER + (E.A8_LINE_B_K - 214) / FPS, HER + (E.A8_LINE_B_K - 214) / FPS + (t4["phone_end"] - t4["aur"])
    else:
        for wa, wb in E.AUD_VOICE.values():
            assert not (wa < l["end"] - 0.02 and l["at"] + 0.02 < wb), ("a cut inside a line", key, wa, wb)
        a_, b_ = E.t_aud(l["at"]), E.t_aud(l["end"])
    LINES.append((key, l["text"], a_, b_))

# ---------------- the duck (mix_r10.py's, on the r11 clock) ----------------
H_ = int(0.02 * SR)
vm = voice.mean(1)
e = np.array([np.sqrt(np.mean(vm[i:i + H_] ** 2)) + 1e-12 for i in range(0, N - H_, H_)])
edb = 20 * np.log10(e); act = edb > edb.max() - 30
speech_db = 20 * np.log10(np.sqrt(np.mean(e[act] ** 2)))
fr = np.arange(len(act)) * 0.02
on = act.copy(); idx = np.where(act)[0]
for a_, b_ in zip(idx[:-1], idx[1:]):
    if 1 < b_ - a_ <= int(2.0 / 0.02):
        on[a_:b_] = True
L = {k_: (a_, b_) for k_, _, a_, b_ in LINES}
L1e, LBs = L["s3 L1"][1], L["s3 LB"][0]
on[(fr > L1e + 0.05) & (fr < LBs - 0.15)] = False
on = np.convolve(on.astype(float), np.ones(15), "same") > 0
DEPTH = 5.0; d = DEPTH * on
LAa = L["s3 LA"][0]
d[(fr >= LAa - 0.23) & (fr <= L["s3 LA"][1] + 0.1)] = 7.0
for k_ in ("s3 LB", "s4 A", "s4 B", "s5 phone", "s9 phone1", "s9 phone2"):
    d[(fr >= L[k_][0] - 0.2) & (fr <= L[k_][1] + 0.1) & on] = 7.0
L3a, L3b = L["s3 L3"]
d[(fr >= L3a) & (fr <= L3b + 0.1) & on] = 8.0
look = int(0.4 / 0.02)
dl = np.array([d[i:i + look + 1].max() for i in range(len(d))])
nolook = (fr >= L3a - 0.6) & (fr < L3a); dl[nolook] = np.minimum(dl[nolook], d[nolook])
nolookA = (fr >= LAa - 0.9) & (fr < LAa - 0.23); dl[nolookA] = np.minimum(dl[nolookA], d[nolookA])
out = np.zeros_like(dl)
for i in range(len(dl)):
    prev = out[i - 1] if i else 0
    rel = DEPTH / 0.6 if L1e < fr[i] < LBs else DEPTH / 1.5
    v = max(dl[i], prev - rel * 0.02)
    if L3a <= fr[i] <= L3a + 0.6:
        v = min(v, prev + 8.0 / 0.5 * 0.02)
    if LAa - 0.23 <= fr[i] <= LAa + 0.15:
        v = min(v, prev + 7.0 / 0.35 * 0.02)
    out[i] = v
k = int(0.15 / 0.02); out = np.convolve(np.pad(out, k, mode="edge"), np.hanning(2 * k + 1) / np.hanning(2 * k + 1).sum(), "same")[k:-k]
t = np.arange(N) / SR
duck = np.interp(t, fr + 0.01, -out)

# ---------------- the score v8 ----------------
subprocess.run([str(Path(".venv-voice/bin/python")), str(P / "score/build_score_v8.py")], check=True, capture_output=True)
SJ = json.load(open(P / "score/score_v8.json"))
sc, sr = sf.read(P / "score/score_v8.wav", always_2d=True); assert sr == SR
sc = np.pad(sc, ((0, max(0, N - len(sc))), (0, 0)))[:N]
mgain = -2.0                                                                     # r10's music gain
music = sc * db(mgain) * db(duck)[:, None]


def write(path, a, sub="FLOAT"): sf.write(path, a, SR, subtype=sub)
def lufs(path):
    r = subprocess.run(["ffmpeg", "-nostats", "-i", str(path), "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    tail = r[r.rfind("Summary:"):]
    return float(tail.split("I:")[1].split("LUFS")[0]), float(tail.split("Peak:")[1].split("dBFS")[0])
def glue(pi, po):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(pi), "-af",
                    "acompressor=threshold=%f:ratio=2:attack=10:release=100:knee=2:makeup=1:detection=peak" % (10 ** (-9.0 / 20)),
                    "-c:a", "pcm_f32le", str(po)], check=True)
def limit(pi, po):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(pi), "-af",
                    "aresample=192000,alimiter=limit=0.8035:attack=1:release=150:asc=1:level=0:latency=1,aresample=48000",
                    "-c:a", "pcm_s24le", str(po)], check=True)


T_S6, T_S7 = E.t_aud(O10["s6"]), E.t_aud(O10["s7"])
HOOK_END = E.t_aud(6.2)                                                          # r10's 6.2-6.7 s glue ramp, now 5.5-6.0
mix0 = (scene + voice) / db(G10) + music
HOOK_GAIN = 4.3; gain = 4.6
for it in range(6):
    write(D / "_pre.wav", mix0 * db(gain)); glue(D / "_pre.wav", D / "_glue.wav")
    _gl, _ = sf.read(D / "_glue.wav", always_2d=True); _gl = np.pad(_gl, ((0, max(0, N - len(_gl))), (0, 0)))[:N]
    _w = np.clip((t - HOOK_END) / 0.5, 0, 1)
    _w = (_w * (1 - np.clip((t - (T_S6 - 0.08)) / 0.06, 0, 1) * np.clip((T_S7 + 0.012 - t) / 0.006, 0, 1)))[:, None]
    write(D / "_glue.wav", (1 - _w) * mix0 * db(HOOK_GAIN) + _w * _gl); limit(D / "_glue.wav", D / "_lim.wav")
    I, TP = lufs(D / "_lim.wav")
    print("  gain %+.2f dB > %.2f LUFS, true peak %.2f dBTP" % (gain, I, TP), flush=True)
    if abs(I + 14.0) < 0.15:
        break
    gain += -14.0 - I
lim, _ = sf.read(D / "_lim.wav", always_2d=True); glued, _ = sf.read(D / "_glue.wav", always_2d=True)
write(D / "reel-r11.wav", lim[:N], "PCM_24")
for f_ in ("_pre.wav", "_lim.wav", "_glue.wav"):
    (D / f_).unlink()
gk = db(gain - G10)
write(D / "stems/music.wav", music * db(gain)); write(D / "stems/voice.wav", voice * gk); write(D / "stems/scene.wav", scene * gk)

# ---------------- checks ----------------
m1 = music.mean(1) * db(gain); s1 = scene.mean(1) * gk; v1 = voice.mean(1) * gk
lines = []
for key, text, a_, b_ in LINES:
    sa, sb = int(a_ * SR), int(b_ * SR)
    vs = v1[sa:sb]; vact = vs[np.abs(vs) > 0.05 * np.abs(vs).max()]
    vdb = rdb(vact); mm = m1[sa:sb]; ss = s1[sa:sb]
    env_ = np.array([rdb(mm[j:j + SR // 10]) for j in range(0, len(mm) - SR // 10, SR // 10)])
    lines.append(dict(line=key, text=text, at=round(a_, 3), end=round(b_, 3), voice_db=round(vdb, 1),
                      music_under=round(vdb - rdb(mm), 1), scene_under=round(vdb - rdb(ss), 1),
                      phone_band_snr=round(rdb(band(vs, 300, 3400)) - rdb(band(mm + ss, 300, 3400)), 1),
                      music_100ms_max_step=round(float(np.max(np.abs(np.diff(env_)))) if len(env_) > 1 else 0.0, 1)))
# the faint bell vs the voices (r11 clock): its loudest 100 ms vs her "Ji... aap kaun?"
fb0, fb1 = E.t_aud(O10["s10"] + b0), E.t_aud(O10["s10"] + b1)
farbus = np.zeros(N); _ = None
ak = next(x for x in lines if x["line"] == "s10 mummy-aap-kaun")
bell_rel = round(float(_pk + (V_AAP - BELL_UNDER - _pk) - V_AAP), 1)
# loudest 100 ms of the scene bus between "aap kaun" and the hand (bell + the thinned lane), vs her line
sc_pk = max(rdb(s1[i:i + SR // 10]) for i in range(int(ak["at"] * SR), int(ak["end"] * SR), SR // 20))
meta = dict(version="r11 reel mix (BUILD-R11-BRIEF.md)", length_s=round(END, 3), frames=E.NF11, master_gain_db=round(gain, 2),
            hook_gain_db=HOOK_GAIN, lufs=I, true_peak_dbtp=TP, music_gain_db=mgain, speech_rms_db=round(float(speech_db + gain - G10), 1),
            offsets_r11=dict(s2=round(E.t_aud(O10["s2"]), 3), s3=round(E.t_aud(O10["s3"]), 3), s4_dip=round(DIP0, 3), her=round(HER, 3),
                             s5=round(E.t_aud(O10["s5"]), 3), s6=round(T_S6, 3), s7=round(T_S7, 3), s8=round(E.t_aud(O10["s8"]), 3),
                             s9=round(E.t_aud(O10["s9"]), 3), s10=round(E.t_aud(O10["s10"]), 3), end=round(END, 3)),
            windows=dict(voice=E.AUD_VOICE, scene=E.AUD_SCENE, swell_a1=E.SWELL_A1),
            faint_bell=dict(r11=[round(fb0, 3), round(fb1, 3)], loudest_100ms_vs_aap_kaun_db=-BELL_UNDER,
                            scene_bus_loudest_100ms_under_aap_kaun_db=round(ak["voice_db"] - sc_pk, 1)),
            lines=lines, score=dict(file="score/score_v8.wav", clock=SJ["clock"], v8=SJ["v8"]["layer_x_cuts_r10"]),
            files=dict(mix="reel-r11.wav", stems=["stems/music.wav", "stems/voice.wav", "stems/scene.wav"]))
json.dump(meta, open(D / "reel-r11.json", "w"), indent=1)
print({k_: v for k_, v in meta.items() if k_ not in ("lines", "score", "windows")})
for r in lines:
    print(r)
