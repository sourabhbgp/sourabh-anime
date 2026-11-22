"""Darwaza v3b audio gates (run after mix_v3b.py; a copy of gates_v3.py on the v3b files): loudness and true peak (also after AAC), max short-term, clicks, edges,
dropouts, digital silence, mono fold-down per scene, phone-band voice margin per line, her speech level spread, music over
the room where it should be heard (300 Hz to 4 kHz), silences where the story wants them, the bell against the bansuri's E."""
import json, re, subprocess, numpy as np
SR = 48000
T = json.load(open("timing-v3b.json")); B = T["beats"]; END = T["length"]
def load(p, ch=2, af=None, a=None, d=None):
    cmd = ["ffmpeg", "-v", "error"] + (["-ss", str(a), "-t", str(d)] if a is not None else []) + ["-i", p] + (["-af", af] if af else []) + ["-ac", str(ch), "-ar", str(SR), "-f", "f32le", "-"]
    x = np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, np.float32).astype(np.float64)
    return x.reshape(-1, ch) if ch > 1 else x
def lufs(p, af=""):
    e = subprocess.run(["ffmpeg", "-i", p, "-af", (af + "," if af else "") + "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    s = e[e.rfind("Summary"):]
    I = float(re.search(r"I:\s+(-?[\d.]+)", s)[1]); tp = float(re.search(r"Peak:\s+(-?[\d.]+)", s)[1])
    M = max(float(v) for v in re.findall(r"S:\s*(-?[\d.]+)", e) if float(v) > -120)
    return I, tp, M
rms = lambda x: 20 * np.log10(np.sqrt(np.mean(np.asarray(x) ** 2)) + 1e-12)
ix = lambda t: int(round(t * SR))
fails = []
def check(ok, msg):
    print(("  ok   " if ok else "  FAIL ") + msg)
    if not ok: fails.append(msg)
f = "darwaza-v3b-mix.wav"
print(f"== {f} ({END:.2f} s)")
I, tp, smax = lufs(f)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f, "-c:a", "aac", "-b:a", "192k", "/tmp/_v3b_aac.m4a"])
I2, tp2, _ = lufs("/tmp/_v3b_aac.m4a")
check(abs(I + 14) <= 0.5 and tp <= -1.5, f"integrated {I:.1f} LUFS (target -14), true peak {tp:.1f} dBTP, max short-term {smax:.1f}")
sm = np.array([float(v) for v in re.findall(r"S:\s*(-?[\d.]+)", subprocess.run(["ffmpeg", "-i", f, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr)])
print(f"         loudest 3 s window ends at about {np.argmax(sm) * 0.1:.1f} s")
check(tp2 <= -1.0 and smax <= -10.0, f"after AAC 192k: {I2:.1f} LUFS, true peak {tp2:.1f} dBTP (<= -1.0); short-term max {smax:.1f} (<= -10)")
mix = load(f); m = mix.mean(1)
d2 = np.abs(np.diff(m, 2)); loc = np.sqrt(np.convolve(m ** 2, np.ones(480) / 480, "same"))[1:-1] + 1e-4
clk = np.flatnonzero(d2 > 40 * loc)
check(len(clk) == 0, f"clicks: {len(clk)} {np.unique(np.round(clk / SR, 2))[:12]}")
es, ee = np.abs(m[0]), rms(m[-960:])
check(es < 0.01 and ee < -60, f"edges: first sample {20 * np.log10(es + 1e-12):.1f} dBFS (the bell's front edge follows in 6 ms), last 20 ms {ee:.1f} dB")
fr = 480; e = 20 * np.log10(np.sqrt(np.mean(m[: len(m) // fr * fr].reshape(-1, fr) ** 2, 1)) + 1e-12)
designed = [B["box_trip"], B["air"][0], B["air"][1], B["black"], B["ring_cut"], B["light_dies"] + 0.3] + [B["thud2"]]
drop = [i * fr / SR for i in range(5, len(e) - 5) if e[i] < e[i - 5] - 18 and e[i] < e[i + 5] - 18 and not any(abs(i * fr / SR - d) < 0.35 for d in designed)]
vv = load("stems-v3b/voice.wav", 1); ve = 20 * np.log10(np.sqrt(np.mean(vv[: len(vv) // fr * fr].reshape(-1, fr) ** 2, 1)) + 1e-12)
def in_take(t):
    k = round(t * SR / fr); return ve[k] < max(ve[k - 5], ve[min(len(ve) - 1, k + 5)]) - 18
real = [t for t in drop if not in_take(t)]
check(len(real) == 0, f"dropouts (dips of 18 dB inside 0.1 s) not in a voice take or a designed cut: {[round(x, 2) for x in real[:12]]}")
check(int(np.sum(e[: -int(0.5 * SR / fr)] < -90)) == 0, f"digital silence frames before the last 0.5 s: {int(np.sum(e[: -int(0.5 * SR / fr)] < -90))}")
worst, wsc = 0, ""
for sc in T["scenes"]:
    s_ = mix[ix(sc["start"]):ix(sc["end"])]; st = 10 * np.log10(np.mean(s_ ** 2)); mo = 10 * np.log10(np.mean(s_.mean(1) ** 2))
    if st - mo > worst: worst, wsc = st - mo, sc["id"]
check(worst < 3.0, f"mono fold-down: worst loss per scene {worst:.1f} dB ({wsc}); more than 3 dB = phase cancelling")
Im = lufs(f, "pan=mono|c0=0.5*c0+0.5*c1")[0]
check(abs((Im + 3.0) - I) < 1.0, f"mono fold-down integrated {Im:.1f} LUFS vs stereo {I:.1f} (a centred mix folds to -3.0 by the 0.5+0.5 sum; within 1 dB of that)")
PH = "pan=mono|c0=0.5*c0+0.5*c1,highpass=f=500:p=2,lowpass=f=8000:p=2,equalizer=f=6000:t=q:w=1.5:g=4"
v = load("stems-v3b/voice.wav", 1, PH)
rest = sum(load(f"stems-v3b/{n}.wav", 1, PH) for n in ("room", "sfx", "music"))
FAR = {"F1": 3.0, "E3": 5.0, "E1try": 4.0, "E3laugh": 5.0}       # far, through a door, a breath: a lower bar, still over the rest
for L in T["lines"]:
    a, b = ix(L["start"]), ix(L["end"]); fr2 = 2400
    if b - a < 2 * fr2: continue
    vv_, rr = v[a:b][: (b - a) // fr2 * fr2].reshape(-1, fr2), rest[a:b][: (b - a) // fr2 * fr2].reshape(-1, fr2)
    ve_ = 10 * np.log10(np.mean(vv_ ** 2, 1) + 1e-12); re_ = 10 * np.log10(np.mean(rr ** 2, 1) + 1e-12)
    act = ve_ > ve_.max() - 20; mg = ve_[act] - re_[act]; bar = FAR.get(L["id"], 8.0)
    check(np.percentile(mg, 10) > bar, f"phone: {L['id']:7} voice over everything else: 10th pct {np.percentile(mg, 10):5.1f} dB (bar {bar}), median {np.median(mg):5.1f}  | {L['text'][:44]}")
# her close lines: the same speech level (spread)
def seg_lufs(ids):
    x = load("stems-v3b/voice.wav"); out = {}
    for L in T["lines"]:
        if L["id"] in ids:
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "/tmp/_v3bs.wav"], input=x[ix(L["start"]):ix(L["end"])].astype(np.float32).tobytes())
            e_ = subprocess.run(["ffmpeg", "-i", "/tmp/_v3bs.wav", "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
            out[L["id"]] = float(re.findall(r"I:\s+(-?[\d.]+)", e_)[-1])
    return out
close = seg_lufs(["H", "S1a", "S1b", "S1e", "S2b", "S2e", "S3b", "E1", "E2"])
sp = max(close.values()) - min(close.values())
check(sp <= 4.0, f"her close lines' loudness spread {sp:.1f} LU (<= 4): " + ", ".join(f"{k} {v:.1f}" for k, v in close.items()))
# music over the room where it should be heard (300 Hz to 4 kHz), and silent where the story wants none
BP = "pan=mono|c0=0.5*c0+0.5*c1,highpass=f=300:p=2,lowpass=f=4000:p=2"
mb, rb = load("stems-v3b/music.wav", 1, BP), load("stems-v3b/room.wav", 1, BP)
cues = {c["id"]: c for c in T["music"]["cues"]}
want = {"S1 her palm on the shut door": (B["door_shut"] + 0.3, T["scenes"][2]["start"] - 0.1), "S3a alone": (T["scenes"][3]["start"] + 1.0, T["scenes"][3]["end"] - 0.3),
        "S3b her hope (the wait)": (T["scenes"][4]["end"] - 2.2, B["light_dies"] - 0.2), "E2 the return, very soft": (T["scenes"][7]["start"] + 0.5, T["scenes"][7]["start"] + 4.0),
        "E3 the naap opens": (B["M_widest"] + 0.3, B["M_widest"] + 2.0), "E3 the zoom out": (B["M_widest"] + 3.0, B["bell7"]),
        "black: the last note": (B["black"] + 0.1, END - 0.6)}
for nm, (a, b) in want.items():
    d = rms(mb[ix(a):ix(b)]) - rms(rb[ix(a):ix(b)])
    check(d > 3, f"music over the room, {nm} {a:6.2f} to {b:6.2f}: {d:+5.1f} dB")
sil = {"the hook (no music)": (0, T["scenes"][1]["start"]), "the floor and the call (no music)": (B["light_dies"] + 0.4, cues["M2"]["reel"][0] - 0.05)}
for nm, (a, b) in sil.items():
    lv = rms(load("stems-v3b/music.wav", 1)[ix(a):ix(b)]); check(lv < -80, f"music in {nm} {a:.2f} to {b:.2f}: {lv:.1f} dBFS")
print("== levels against her speech level (full band, stems)")
vs = load("stems-v3b/voice.wav", 1); spk = np.median([rms(vs[ix(L["start"]):ix(L["end"])]) for L in T["lines"] if L["id"] in close])
rm, mu, fx = load("stems-v3b/room.wav", 1), load("stems-v3b/music.wav", 1), load("stems-v3b/sfx.wav", 1)
for sc in T["scenes"]:
    print(f"   room {sc['id']:4} {rms(rm[ix(sc['start']):ix(sc['end'])]) - spk:6.1f} dB under speech   music {rms(mu[ix(sc['start']):ix(sc['end'])]) - spk:6.1f}")
for L in T["lines"]:
    print(f"   music under {L['id']:7} {rms(mu[ix(L['start']):ix(L['end'])]) - rms(vs[ix(L['start']):ix(L['end'])]):6.1f} dB")
vpk = 20 * np.log10(np.abs(vs).max())
for k in ["bell1", "chair_h", "box_trip", "knock", "glasses", "body", "door_shut", "bell3", "bell4", "bell5", "plate_fingers", "box_out", "latch1", "chime", "comb", "plate2", "bell6", "thud2", "box_out2", "bell7", "bell8", "pat3"]:
    t = B[k] if not isinstance(B[k], list) else B[k][0]; seg = fx[ix(t - 0.03):ix(t + 0.35)]
    if not seg.size: print(f'   {k}: {t} outside'); continue
    print(f"   {k:14} {t:7.2f}  peak {20 * np.log10(np.abs(seg).max() + 1e-9) - vpk:6.1f} dB vs voice peak")
pk1 = 20 * np.log10(np.abs(m[: ix(0.3)]).max())
check(pk1 > -6.0, f"BELL 1 on frame 0: first 0.3 s peak {pk1:.1f} dBFS (about -3 asked)")
# the bell against E: its partials, retuned
x = load("sfx/src/bell-709948-E.wav", 1)
def notes(seg):
    sp_ = np.abs(np.fft.rfft(seg * np.hanning(len(seg)), 8 * len(seg))); fq = np.fft.rfftfreq(8 * len(seg), 1 / SR); mk = (fq > 150) & (fq < 3000)
    out = []
    for i in np.argsort(sp_[mk])[::-1]:
        fz = fq[mk][i]
        if all(abs(fz - p) > 30 for p in out): out.append(fz)
        if len(out) >= 3: break
    return out
names = "C C# D D# E F F# G G# A A# B".split()
def nn(fz): n = 12 * np.log2(fz / 440) + 69; r = int(round(n)); return f"{names[r % 12]}{r // 12 - 1}{(n - r) * 100:+.0f}c", names[r % 12], abs(n - r) * 100
ding, dong = notes(x[ix(0.92):ix(1.32)])[0], notes(x[ix(1.45):ix(1.85)])[0]
raga = {"E", "F", "G#", "A", "B", "C", "D#"}
dn, dgn = nn(ding), nn(dong)
check(dn[1] in raga and dgn[1] in raga and dn[2] < 25 and dgn[2] < 25, f"bell vs the bansuri in E (raga Bhairav E F G# A B C D#): ding {ding:.0f} Hz {dn[0]}, dong {dong:.0f} Hz {dgn[0]}")
print("\nRESULT:", "PASS" if not fails else f"{len(fails)} FAIL(S)")
