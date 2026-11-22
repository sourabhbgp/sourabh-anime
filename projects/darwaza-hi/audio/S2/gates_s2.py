"""Scene 2 audio gates (run after mix_s2.py): loudness and true peak (also after AAC), max short-term, clicks, edges,
dropouts, digital silence, mono fold-down per shot, phone-band voice margin per line, music over the beds where it should
be heard (300 Hz to 4 kHz), layer levels against speech, and the Scene 1 join (clicks at the splices, speech level)."""
import json, re, subprocess, numpy as np
SR = 48000
T = json.load(open("timing.json")); R0 = T["file_starts_at"]; B = T["beats"]
S1T = json.load(open("../S1/timing.json"))
def load(p, ch=2, af=None):
    cmd = ["ffmpeg", "-v", "error", "-i", p] + (["-af", af] if af else []) + ["-ac", str(ch), "-ar", str(SR), "-f", "f32le", "-"]
    x = np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, np.float32)
    return x.reshape(-1, ch) if ch > 1 else x
def lufs(p, af=""):
    e = subprocess.run(["ffmpeg", "-i", p, "-af", (af + "," if af else "") + "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    s = e[e.rfind("Summary"):]
    I = float(re.search(r"I:\s+(-?[\d.]+)", s)[1]); tp = float(re.search(r"Peak:\s+(-?[\d.]+)", s)[1])
    M = max(float(v) for v in re.findall(r"S:\s*(-?[\d.]+)", e) if float(v) > -120)
    return I, tp, M
rms = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12)
ix = lambda t: int(round((t - R0) * SR))
fails = []
def check(ok, msg):
    print(("  ok   " if ok else "  FAIL ") + msg)
    if not ok: fails.append(msg)
S1_I = lufs("../S1/S1-mix.wav")[0]

f, mus = "S2-mix.wav", "stems/music.wav"
print(f"== {f}")
I, tp, smax = lufs(f)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f, "-c:a", "aac", "-b:a", "192k", "/tmp/_s2_aac.m4a"])
I2, tp2, _ = lufs("/tmp/_s2_aac.m4a")
check(abs(I - S1_I) <= 1.5 and tp <= -1.5, f"integrated {I:.1f} LUFS (Scene 1: {S1_I:.1f}; a quieter scene by design, her voice at Scene 1's level; the reel master gets loudnorm -14), true peak {tp:.1f} dBTP, max short-term {smax:.1f}")
check(tp2 <= -1.0 and smax <= -9.0, f"after AAC: {I2:.1f} LUFS, true peak {tp2:.1f} dBTP (<= -1.0); short-term max {smax:.1f} (<= about -10)")
mix = load(f); m = mix.mean(1)
d2 = np.abs(np.diff(m, 2)); loc = np.sqrt(np.convolve(m ** 2, np.ones(480) / 480, "same"))[1:-1] + 1e-4
clk = np.flatnonzero(d2 > 40 * loc)
check(len(clk) == 0, f"clicks: {len(clk)} {np.unique(np.round(clk / SR + R0, 2))[:10]}")
es, ee = rms(m[:480]), rms(m[-480:])
check(ee < -60, f"edges: start {es:.1f} dB (Scene 1's tail continues here, by design), end {ee:.1f} dB")
fr = 480; e = 20 * np.log10(np.sqrt(np.mean(m[: len(m) // fr * fr].reshape(-1, fr) ** 2, 1)) + 1e-12)
designed = [B["call_drop"]]
drop = [i * fr / SR + R0 for i in range(5, len(e) - 5) if e[i] < e[i - 5] - 18 and e[i] < e[i + 5] - 18
        and not any(abs(i * fr / SR + R0 - d) < 0.3 for d in designed)]
vv = load("stems/voice.wav", 1); ve = 20 * np.log10(np.sqrt(np.mean(vv[: len(vv) // fr * fr].reshape(-1, fr) ** 2, 1)) + 1e-12)
def in_take(t):
    k = round((t - R0) * SR / fr); return ve[k] < max(ve[k - 5], ve[min(len(ve) - 1, k + 5)]) - 18
real = [t for t in drop if not in_take(t)]
check(len(real) == 0, f"dropouts (dips of 18 dB inside 0.1 s) not in the voice take itself: {[round(x, 2) for x in real[:10]]} (performance stops: {[round(x, 2) for x in drop if x not in real]})")
check(int(np.sum(e[:-30] < -90)) == 0, f"digital silence frames: {int(np.sum(e[:-30] < -90))}")
cuts = T["cuts_planned_from_audio"]; worst = 0
for k, (a, b) in cuts.items():
    s = mix[ix(a):ix(b)]; st = 10 * np.log10(np.mean(s ** 2)); mo = 10 * np.log10(np.mean(s.mean(1) ** 2)); worst = max(worst, st - mo)
check(worst < 3.5, f"mono fold-down: worst loss per shot {worst:.1f} dB (3 dB = uncorrelated stereo width; more = phase cancelling)")
PH = "pan=mono|c0=0.5*c0+0.5*c1,highpass=f=500:p=2,lowpass=f=8000:p=2"
v = load("stems/voice.wav", 1, PH)
rest = sum(load(f"stems/{n}.wav", 1, PH) for n in ("beds", "fx", "subjective")) + load(mus, 1, PH)
for L in T["lines"]:
    a, b = ix(L["start"]), ix(L["end"]); fr = 2400
    vv_, rr = v[a:b][: (b - a) // fr * fr].reshape(-1, fr), rest[a:b][: (b - a) // fr * fr].reshape(-1, fr)
    ve_ = 10 * np.log10(np.mean(vv_ ** 2, 1) + 1e-12); re_ = 10 * np.log10(np.mean(rr ** 2, 1) + 1e-12)
    act = ve_ > ve_.max() - 20
    mg = ve_[act] - re_[act]
    check(np.percentile(mg, 10) > 8, f"phone: {L['id']:6} ({L['voice']:16}) voice over everything else (50 ms voiced frames): 10th pct {np.percentile(mg, 10):5.1f} dB, median {np.median(mg):5.1f} dB")
# the theme where it should be heard, over the beds (300 Hz to 4 kHz)
BP = "pan=mono|c0=0.5*c0+0.5*c1,highpass=f=300:p=2,lowpass=f=4000:p=2"
mb, bb = load(mus, 1, BP), load("stems/beds.wav", 1, BP)
want = {"the hug's HOLD (one warm note)": (B["hold_hug"][0] + 0.1, B["hold_hug"][1]),
        "rung two opens (the sparse notes)": (B["dissolve2"][1], B["answer"]),
        "the unopened box (one high note)": (B["hold_box"][0] + 0.1, B["hold_box"][1])}
for nm, (a, b) in want.items():
    d = rms(mb[ix(a):ix(b)]) - rms(bb[ix(a):ix(b)])
    check(d > 0, f"music over beds, {nm} {a:5.1f} to {b:5.1f}: {d:5.1f} dB")
none = {"the thermometer HOLD (near silence by design)": B["hold_therm"], "the dead line HOLD (no music by design)": B["hold_phone"]}
for nm, (a, b) in none.items():
    print(f"         music in {nm}: {rms(mb[ix(a):ix(b)]):6.1f} dBFS")

print("== levels against speech (full band, stems)")
vs = load("stems/voice.wav", 1); sp = np.median([rms(vs[ix(L["start"]):ix(L["end"])]) for L in T["lines"]])
bd = load("stems/beds.wav", 1); mu = load("stems/music.wav", 1); fx = load("stems/fx.wav", 1)
for nm, (a, b) in {"rung one, inside (S2-01)": (B["dissolve"][1], B["cut_s2_02"]), "rung one, door open (S2-04)": (B["cut_s2_04"] + 0.3, B["cut_s2_05"]),
                   "rung two, inside (S2-07)": (B["cut_s2_07"], B["cut_s2_08"]), "rung two, door open (S2-09)": (B["cut_s2_09"] + 0.3, T["file_ends_at"])}.items():
    print(f"   beds {nm:28} {rms(bd[ix(a):ix(b)]) - sp:6.1f} dB under speech")
for L in T["lines"]:
    print(f"   music under {L['id']:6} {rms(mu[ix(L['start']):ix(L['end'])]) - rms(vs[ix(L['start']):ix(L['end'])]):6.1f} dB")
vpk = 20 * np.log10(np.abs(vs).max())
for k in ["plate", "bell3", "chair", "door_open", "box_take", "hug", "ring", "cough", "therm", "call_drop", "bell4", "door_open2", "box_lift", "box_set"]:
    t = B[k]; seg = fx[ix(t - 0.05):ix(t + 0.35)]
    print(f"   {k:10} peak {20 * np.log10(np.abs(seg).max() + 1e-9) - vpk:6.1f} dB vs voice peak")

print("== the Scene 1 join")
j = load("listen/S1+S2.wav"); jm = j.mean(1); R1 = S1T["file_starts_at"]
for t in (R0 - 0.13, R0):
    i = int((t - R1) * SR)
    d2 = np.abs(np.diff(jm[i - 2400:i + 2400], 2)); loc = np.sqrt(np.convolve(jm[i - 2400:i + 2400] ** 2, np.ones(480) / 480, "same"))[1:-1] + 1e-4
    check(int(np.sum(d2 > 40 * loc)) == 0, f"no click at the splice ({t:.2f} s); level 0.1 s before {rms(jm[i - 4800:i]):.1f} dB, after {rms(jm[i:i + 4800]):.1f} dB")
def seg_lufs(stem, timing, spk):
    x = load(stem); a = np.concatenate([x[int((L["start"] - timing["file_starts_at"]) * SR):int((L["end"] - timing["file_starts_at"]) * SR)] for L in timing["lines"] if L["speaker"] == spk])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "/tmp/_s2_seg.wav"], input=a.astype(np.float32).tobytes())
    return lufs("/tmp/_s2_seg.wav")[0]
m1, m2 = seg_lufs("../S1/stems/voice.wav", S1T, "MUMMY"), seg_lufs("stems/voice.wav", T, "MUMMY")
b1, b2 = seg_lufs("../S1/stems/voice.wav", S1T, "BETA"), seg_lufs("stems/voice.wav", T, "BETA")
check(abs(m1 - m2) <= 1.0, f"her voice across the join: Scene 1 {m1:.1f} LUFS, Scene 2 {m2:.1f} LUFS")
print(f"         his voice: Scene 1 (in the room) {b1:.1f} LUFS, Scene 2 (on the phone) {b2:.1f} LUFS")
print("\nRESULT:", "PASS" if not fails else f"{len(fails)} FAIL(S)")
