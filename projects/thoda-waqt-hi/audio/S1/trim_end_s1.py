"""Thoda Waqt S1: cut the last 2 s of the scene (Sourabh, 2026-11-16: "cut the last 2 seconds").

The scene now cuts to Scene 2 at 34.67 s (was 36.67). Built from the approved round-6 stems
(stems-music-06-ref-snehithane-PRIVATE/, pre-master), so nothing else in the mix changes:
- voice, rain, fx: scene time 34.67 to 36.67 removed (voice and fx are silent there: his cry ends ~32.0, the puddle
  drop at 33.07 ends ~33.5). The rain is joined with a 0.3 s equal-power crossfade (no seam); the rain from the old
  36.67 on (heard from inside, Scene 2's world, then its 1.5 s stop) follows, so the indoor change sits on the new cut.
- music: untouched in time (its ring-out simply starts 2 s earlier). The old fades (segment 2.0 s, tail 3 s) are taken
  out and a new 2.5 s cos^2 fade ends the file at 39.67; the last struck note before it is at 36.98 (a phrase note),
  so the music fades on that note's ring.
- master: the same gain (timing.json master_gain_db 11.42) and the same 4x-oversampled limiter at -1.9 dBFS as mix_s1.py.
- nomusic: the old S1-FINAL-nomusic.wav cut at 34.67 with the same 50 ms end ramp as before.

Run:  .venv-voice/bin/python projects/thoda-waqt-hi/audio/S1/trim_end_s1.py
Keeps the round-6 final as S1-FINAL-snehithane-r6.wav (and the old nomusic as S1-FINAL-nomusic-r6.wav) once.
"""
import json, shutil, subprocess
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
SR = 48000
STEMS = HERE / "stems-music-06-ref-snehithane-PRIVATE"
OLD_END, NEW_END, CUT = 36.67, 34.67, 2.0
XF = 0.3          # rain crossfade
FADE = 2.5        # music fade at the file end
GAIN_DB = 11.42   # round-6 master gain (timing.json)


def load(p, ch=2, start=0.0, dur=None):
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{start}", "-i", str(p)]
    if dur:
        cmd += ["-t", f"{dur}"]
    cmd += ["-ac", str(ch), "-ar", str(SR), "-f", "f32le", "-"]
    x = np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).copy()
    return x.reshape(-1, ch)


def write(p, x, codec="pcm_f32le"):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", codec,
                    str(p)], input=x.astype(np.float32).tobytes(), check=True)


# keep the approved round-6 files until he approves the trim
for a, b in [("S1-FINAL-snehithane.wav", "S1-FINAL-snehithane-r6.wav"), ("S1-FINAL-nomusic.wav", "S1-FINAL-nomusic-r6.wav")]:
    if not (HERE / b).exists():
        shutil.copy2(HERE / a, HERE / b)

S = {k: load(STEMS / f"{k}.wav") for k in ["voice", "rain", "fx", "music"]}
N_OLD = len(S["music"])
a = int(round(NEW_END * SR))      # new cut sample
r = int(round(CUT * SR))          # samples removed
n = int(round(XF * SR))
N_NEW = N_OLD - r                 # 39.67 s

# ---- voice, rain, fx: remove old 34.67 to 36.67, equal-power crossfade ending on the new cut
u = np.linspace(0, 1, n)[:, None]
fo, fi = np.cos(u * np.pi / 2), np.sin(u * np.pi / 2)
out = {}
for k in ["voice", "rain", "fx"]:
    x = S[k]
    y = np.concatenate([x[:a - n], x[a - n:a] * fo + x[a + r - n:a + r] * fi, x[a + r:]])
    assert len(y) == N_NEW
    out[k] = y
for k in ["voice", "fx"]:  # check: nothing was in the removed stretch
    gone = S[k][a - n:a + r]
    assert np.abs(gone).max() < 1e-6, f"{k} has sound in the removed stretch"

# ---- music: same timing; undo the old end fades, put one 2.5 s fade on the new end
m = S["music"][:N_NEW].copy()
plan = json.loads((HERE / "music-plans/06-ref-snehithane-PRIVATE.json").read_text())
sg = plan["segments"][0]
seg_len = len(load(HERE / plan["file"], start=sg["from"], dur=sg["to"] - sg["from"]))
i0 = int(sg["at"] * SR)
g = np.ones(N_OLD)
nb = int(sg["fade_out"] * SR)
g[i0 + seg_len - nb:i0 + seg_len] *= (np.sin(np.linspace(0, np.pi / 2, nb)) ** 2)[::-1]
nf = int(3.0 * SR)
g[-nf:] *= np.cos(np.linspace(0, np.pi / 2, nf)) ** 2
g = g[:N_NEW]
assert g[-1] > 0.2, g[-1]
m = m / g[:, None]
nfade = int(FADE * SR)
m[-nfade:] *= (np.cos(np.linspace(0, np.pi / 2, nfade)) ** 2)[:, None]
out["music"] = m

# ---- his held-in cry, heard (Sourabh, after the trim: "his little crying voice, I can't hear it")
# 1. the cry already in the voice stem (catch 30.52, exhale ~31.4 to 32.1; nothing else is in the stem there) goes up
#    CRY_UP dB (the breath-like exhale EXHALE_UP more); still the same short, low, darkened pieces (no new wailing).
#    Measured first with +5 dB and a 3 dB duck only (cry_check.py): the music sat 8 to 21 dB over the cry in the phone
#    voice band, so not heard. Hence 4. below.
# 2. ONE more small low catch at CATCH2 on the close of his bowed head: the unused second catch of the same take
#    (voice/cry.wav 0.95 to 1.50 s), same darkening, a touch under the first catch (he is holding it in).
# 3. the music ducks DUCK dB under each cry piece (0.25 s ramps), nothing else changes.
# 4. and, under each piece only, the music's 900 to 2400 Hz (where the darkened cry reads on a phone; the melody below it keeps its level) dips 8 dB
#    more (a dynamic EQ: makes room for the cry without a loud music drop).
CRY_UP, EXHALE_UP, DUCK, CATCH2 = 6.0, 3.0, -3.0, 33.6
CRY_WIN = (30.40, 32.20)
v = out["voice"]
w = np.zeros(N_NEW)
w[int(CRY_WIN[0] * SR):int(CRY_WIN[1] * SR)] = 1.0
w = np.convolve(w, np.ones(int(0.05 * SR)) / int(0.05 * SR), mode="same")  # 50 ms soft edges (stem is silent there)
w2 = np.zeros(N_NEW)
w2[int(31.30 * SR):int(32.20 * SR)] = 1.0
w2 = np.convolve(w2, np.ones(int(0.05 * SR)) / int(0.05 * SR), mode="same")
v *= (10 ** ((CRY_UP * w + EXHALE_UP * w2) / 20))[:, None]
from scipy import signal  # noqa: E402


def filt(x, kind, f, order=2):
    return signal.sosfiltfilt(signal.butter(order, f, kind, fs=SR, output="sos"), x, axis=0).astype(np.float32)


def fade(x, a, b):
    x = x.copy()
    na, nb = int(a * SR), int(b * SR)
    x[:na] *= np.sin(np.linspace(0, np.pi / 2, na)) ** 2
    x[-nb:] *= (np.sin(np.linspace(0, np.pi / 2, nb)) ** 2)[::-1]
    return x


cry = load(HERE / "voice/cry.wav", 1)[:, 0]
c2 = filt(filt(fade(cry[int(0.95 * SR):int(1.50 * SR)], 0.02, 0.12), "highpass", 90), "lowpass", 2200)
lead2 = np.argmax(np.abs(c2) > np.abs(c2).max() * 0.1) / SR
pk100 = lambda x: max(np.sqrt(np.mean(x[k:k + 4800] ** 2)) for k in range(0, len(x) - 4800, 480))
c1_pk = pk100(v[int(30.45 * SR):int(31.0 * SR)].mean(1))
c2 = c2 * (c1_pk / (pk100(c2) * np.cos(np.pi / 4 * 0.05) / 1.0 * (np.cos(np.pi / 4 * 0.95) + np.sin(np.pi / 4 * 0.95)) / 2)) * 10 ** (-1.0 / 20)  # loudest 100 ms (as the stereo mean) 1 dB under the first catch
p = np.pi / 4 * (1 - 0.05)
c2s = np.stack([c2 * np.cos(p), c2 * np.sin(p)], 1)
i2 = int((CATCH2 - lead2) * SR)
v[i2:i2 + len(c2s)] += c2s
out["voice"] = v
CATCH2_END = round((i2 + len(c2s)) / SR, 3)

DUCKS = [(30.40, 31.05, -8.0), (31.30, 32.20, -8.0), (CATCH2 - 0.1, CATCH2_END, -8.0)]  # (from, to, CARVE dB)
duck_w = np.zeros(N_NEW)
carve = np.zeros(N_NEW)
sm = np.ones(int(0.25 * SR)) / int(0.25 * SR)
for s0, s1, cdb in DUCKS:
    k = np.zeros(N_NEW)
    k[int(s0 * SR):int(s1 * SR)] = 1.0
    k = np.convolve(k, sm, mode="same")
    duck_w = np.maximum(duck_w, k)
    carve = np.minimum(carve, cdb * k)
mus = out["music"]
vb = filt(filt(mus, "highpass", 900), "lowpass", 2400)  # zero-phase, so mus - vb is the rest of the music
mus = (mus - vb) + vb * (10 ** (carve / 20))[:, None]
out["music"] = mus * (10 ** (DUCK * duck_w / 20))[:, None]

# ---- bus, as mix_s1.py
sdir = HERE / "stems-music-06-ref-snehithane-PRIVATE-trim"
sdir.mkdir(exist_ok=True)
for k, x in out.items():
    write(sdir / f"{k}.wav", x)
mix = out["voice"] + out["rain"] + out["fx"] + out["music"]
mix[:int(0.12 * SR)] *= np.linspace(0, 1, int(0.12 * SR))[:, None]
mix[-int(0.05 * SR):] *= np.linspace(1, 0, int(0.05 * SR))[:, None]
pre = sdir / "_premix.wav"
write(pre, mix)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(pre), "-af",
                f"volume={GAIN_DB:.2f}dB,aresample=192000,alimiter=limit=0.8035:attack=1:release=150:asc=1:level=0,"
                f"aresample=48000", "-c:a", "pcm_s24le", str(HERE / "S1-FINAL-snehithane.wav")], check=True)
pre.unlink()
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(HERE / "S1-FINAL-snehithane.wav"), "-c:a", "libmp3lame",
                "-b:a", "192k", str(HERE / "S1-FINAL-snehithane.mp3")], check=True)

# ---- no music: the main no-music mix (stems/, = old S1-FINAL-nomusic) cut at the new scene end, with the same
# cry fix (its voice and fx stems are identical to the music mix's; only its rain differs: no rain_trim)
nm = (out["voice"][:a] + load(HERE / "stems/rain.wav")[:a] + load(HERE / "stems/fx.wav")[:a]).copy()
nm[:int(0.12 * SR)] *= np.linspace(0, 1, int(0.12 * SR))[:, None]
nm[-int(0.05 * SR):] *= np.linspace(1, 0, int(0.05 * SR))[:, None]
write(pre, nm)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(pre), "-af",
                f"volume={GAIN_DB:.2f}dB,aresample=192000,alimiter=limit=0.8035:attack=1:release=150:asc=1:level=0,"
                f"aresample=48000", "-c:a", "pcm_s24le", str(HERE / "S1-FINAL-nomusic.wav")], check=True)
pre.unlink()
print("final", N_NEW / SR, "s; nomusic", len(nm) / SR, "s")

# ---- timing.json: the new scene end and the cry beats
tj = json.loads((HERE / "timing.json").read_text())
tj["total"] = NEW_END
tj["file_length"] = round(N_NEW / SR, 3)
tj["music"] = "music-plans/06-ref-snehithane-PRIVATE.json"
b = tj["beats"]
b["scene_end"] = NEW_END
b["hold_on_knees"] = [b["hold_on_knees"][0], NEW_END]
b["his_cry"] = 30.52
b["his_cry_exhale"] = 31.4
b["his_cry_catch2"] = CATCH2
b["music_duck_under_cry"] = [[round(a0, 3), round(a1, 3)] for a0, a1, _ in DUCKS]
tj["note"] = ("Real times in seconds from the scene start. voice_on = first sound of the words. total = the cut to "
              "Scene 2 (34.67 since the 2 s end trim, trim_end_s1.py); the file runs on to 39.67 with the music "
              "ring-out (2.5 s fade at the end). Picture follows this.")
(HERE / "timing.json").write_text(json.dumps(tj, indent=1))
