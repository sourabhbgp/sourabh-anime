"""Reel 14 Darwaza r4 (BUILD-R4-BRIEF.md, 2026-12-04): ONE reel mix for hook + scene 2 + time jump + scene 3 (49.33 s),
the score (sound/score/score_v2.wav) ducked under every line, the scene sound on top, one limiter, -14 LUFS.

Inputs (pre-limiter stems, each scene at its own approved master):
  hook  sound/hook/stems/short-r4/  (mix_hook_r4.py, master 4.70)    at reel 0
  s2    sound/s2/stems/r4/          (mix_s2_r4.py,  master 7.40)    at reel 7.433 (hook 223 frames)
  s3    sound/s3/stems/r4/          (mix_s3_r4.py)                  at reel 19.033 (+ scene 2 348 frames); scaled to
        scene 3 r3's master (5.3 dB) so the dialogue sits as in r3 (r4's own normalisation was 7.0: more quiet holds)
Music: score_v2 set so it sits about 8 dB under dialogue level in gaps (measured, contour included); under speech (lines,
giggle, chuckle) 5 dB more, measured 16-17 dB under the voice, the duck starting 0.4 s before a line and coming back over 1.5 s;
gaps under 2.0 s stay ducked. The bell, the slam, the cab and the honks are not ducked (they sit on top).
The breath catch on S3-05c-catch-cu: her own faint wet breath from the hook (hook voice stem 4.70-5.25), 3 dB down.
Run from the repo root: .venv-voice/bin/python projects/reel14-darwaza/sound/r4/mix_r4.py
Writes sound/r4/hook-s2-s3-r4.wav, stems/ (music, scene), hook-s2-s3-r4.json (levels, dip table).
"""
import json, subprocess
from pathlib import Path
import numpy as np
import soundfile as sf

P = Path("projects/reel14-darwaza/sound")
D = P / "r4"; (D / "stems").mkdir(parents=True, exist_ok=True)
SR, FPS = 48000, 30
F_HOOK, F_S2 = 223, 348
T_S2, T_S3 = F_HOOK / FPS, (F_HOOK + F_S2) / FPS
S3J = json.load(open(P / "s3/scene3-r4.json"))
END = T_S3 + S3J["length_s"]
N = int(round(END * SR))
S3_TRIM = 5.3 - S3J["master_db"]


def db(g): return 10 ** (g / 20)


def put(bus, x, t):
    i = int(round(t * SR)); n = min(len(x), N - i)
    bus[i:i + n] += x[:n]


def st(path):
    x, sr = sf.read(path, always_2d=True); assert sr == SR, path
    return x


scene = np.zeros((N, 2)); voice = np.zeros((N, 2))
for k in ("bell", "beds", "fx", "swell"):
    put(scene, st(P / f"hook/stems/short-r4/{k}.wav"), 0.0)
hv = st(P / "hook/stems/short-r4/voice.wav"); put(voice, hv, 0.0)
for k in ("bell", "beds", "fx", "swell"):
    put(scene, st(P / f"s2/stems/r4/{k}.wav"), T_S2)
put(voice, st(P / "s2/stems/r4/voice.wav"), T_S2)
for k in ("beds", "fx"):
    put(scene, st(P / f"s3/stems/r4/{k}.wav") * db(S3_TRIM), T_S3)
for k in ("voice-mummy", "voice-beta"):
    put(voice, st(P / f"s3/stems/r4/{k}.wav") * db(S3_TRIM), T_S3)
# the breath catch (her wet breath from the hook, the same voice): on the catch frame
T_CATCH = T_S3 + S3J["times"]["catch"]
br = hv[int(4.70 * SR):int(5.25 * SR)].copy()
br *= np.sin(np.linspace(0, np.pi / 2, len(br)))[:, None] ** 0.3 * np.cos(np.linspace(0, np.pi / 2, len(br)))[:, None] ** 0.6
breath = np.zeros((N, 2)); put(breath, br * db(-3), T_CATCH - 0.05)

# ---- speech activity (lines and laughs; the hook breaths are under -20 so they do not count) ----
H = int(0.02 * SR)
vm = voice.mean(1)
e = np.array([np.sqrt(np.mean(vm[i:i + H] ** 2)) + 1e-12 for i in range(0, N - H, H)])
edb = 20 * np.log10(e)
act = edb > edb.max() - 30
speech_db = 20 * np.log10(np.sqrt(np.mean(e[act] ** 2)))
fr = np.arange(len(act)) * 0.02
# fill gaps under 2.0 s, pad 0.15 s each side (consonants)
on = act.copy()
idx = np.where(act)[0]
for a, b in zip(idx[:-1], idx[1:]):
    if 1 < b - a <= int(2.0 / 0.02):
        on[a:b] = True
on = np.convolve(on.astype(float), np.ones(15), "same") > 0
# duck depth (dB): 8 where speech; look ahead 0.4 s; release 1.5 s; smoothed 0.3 s
DEPTH = 5.0   # first pass (8 dB duck, lift 0) measured 22.3 dB under speech, 10.8 in gaps: lift 2.8, duck 5
d = DEPTH * on
look = int(0.4 / 0.02)
dl = np.array([d[i:i + look + 1].max() for i in range(len(d))])
out = np.zeros_like(dl)
for i in range(len(dl)):
    out[i] = max(dl[i], (out[i - 1] if i else 0) - DEPTH / 1.5 * 0.02)
k = int(0.3 / 0.02); out = np.convolve(np.pad(out, k, mode="edge"), np.hanning(2 * k + 1) / np.hanning(2 * k + 1).sum(), "same")[k:-k]
t = np.arange(N) / SR
duck = np.interp(t, fr + 0.01, -out)

# ---- the score: 0 dB contour sections 8 dB under the dialogue level ----
sc, sr = sf.read(P / "score/score_v2.wav", always_2d=True); assert sr == SR
sc = np.pad(sc, ((0, max(0, N - len(sc))), (0, 0)))[:N]
ref = sc[int(19.2 * SR):int(22.7 * SR)].mean(1)
ref_db = 20 * np.log10(np.sqrt(np.mean(ref ** 2)))
LIFT = 2.8
mgain = speech_db - 8.0 - ref_db + LIFT
music = sc * db(mgain) * db(duck)[:, None]


def write(path, a, sub="FLOAT"):
    sf.write(path, a, SR, subtype=sub)


def lufs(path):
    r = subprocess.run(["ffmpeg", "-nostats", "-i", str(path), "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    tail = r[r.rfind("Summary:"):]
    return float(tail.split("I:")[1].split("LUFS")[0]), float(tail.split("Peak:")[1].split("dBFS")[0])


def limit(pi, po):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(pi), "-af",
                    "aresample=192000,alimiter=limit=0.8035:attack=1:release=150:asc=1:level=0:latency=1,aresample=48000",
                    "-c:a", "pcm_s24le", str(po)], check=True)


mix0 = scene + voice + breath + music
gain = 0.0
for it in range(6):
    write(D / "_pre.wav", mix0 * db(gain)); limit(D / "_pre.wav", D / "_lim.wav")
    I, TP = lufs(D / "_lim.wav")
    print("  gain %+.2f dB > %.2f LUFS, true peak %.2f dBTP" % (gain, I, TP))
    if abs(I + 14.0) < 0.15:
        break
    gain += -14.0 - I
lim, _ = sf.read(D / "_lim.wav", always_2d=True)
write(D / "hook-s2-s3-r4.wav", lim[:N], "PCM_24")
(D / "_pre.wav").unlink(); (D / "_lim.wav").unlink()
write(D / "stems/music.wav", music * db(gain)); write(D / "stems/voice.wav", (voice + breath) * db(gain))
write(D / "stems/scene.wav", scene * db(gain))


# ---- dip table of the music as heard (1 s windows vs the centred 10 s median), and music vs speech per line ----
def rdb(x): return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12)


m1 = music.mean(1) * db(gain)
l1 = np.array([rdb(m1[i * SR:(i + 1) * SR]) for i in range(int(END))])
rows = []
for i in range(int(END)):
    if i + 0.5 < 9.0 or i + 0.5 > 48.0:
        continue
    nb = l1[max(9, i - 5):min(48, i + 6)]
    sp = on[int(i / 0.02):int((i + 1) / 0.02)].mean()
    rows.append(dict(sec=f"{i}-{i + 1}", music_db=round(float(l1[i]), 1), median10=round(float(np.median(nb)), 1),
                     dip=round(float(np.median(nb) - l1[i]), 1), speech_share=round(float(sp), 2),
                     duck_db=round(float(duck[int((i + 0.5) * SR)]), 1)))
v1 = (voice.mean(1)) * db(gain)
sp_level = 20 * np.log10(np.sqrt(np.mean(e[act] ** 2))) + gain
mus_on = [rdb(m1[int(a * SR):int((a + 0.02) * SR)]) for a in fr[act] if a < END - 0.02]
gap_mask = ~on & (fr > 9.4) & (fr < 47.9)
mus_gap = [rdb(m1[int(a * SR):int((a + 0.02) * SR)]) for a in fr[gap_mask]]
meta = dict(version="r4 reel mix (BUILD-R4-BRIEF.md)", length_s=round(END, 3), frames=int(round(END * FPS)),
            offsets=dict(hook=0.0, s2=round(T_S2, 3), s3=round(T_S3, 3)), s3_trim_db=round(S3_TRIM, 2),
            catch_breath=round(T_CATCH, 3), master_gain_db=round(gain, 2), lufs=I, true_peak_dbtp=TP,
            speech_rms_db=round(float(sp_level), 1), music_gain_db=round(float(mgain), 1),
            music_under_speech_db=round(float(sp_level - np.median(mus_on)), 1),
            music_in_gaps_under_speech_db=round(float(sp_level - np.median(mus_gap)), 1),
            worst_dip=max(rows, key=lambda r: r["dip"]), dip_table=rows,
            files=dict(mix="hook-s2-s3-r4.wav", stems=["stems/music.wav", "stems/voice.wav", "stems/scene.wav"]))
json.dump(meta, open(D / "hook-s2-s3-r4.json", "w"), indent=1)
print({k: v for k, v in meta.items() if k not in ("dip_table",)})
for r in rows:
    print(r["sec"], r["music_db"], r["median10"], r["dip"], r["speech_share"], r["duck_db"])
