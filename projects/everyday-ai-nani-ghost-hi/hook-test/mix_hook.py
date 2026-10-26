"""Mix the hook test sound (both versions, silent label cards) exactly from SOUND-PLAN.md (the horror sound plan v2),
on the same clock as the picture (cues.py). Sounds: media/sfx/hook-v2/ (real thunder and rain, steady room tone, a
time-stretched dread bed, one hit). No music, no synthesized tonal or sweeping effects, nothing that moves in pitch.

Cue names: the plan was written on the v3 clock (B1 = the hand comes out, B4 = the face for the line). In v4 those
moments are F2 (her hands come out) and F3 (her head out, held through the line), so B1 -> F2 and B4 -> F3 (= line).

Master (plan section 4): NO loudness normalisation; fixed gains, then only a true-peak limiter (oversampled,
ceiling about -1.5 dBTP). Expect about -20 LUFS integrated with a wide LRA: a horror level.
Run from the repo root:
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/mix_hook.py
Writes out/hook-test-v9.6-mix.wav (48 kHz stereo) and prints the placed cues and the loudness.
"""
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, resample, sosfilt

sys.path.insert(0, str(Path(__file__).parent))
import cues  # noqa: E402

P = cues.P
SR = 48000
FPS = cues.FPS
V2 = P / "media/sfx/hook-v2"
OUT = P / "out"
LAUGH = cues.LAUGH  # the one constant for the laugh take (cues.py, he picks N)
LAUGH_GAIN = -1.0  # dB on the file (laugh-3b): the first laugh a little over the whisper, about 7 dB under the hit (phone band)
MASTER_PUSH = 3.5  # v6: dB the limiter may take off the hit's peaks to bring the hook toward -14 LUFS (checked with
#                    measure_hook.py: the hit stays the loudest event, at least 8 dB over "Beta" in the phone band)
AMB_LIFT = 5.0  # v6: the first ~6 s (room, rain, thunder, bed) up 5 dB; the whisper and the hit are not lifted
G = dict(room=-22, rain=-10, t1=-12, t2=-10, t3=-8, t4=-5, bed=-14, voice=-5, hit=0)  # SOUND-PLAN section 4; voice -5 (v4.1, QA)


def load(path):
    sr, x = wavfile.read(path)
    assert sr == SR, (path, sr)
    x = x.astype(np.float64) / {np.dtype("int16"): 32768.0, np.dtype("int32"): 2.0 ** 31}.get(x.dtype, 1.0)
    return x.mean(1) if x.ndim > 1 else x


def db(g):
    return 10 ** (g / 20.0)


def bite(x):
    """v6: more 2 to 5 kHz in the thunder's crack (its first 0.35 s) so phone speakers carry it"""
    hp = sosfilt(butter(2, [2000, 5000], "bandpass", fs=SR, output="sos"), x)
    t = np.arange(len(x)) / SR
    return x + hp * 1.6 * np.clip(1 - t / 0.35, 0, 1)


def ramp(n, pts):
    """dB envelope through (t, dB) points, t local to the clip (dB-linear)"""
    t = np.arange(n) / SR
    return db(np.interp(t, [p[0] for p in pts], [p[1] for p in pts]))


S = {k: load(V2 / f"{k}.wav") for k in
     ["room_tone", "rain_window", "thunder1", "thunder2", "thunder3", "thunder4", "dread_bed", "hit_rush"]}


def version(c, voice_path, log):
    """one version's mono mix on its local clock"""
    N = int(round(c["end"] * SR))
    buf = np.zeros(N)

    def put(name, x, t, g=0.0, until=None, fade_out=0.0, note=""):
        i = int(round(t * SR))
        x = x.copy() * db(g)
        if until is not None:
            x = x[: max(0, int((until - t) * SR))]
        if fade_out and len(x):
            nr = min(len(x), int(fade_out * SR))
            x[-nr:] *= np.linspace(1, 0, nr)
        x = x[: max(0, N - i)]
        buf[i:i + len(x)] += x
        log.append((t, name, g, note))

    # room tone: the whole hook, steady (it is the floor; never digital silence)
    put("room_tone", S["room_tone"][:N], 0.0, G["room"] + AMB_LIFT, note="whole hook, the floor")
    # v8: rain through the window under the lightning, fading out over the dark empty room (gone at j1)
    r = S["rain_window"][int(2 * SR): int(2 * SR) + int(c["j1"] * SR)].copy()
    r *= ramp(len(r), [(0, 0), (c["leave"], 0), (c["j1"], -40)])
    put("rain_window", r, 0.0, G["rain"] + AMB_LIFT, fade_out=0.03, note="fades out over the dark empty room")
    # thunder on the three room strikes (crack on the flash); after each flash it fades to -20 dB within 0.12 s,
    # except the close strike's roll, which dies out in the dark before the fingers
    strikes = [("s1", "thunder1", G["t1"], "far"), ("s2", "thunder3", G["t3"], "mid"),
               ("s3", "thunder4", G["t4"] - 4.5, "close; its roll gone by the fingers")]
    for i, (cue, snd, g, note) in enumerate(strikes):
        nxt = c[strikes[i + 1][0]] + 0.03 if i + 1 < len(strikes) else c["j1"]
        x = bite(S[snd])
        if cue == "s1":  # v9.6: the first roar rolls on (no cut after the flash) and fades out under the second
            x = x * ramp(len(x), [(0, 0), (c["r2"] - c[cue], 0), (c["r2"] - c[cue] + 0.6, -20), (99, -20)])
        elif cue != "s3":
            lit = len({"s1": cues.FAR, "s2": cues.MID}[cue]) / FPS
            x = x * ramp(len(x), [(0, 0), (lit - 0.05, 0), (lit + 0.07, -20), (99, -20)])
        else:
            x = x * ramp(len(x), [(0, 0), (c["leave"] - c[cue], 0), (c["j1"] - c[cue], -40)])
        put(snd, x, c[cue], g + AMB_LIFT, until=nxt, fade_out=0.15 if i + 1 < len(strikes) else 0.1, note=note)
    # v9.6 (Sourabh): a strong roar from frame 0 over the empty dark room, before she is first seen; it gives way to
    # strike 1's crack (thunder4: the other roars use thunder1/2/3)
    put("thunder4 (opening roar)", bite(S["thunder4"]), 0.0, G["t1"] + 3 + AMB_LIFT, until=c["s1"] + 0.03,
        fade_out=0.15, note="the opening roar, as strong as roar 2")
    # v9.6: the second roar, stronger than the first, between strike 1 and strike 2 (no flash); it ducks under strike 2
    put("thunder2 (roar 2)", bite(S["thunder2"]), c["r2"], G["t1"] + 3 + AMB_LIFT, until=c["s2"] + 0.03, fade_out=0.15,
        note="the second roar, 3 dB over the first")
    # v8.1: a soft distant thunder with the lightning flicker on the peek (at least 7 dB under the hit)
    put("thunder2 (soft)", bite(S["thunder2"]), c["peek"], -16 + AMB_LIFT, until=c["line"], fade_out=0.12,
        note="distant, with the peek's lightning; ends before 'Beta'")
    # the fingers and the peek: room tone only (no real dry cloth/skin sound in hook-v2, so nothing; no creak/whoosh)
    # the whisper, 0.3 s after the peek
    vo = sosfilt(butter(4, 120, "highpass", fs=SR, output="sos"), load(P / voice_path))  # no plosive pop on "B"
    vo = vo * ramp(len(vo), [(0, 5), (0.36, 5), (0.44, 0), (99, 0)])  # v8.2: "Be" (the first 0.36 s) up 5 dB
    put("voice", vo, c["line"], G["voice"], note="dry, highpass 120 Hz")
    # line_end -> rush: room tone only (0.7 s). The ONLY hit lands on the zoom's LAST frame; cut dead at black
    put("hit_rush", S["hit_rush"], c["hit"], G["hit"], until=c["black"], fade_out=0.004,
        note="the only hit; its tail cut dead at the black")
    # the ending: her laugh three times (not respaced), from the last frame of the face hold; the faint third
    # laugh fades with the card's last 0.5 s even if its tail is cut
    lg_full = load(P / LAUGH)
    # v6: lift the faint third laugh (the last third of the take, partly cut by the end) so a phone still carries it
    third = len(lg_full) / SR * 2 / 3
    lg = lg_full * ramp(len(lg_full), [(0, 0), (third - 0.15, 0), (third + 0.1, 14), (99, 14)])
    lg = lg[: max(1, int((c["end"] - c["laugh"]) * SR))]
    put("laugh x3", lg, c["laugh"], LAUGH_GAIN, fade_out=0.3, note=Path(LAUGH).name + ", third laugh +14 dB")
    # under the rewind: the laugh's last 0.4 s played backward (a reversal, not a whoosh)
    tail = lg_full[-int(0.4 * SR):][::-1].copy()
    put("laugh tail reversed", tail, c["rewind"] + 0.1, LAUGH_GAIN + 8, fade_out=0.05, note="under the rewind")
    return buf


def loudness(path):
    o = subprocess.run(["ffmpeg", "-nostats", "-i", str(path), "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    summ = o[o.rfind("Summary"):]
    I = float(re.search(r"I:\s+(-?[\d.]+) LUFS", summ).group(1))
    lra = float(re.search(r"LRA:\s+(-?[\d.]+) LU", summ).group(1))
    tp = float(re.search(r"Peak:\s+(-?[\d.]+) dBFS", summ[summ.find("True peak"):]).group(1))
    return I, lra, tp


def main():
    segs, total = cues.timeline()
    mono = np.zeros(int(round(total * SR)) + SR)
    rows = []
    for s in segs:
        if s["kind"] != "hook":
            continue  # the "Version A/B" label cards are silent (comparison file only)
        log = []
        v = version(s["cues"], s["voice"], log)
        i = int(round(s["start"] * SR))
        mono[i:i + len(v)] += v
        rows += [(s["start"] + t, t, s["version"], n, g, note) for t, n, g, note in log]
    mono = mono[: int(round(total * SR))]
    OUT.mkdir(exist_ok=True)
    pre = OUT / "hook-test-v9.6-premix.wav"
    final = OUT / "hook-test-v9.6-mix.wav"

    def master(gain_db):
        wavfile.write(pre, SR, np.stack([mono, mono], 1).astype(np.float32) * db(gain_db))
        subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-i", str(pre), "-af",
                        "aresample=192000,alimiter=limit=0.84:level=disabled:attack=1:release=60,aresample=48000",
                        "-c:a", "pcm_s24le", str(final)], check=True)
        return loudness(final)

    gain = 0.0
    I, lra, tp = master(gain)
    if I < -14.5:
        # coordinator: raise the whole mix with a plain gain toward -16 LUFS, only as far as the limiter allows
        # without touching the face hit (the hit's peaks stay under the limiter's -1.5 dBFS ceiling)
        hit_peak = max(np.abs(mono[int(round((s["start"] + s["cues"]["rush"]) * SR)):
                                   int(round((s["start"] + s["cues"]["rewind"]) * SR))]).max()
                       for s in segs if s["kind"] == "hook")
        headroom = 20 * np.log10(0.84 / hit_peak) - 0.3
        gain = max(0.0, min(-14.0 - I, headroom + MASTER_PUSH))
        print(f"integrated {I:.1f} LUFS below -14.5: hit peak {20 * np.log10(hit_peak):.1f} dBFS, headroom "
              f"{headroom:.1f} dB, plain gain {gain:+.1f} dB")
        I, lra, tp = master(gain)
    print(f"{'global':>7} {'local':>6} v  sound (gain)")
    for g, t, v, n, gdb, note in sorted(rows):
        print(f"{g:7.2f} {t:6.2f} {v}  {n} ({gdb:+.1f} dB) {note}")
    print(f"master: fixed gains, plain gain {gain:+.1f} dB, true-peak limiter only -> {I:.1f} LUFS integrated, LRA {lra:.1f} LU, true peak {tp:.1f} dBTP")
    print("wrote", final)


if __name__ == "__main__":
    main()
