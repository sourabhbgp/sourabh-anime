#!/usr/bin/env python3
"""Print an ffmpeg volume expression (eval=frame) that ducks music under speech.
usage: duck_expr.py voice.wav GAP_DB SPEECH_DB [SHORT_DB]   (gain in dB at gaps / under speech; ramps 0.5 s, linear in dB)
Speech windows come from silencedetect (-40 dB, 0.25 s); silences shorter than 1.2 s are merged into the speech window.
Short pauses (0.25 to 1.2 s) inside it lift the music PART way, to SHORT_DB (default GAP_DB - 4), with 0.3 s ramps inside
the pause (2026-10-02: a 0.57 s pause in S2 left the music fully ducked and the mix fell to about -57 dB, heard as a dropout)."""
import re, subprocess, sys
v, g_gap, g_sp = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
g_short = float(sys.argv[4]) if len(sys.argv) > 4 else g_gap - 4
out = subprocess.run(["ffmpeg", "-hide_banner", "-i", v, "-af", "silencedetect=n=-40dB:d=0.25", "-f", "null", "-"],
                     capture_output=True, text=True).stderr
m = re.search(r"Duration: (\d+):(\d+):([\d.]+)", out); dur = int(m[1]) * 3600 + int(m[2]) * 60 + float(m[3])
sil = [(float(a), float(b)) for a, b in re.findall(r"silence_start: ([\d.]+)|silence_end: ([\d.]+)", out) and
       zip(re.findall(r"silence_start: ([\d.]+)", out), re.findall(r"silence_end: ([\d.]+)", out))]
if len(re.findall(r"silence_start", out)) > len(sil):  # trailing silence runs to the end
    sil.append((float(re.findall(r"silence_start: ([\d.]+)", out)[-1]), dur))
short = [s for s in sil if 0.25 <= s[1] - s[0] < 1.2 and s[0] > 0.01 and s[1] < dur - 0.01]
sil = [s for s in sil if s[1] - s[0] >= 1.2 or s[1] >= dur - 0.01]
sp, t = [], 0.0
for a, b in sil:
    if a > t + 0.05: sp.append((t, a))
    t = b
if t < dur - 0.05: sp.append((t, dur))
R = 0.5
terms = [f"min(clip((t-({a-R:.3f}))/{R},0,1),clip(({b+R:.3f}-t)/{R},0,1))" for a, b in sp]
s = terms[0]
for x in terms[1:]: s = f"max({s},{x})"
# short-pause lift: 0 outside, up to 1 in the middle of a short pause (0.3 s ramps, both inside the pause)
RS = 0.3
lt = [f"min(clip((t-{a:.3f})/{RS},0,1),clip(({b:.3f}-t)/{RS},0,1))" for a, b in short]
lift = "0"
for x in lt: lift = x if lift == "0" else f"max({lift},{x})"
# applied only where the main envelope sits at the speech level (s near 1), so it never adds to a real gap
print(f"pow(10,({g_gap}-({g_gap}-({g_sp}))*{s}+(({g_short})-({g_sp}))*({s})*({lift}))/20)")
print("speech windows:", [(round(a, 2), round(b, 2)) for a, b in sp], file=sys.stderr)
print("short pauses lifted:", [(round(a, 2), round(b, 2)) for a, b in short], file=sys.stderr)
