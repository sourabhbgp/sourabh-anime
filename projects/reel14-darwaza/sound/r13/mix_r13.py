"""Reel 14 Darwaza r13 reel mix (SOUND-R13-BRIEF.md, 2026-12-08; mix_r12.py untouched), on the r12 clock.
Scene and music: the r12 mix's own final stems (sound/r12/stems/scene.wav, music.wav: every r12 fix in them, gain
0.0 dB, so they sum to r12's pre-glue mix). Voice: the ten r13 scene stems + the s4 phone A line (voices_r13.py:
perspective per line, five new takes). Music: score v9 as r12, plus a dip under each line the perspective pass moved
away (the far voice keeps its distance from the score: dip = the line's mean dry drop, at most 6 dB, 0.3 s ramps).
Then the r12 glue, limiter and -14 LUFS loop.
Run (from projects/reel14-darwaza): ../../.venv-voice/bin/python sound/r13/voices_r13.py && ../../.venv-voice/bin/python sound/r13/mix_r13.py
"""
import json, subprocess
from pathlib import Path
import numpy as np
import soundfile as sf
from scipy.signal import butter, sosfilt

SR = 48000
D = Path("sound/r13")
J12 = json.load(open("sound/r12/reel-r12.json")); JV = json.load(open(D / "voices-r13.json"))
def db(g): return 10 ** (np.asarray(g, float) / 20)
def rdb(x): return 20 * np.log10(np.sqrt(np.mean(np.asarray(x) ** 2)) + 1e-12)
def rd(p): return sf.read(p, always_2d=True)[0]

scene = rd("sound/r12/stems/scene.wav"); music = rd("sound/r12/stems/music.wav"); N = len(scene)
voice = sum(rd(D / s) for s in JV["stems"])[:N]

# music dips under the moved-away lines
tN = np.arange(N) / SR; dip = np.zeros(N); dips = {}
for k, p in JV["perspective"].items():
    d = min(6.0, max(0.0, -0.5 * (p["g"][0] + p["g"][1])))
    if d < 1.0:
        continue
    a, b = p["at"], p["end"]
    w = np.clip((tN - (a - 0.35)) / 0.3, 0, 1) * np.clip(((b + 0.35) - tN) / 0.3, 0, 1)
    dip = np.minimum(dip, -d * (0.5 - 0.5 * np.cos(np.pi * w)))
    dips[k] = round(d, 1)
music = music * db(dip)[:, None]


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


S = scene + voice + music
# r12's glue bypass: the hook (to 5.45) and the S6 echo run unglued (r12: hook gain = master gain, so the dry branch is S)
J11 = json.load(open("sound/r11/reel-r11.json")); SH = 16 / 30
T_S6, T_S7 = J11["offsets_r11"]["s6"] - SH, J11["offsets_r11"]["s7"] - SH
_w = np.clip((tN - 5.45) / 0.5, 0, 1)
_w = (_w * (1 - np.clip((tN - (T_S6 - 0.08)) / 0.06, 0, 1) * np.clip((T_S7 + 0.012 - tN) / 0.006, 0, 1)))[:, None]
dg = 0.0
for it in range(6):
    write(D / "_pre.wav", S * db(dg)); glue(D / "_pre.wav", D / "_glue.wav")
    gl = rd(D / "_glue.wav"); gl = np.pad(gl, ((0, max(0, N - len(gl))), (0, 0)))[:N]
    write(D / "_glue.wav", (1 - _w) * S * db(dg) + _w * gl); limit(D / "_glue.wav", D / "_lim.wav")
    I, TP = lufs(D / "_lim.wav")
    print("  gain %+.2f dB > %.2f LUFS, true peak %.2f dBTP" % (dg, I, TP), flush=True)
    if abs(I + 14.0) < 0.15:
        break
    dg += -14.0 - I
lim = rd(D / "_lim.wav")
write(D / "reel-r13.wav", lim[:N], "PCM_24")
for f_ in ("_pre.wav", "_lim.wav", "_glue.wav"):
    (D / f_).unlink()
write(D / "stems/music.wav", music * db(dg)); write(D / "stems/voice.wav", voice * db(dg)); write(D / "stems/scene.wav", scene * db(dg))

# per line: level and what sits under it (full band and phone band)
def band(x, a, b): return sosfilt(butter(4, [a, b], "band", fs=SR, output="sos"), x)
m1, s1, v1 = music.mean(1) * db(dg), scene.mean(1) * db(dg), voice.mean(1) * db(dg)
lines = []
for l in JV["lines"]:
    sa, sb = int(l["at"] * SR), int(l["end"] * SR); vs = v1[sa:sb]
    if not len(vs) or np.abs(vs).max() < 1e-6:
        lines.append(dict(l, voice_db=None)); continue
    vact = vs[np.abs(vs) > 0.05 * np.abs(vs).max()]
    vdb = rdb(vact)
    lines.append(dict(l, voice_db=round(vdb, 1), music_under=round(vdb - rdb(m1[sa:sb]), 1), scene_under=round(vdb - rdb(s1[sa:sb]), 1),
                      phone_band_music_under=round(rdb(band(vs, 300, 3400)) - rdb(band(m1[sa:sb], 300, 3400)), 1),
                      phone_band_scene_under=round(rdb(band(vs, 300, 3400)) - rdb(band(s1[sa:sb], 300, 3400)), 1)))
mix = lim[:N].mean(1)
w10 = [rdb(mix[i:i + SR // 100]) for i in range(0, N - SR // 100, SR // 100)]
holes = [round(i / 100, 2) for i, v in enumerate(w10) if v < -70 and 0.5 < i / 100 < N / SR - 1.2]
st3 = [rdb(mix[i:i + 3 * SR]) for i in range(0, N - 3 * SR, SR // 10)]
meta = dict(version="r13 reel mix (SOUND-R13-BRIEF.md)", clock="r12", length_s=round(N / SR, 3), gain_vs_r12_db=round(dg, 2),
            lufs=I, true_peak_dbtp=TP, music_dips_db=dips, holes_10ms_under_m70=holes, offsets_r12=J12["offsets_r12"],
            files=dict(mix="reel-r13.wav", stems=["stems/music.wav", "stems/voice.wav", "stems/scene.wav"] + JV["stems"]), lines=lines)
json.dump(meta, open(D / "reel-r13.json", "w"), indent=1)
print({k: v for k, v in meta.items() if k not in ("lines", "files")})
for r in lines:
    print(r)
