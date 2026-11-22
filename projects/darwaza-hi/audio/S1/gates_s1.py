"""Scene 1 audio gates (run after mix_s1.py): loudness and true peak (also after AAC), max short-term, clicks, edges,
dropouts, digital silence, mono fold-down per shot, phone-band voice margin per line, music over the beds where it should
be heard (300 Hz to 4 kHz), layer levels against speech, and the Hook join (speech level, a click at the splice)."""
import json, re, subprocess, numpy as np
SR = 48000
T = json.load(open("timing.json")); R0 = T["file_starts_at"]; B = T["beats"]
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
HOOK_I = float(re.search(r"I:\s+(-?[\d.]+)", subprocess.run(["ffmpeg", "-i", "../H/H-mix.wav", "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr.split("Summary")[-1])[1])
def check(ok, msg):
    print(("  ok   " if ok else "  FAIL ") + msg)
    if not ok: fails.append(msg)

for tag, f, mus in [("A", "S1-mix.wav", "stems/music.wav"), ("B", "S1-mix-B.wav", "stems/music-B.wav")]:
    print(f"== {f} (music {tag})")
    I, tp, smax = lufs(f)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f, "-c:a", "aac", "-b:a", "192k", "/tmp/_s1_aac.m4a"])
    I2, tp2, _ = lufs("/tmp/_s1_aac.m4a")
    check(abs(I - HOOK_I) <= 1.0 and tp <= -1.5, f"integrated {I:.1f} LUFS (the approved Hook: {HOOK_I:.1f}; both voice stems -14; the reel master gets loudnorm -14), true peak {tp:.1f} dBTP, max short-term {smax:.1f}")
    check(tp2 <= -1.0 and smax <= -9.0, f"after AAC: {I2:.1f} LUFS, true peak {tp2:.1f} dBTP (<= -1.0); short-term max {smax:.1f} (<= about -10)")
    mix = load(f); m = mix.mean(1)
    d2 = np.abs(np.diff(m, 2)); loc = np.sqrt(np.convolve(m ** 2, np.ones(480) / 480, "same"))[1:-1] + 1e-4
    clk = np.flatnonzero(d2 > 40 * loc)
    check(len(clk) == 0, f"clicks: {len(clk)} {np.unique(np.round(clk / SR + R0, 2))[:10]}")
    es, ee = rms(m[:480]), rms(m[-480:])
    check(ee < -60, f"edges: start {es:.1f} dB (the Hook's muffled tail continues here, by design), end {ee:.1f} dB")
    fr = 480; e = 20 * np.log10(np.sqrt(np.mean(m[: len(m) // fr * fr].reshape(-1, fr) ** 2, 1)) + 1e-12)
    designed = [B["door_shut"]]
    drop = [i * fr / SR + R0 for i in range(5, len(e) - 5) if e[i] < e[i - 5] - 18 and e[i] < e[i + 5] - 18
            and not any(abs(i * fr / SR + R0 - d) < 0.15 for d in designed)]
    # a dip that is already in the voice take (a stop between words) is the performance, not a dropout (as the Hook gate)
    vv = load("stems/voice.wav", 1); ve = 20 * np.log10(np.sqrt(np.mean(vv[: len(vv) // fr * fr].reshape(-1, fr) ** 2, 1)) + 1e-12)
    real = [t for t in drop if not (ve[round((t - R0) * SR / fr)] < max(ve[round((t - R0) * SR / fr) - 5], ve[round((t - R0) * SR / fr) + 5]) - 18)]
    check(len(real) == 0, f"dropouts (dips of 18 dB inside 0.1 s) not in the voice take itself: {[round(x, 2) for x in real[:10]]} (performance stops: {[round(x, 2) for x in drop if x not in real]})")
    check(int(np.sum(e[:-30] < -90)) == 0, f"digital silence frames: {int(np.sum(e[:-30] < -90))}")
    cuts = T["cuts_planned_from_audio"]
    worst = 0
    for k, (a, b) in cuts.items():
        s = mix[ix(a):ix(b)]; st = 10 * np.log10(np.mean(s ** 2)); mo = 10 * np.log10(np.mean(s.mean(1) ** 2)); worst = max(worst, st - mo)
    check(worst < 3.5, f"mono fold-down: worst loss per shot {worst:.1f} dB (3 dB = uncorrelated stereo width; more = phase cancelling)")
    PH = "pan=mono|c0=0.5*c0+0.5*c1,highpass=f=500:p=2,lowpass=f=8000:p=2"
    v = load("stems/voice.wav", 1, PH)
    rest = sum(load(f"stems/{n}.wav", 1, PH) for n in ("beds", "fx", "subjective")) + load(mus, 1, PH)
    for L in T["lines"]:
        a, b = ix(L["start"]), ix(L["end"]); fr = 2400
        vv, rr = v[a:b][: (b - a) // fr * fr].reshape(-1, fr), rest[a:b][: (b - a) // fr * fr].reshape(-1, fr)
        ve = 10 * np.log10(np.mean(vv ** 2, 1) + 1e-12); re_ = 10 * np.log10(np.mean(rr ** 2, 1) + 1e-12)
        act = ve > ve.max() - 20          # 50 ms frames where the voice is sounding
        mg = ve[act] - re_[act]
        check(np.percentile(mg, 10) > 8, f"phone: {L['id']:7} voice over everything else (50 ms voiced frames): 10th pct {np.percentile(mg, 10):5.1f} dB, median {np.median(mg):5.1f} dB")
    # music should be heard in the gaps: music over beds in 300 Hz to 4 kHz
    BP = "pan=mono|c0=0.5*c0+0.5*c1,highpass=f=300:p=2,lowpass=f=4000:p=2"
    mb, bb = load(mus, 1, BP), load("stems/beds.wav", 1, BP)
    lines = sorted((L["start"], L["end"]) for L in T["lines"])
    gaps = [(e0 + 0.3, s1 - 0.3) for (s0, e0), (s1, e1) in zip(lines, lines[1:]) if s1 - e0 > 1.2]
    gaps += [(lines[-1][1] + 0.5, T["file_ends_at"] - 0.3)]
    for a, b in gaps:
        d = rms(mb[ix(a):ix(b)]) - rms(bb[ix(a):ix(b)])
        hurt = B["hurt_hold"][0] - 0.1 <= a <= B["cut_s1_04"]
        print(f"         music over beds (300 Hz to 4 kHz), gap {a:5.1f} to {b:5.1f}: {d:5.1f} dB" + ("  (the hurt hold: the theme falls away by design)" if hurt else ""))
        if not hurt and d < 0: fails.append(f"music under the beds {a:.1f} to {b:.1f}")

print("== levels against speech (full band, stems)")
vs = load("stems/voice.wav", 1); sp = np.median([rms(vs[ix(L["start"]):ix(L["end"])]) for L in T["lines"]])
bd = load("stems/beds.wav", 1); mu = load("stems/music.wav", 1); fx = load("stems/fx.wav", 1)
for nm, (a, b) in {"hall, inside (S1-02)": (B["cut_s1_02"], B["cut_s1_03"]), "door open (S1-04)": (B["cut_s1_04"], B["cut_s1_05"]),
                   "lane (S1-07)": (B["cut_s1_07"], B["cut_s1_08"]), "after the shut": (B["door_shut"] + 0.2, T["file_ends_at"])}.items():
    print(f"   beds {nm:22} {rms(bd[ix(a):ix(b)]) - sp:6.1f} dB under speech")
for L in T["lines"]:
    print(f"   music under {L['id']:7} {rms(mu[ix(L['start']):ix(L['end'])]) - rms(vs[ix(L['start']):ix(L['end'])]):6.1f} dB")
vpk = 20 * np.log10(np.abs(vs).max())
for k in ["pat1", "fold", "lift", "chair", "horn", "zip", "door_open", "clink1", "bend", "clink2", "car_door", "pull", "door_shut"]:
    t = B[k]; seg = fx[ix(t):ix(t + 0.3)]
    print(f"   {k:10} peak {20 * np.log10(np.abs(seg).max() + 1e-9) - vpk:6.1f} dB vs voice peak")

print("== the Hook join")
j = load("listen/H+S1-A.wav"); h = load("../H/H-mix.wav")
jm = j.mean(1); i = int(5.5 * SR)
d2 = np.abs(np.diff(jm[i - 2400:i + 2400], 2)); loc = np.sqrt(np.convolve(jm[i - 2400:i + 2400] ** 2, np.ones(480) / 480, "same"))[1:-1] + 1e-4
check(int(np.sum(d2 > 40 * loc)) == 0, f"no click at the splice (5.50 s); level 0.1 s before {rms(jm[i - 4800:i]):.1f} dB, after {rms(jm[i:i + 4800]):.1f} dB")
Ih = float(subprocess.run(["ffmpeg", "-i", "../H/stems/voice.wav", "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr.split("I:")[-1].split("LUFS")[0])
Is = float(subprocess.run(["ffmpeg", "-i", "stems/voice.wav", "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr.split("I:")[-1].split("LUFS")[0])
check(abs(Ih - Is) <= 1.0, f"speech level across the join: Hook voice {Ih:.1f} LUFS, S1 voice {Is:.1f} LUFS")
print("\nRESULT:", "PASS" if not fails else f"{len(fails)} FAIL(S)")
