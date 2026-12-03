#!/usr/bin/env python3
"""Checks for the v6 sound (BRIEF: cue present at each time by level, digital silence in the give-up beat, loudness and
true peak of both files, phone band 1-4 kHz for ticks/sniff/pff, no clipping). Reads cues-v6.json (mix_v6.py).
Run: ../../../.venv-voice/bin/python final/v6/sound/check_v6.py   (from ep02-barber/). Uses the MP4s if they exist,
else the wavs. Writes CHECK.md next to this file."""
import json, re, subprocess
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent; OUTD = HERE.parents[1] / "out"; SR = 48000
C = json.loads((HERE / "cues-v6.json").read_text())
files = {"clean": OUTD / "final-v6-nomusic-clean.mp4", "preview": OUTD / "preview-sarjo-v6.mp4"}
for k, w in (("clean", "mix-clean-v6.wav"), ("preview", "mix-preview-v6.wav")):
    if not files[k].exists():
        files[k] = OUTD / w


def read(p):
    x = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-vn", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"],
                       capture_output=True, check=True).stdout
    return np.frombuffer(x, np.float32).reshape(-1, 2).astype(float)


def band(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); X[(f < lo) | (f >= hi)] = 0
    return np.fft.irfft(X, len(x))


def db(v):
    return 20 * np.log10(v + 1e-12)


def loud(p):
    m = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(p), "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    I = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", m)[-1]); tp = float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", m)[-1])
    st = [float(v) for v in re.findall(r"S:\s*(-?[\d.]+)", m)]
    return I, tp, max(st)


out = ["# v6 sound check", "", f"Files: `{files['clean'].name}`, `{files['preview'].name}`. Timing: `{Path(C['timing']).name}`.", ""]
cl = read(files["clean"]); pv = read(files["preview"])
m_cl = cl.mean(1); m_pv = pv.mean(1)
ph_cl = band(m_cl, 1000, 4000); ph_pv = band(m_pv, 1000, 4000)
names = {"snip": "ear snip", "snip_far": "far snip (barber insert)", "tick": "landing tick", "tick_back": "tuft lands back",
         "sniff": "sniff", "rustle": "cape rustle", "breath_in": "breath in", "breath_out": "breath out", "blow": "pff",
         "flutter": "flutter", "thump": "palm thump", "exhale": "exhale", "snip_soft": "soft snip", "pickup": "pickup grip",
         "stroke": "stroke", "setdown": "set-down knock", "setdown_bounce": "bounce"}
rows = [(e["t"], e["kind"] + (" (tuft)" if e.get("tuft") else ""), e["kind"]) for e in C["events"]] + \
       [(c["t"], c["sound"], c["sound"]) for c in C["late"]]
out += ["## Cues by level (peak in -30..+150 ms, strokes to +500 ms; floor = phone-band RMS of the 250 ms before)", "",
        "| t (s) | cue | clean peak dBFS | clean phone band peak | preview phone band peak | preview phone floor before | OK |",
        "|---|---|---|---|---|---|---|"]
bad = 0
for t, lab, k in sorted(rows):
    a, b = int((t - 0.03) * SR), int((t + (0.5 if k == "stroke" else 0.15)) * SR)
    pk = db(np.abs(m_cl[a:b]).max()); pcl = db(np.abs(ph_cl[a:b]).max()); ppv = db(np.abs(ph_pv[a:b]).max())
    pre = ph_pv[max(0, a - int(0.25 * SR)):a]
    floor = db(np.sqrt(np.mean(pre ** 2))) if len(pre) else -120
    ok = pk > -40 and (ppv - floor) > 6
    bad += not ok
    out.append(f"| {t:.3f} | {names.get(k, k)}{' (tuft)' if 'tuft' in lab else ''} | {pk:.1f} | {pcl:.1f} | {ppv:.1f} | {floor:.1f} | {'yes' if ok else 'NO'} |")
g0, g1 = C["giveup"]
if g0 is not None:
    a, b = int(round(g0 * SR)), int(round(g1 * SR))
    zc = np.abs(cl[a:b]).max(); zp = np.abs(pv[a:b]).max()
    out += ["", f"## Give-up beat {g0:.3f} to {g1:.3f} s ({g1 - g0:.2f} s)", "",
            f"Max |sample|: clean {zc:.2e}, preview {zp:.2e} ({'digital zero' if zc == 0 and zp == 0 else 'not exact zero'}); "
            f"after the first 5 ms: clean {np.abs(cl[a + 240:b]).max():.2e}, preview {np.abs(pv[a + 240:b]).max():.2e} "
            "(AAC leaves about 1e-7 = -140 dBFS in the first 4 ms of a cut to zero; the wavs are exact zero)."]
    # 10 ms just before: tails cut?
    out.append(f"Last 20 ms before it: clean peak {db(np.abs(cl[a - 960:a]).max()):.1f} dBFS (fade-out of any tail).")
out += ["", "## Loudness (ffmpeg ebur128, true peak)", "", "| file | integrated LUFS | true peak dBTP | max short-term LUFS | sample peak dBFS | clipped samples |", "|---|---|---|---|---|---|"]
for k, p in files.items():
    I, tp, st = loud(p); x = read(p)
    out.append(f"| {p.name} | {I:.1f} | {tp:.1f} | {st:.1f} | {db(np.abs(x).max()):.1f} | {int((np.abs(x) >= 0.999).sum())} |")
song = HERE.parents[1] / "out/mix-preview-v6.song.wav"
if song.exists():
    s = read(song).mean(1); h = 480
    lv = lambda a, b: db(np.sqrt(np.mean(s[int(a * SR):int(b * SR)] ** 2)))
    P = C["P"]
    out += ["", "## Song (song stem alone, RMS dBFS)", "",
            f"- before the song start ({C['r_in']:.3f} s): {lv(0, C['r_in'] - 0.01):.1f} (silence)",
            f"- fade-in {C['r_in']:.3f} to {C['r_in'] + 0.35:.3f}: {lv(C['r_in'], C['r_in'] + 0.12):.1f} then {lv(C['r_in'] + 0.23, C['r_in'] + 0.35):.1f}",
            f"- 'aaja' on P {P:.3f}: {lv(P, P + 0.25):.1f}",
            f"- fade-out {C['fo_st']:.3f} to {C['fo_end']:.3f}: {lv(C['fo_st'] - 0.3, C['fo_st']):.1f} then {lv(C['fo_end'] - 0.3, C['fo_end']):.1f}, after: {lv(C['fo_end'] + 0.01, len(s) / SR):.1f}"]
    # onset of 'aaja' in the stem (vocal band rise after P - 0.1)
    v = band(s[int((P - 0.2) * SR):int((P + 0.3) * SR)], 500, 2500)
    e = np.array([db(np.sqrt(np.mean(v[i:i + h] ** 2))) for i in range(0, len(v) - h, h // 2)])
    lo = e[: int(0.12 / 0.005)].min(); on = next((i for i in range(int(0.1 / 0.005), len(e)) if e[i] > lo + 12), None)
    if on is not None:
        out.append(f"- vocal onset (500-2500 Hz, +12 dB over the gap) at {P - 0.2 + on * 0.005:.3f} s = P {(on * 0.005 - 0.2) * 1000:+.0f} ms")
out += ["", f"Cues failing: {bad}."]
(HERE / "CHECK.md").write_text("\n".join(out) + "\n")
print("\n".join(out))
