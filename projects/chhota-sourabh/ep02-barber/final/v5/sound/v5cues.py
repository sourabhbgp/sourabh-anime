"""Ep 02 v5 sound cues (V5-SOUND-BRIEF.md): the opening's irritation sounds, shared by mix.py, mix_clean.py and
mix_preview.py when they are run for v5.

Opening cues come from final/open/timing-open5.json (agent v5-open) as soon as it exists, else from the stand-in
next to this file. Every cue after the opening (frame >= the opening's 176 frames: pickup, strokes, set-down, soft
snips) comes from final/timing.json exactly as built, so v4's later sounds are unchanged.

Sounds (all CC0, Freesound, rows in ../../../step1/sfx/src/sources.json):
  snip     792726 Scissor Snips (Colonnades): 6 snips, level -13.5 -> -11 dB and pitch 0 -> +1.5 semitones across
           the run, so the barber sounds like he speeds up; before each, 393059 Tijeras (sbaneat): its blade slide
           ("shh", about 70 ms) running into our click (the "k"), same level step and pitch
  tick     623624 Canvas tap (snoopcena), high-passed and pitched up: a soft cartoon-light landing; the nose-tuft
           landing (tuft_lands) is the clearest one
  sniff    67167 sniff.wav (jrssandoval), one short nasal inhale
  blow     432170 short blows/puffs of air from male mouth (rykenn), the 8.40 s "pff"
  flutter  569258 Whoosh (tiny) (Nakhas), soft attack, high-passed, very quiet: the tuft flying off
"""
import json
from pathlib import Path

FINAL = Path(__file__).resolve().parents[2]
REAL = FINAL / "open/timing-open5.json"
STANDIN = Path(__file__).resolve().parent / "timing-open5-standin.json"
OPEN_SOUNDS = {"snip", "tick", "puff", "blow", "sniff", "flutter", "exhale"}

SNIP_ON = [0.6965, 3.2974, 5.7339, 8.0337, 9.3809, 10.2106, 12.2557]   # same onsets as mix.py
SNIP_DB = (-13.5, -11.0)          # first -> last opening snip (peak, before the bus gain)
SNIP_ST = (0.0, 1.5)              # semitones, first -> last
TICK_DB, TICK_ST = -22.0, 5.0     # featured landings
TUFT_DB, TUFT_ST = -17.0, 3.0     # the nose-tuft landing: clearest, a little fuller
SNIFF_DB, BLOW_DB, FLUTTER_DB = -18.0, -15.0, -27.0
EXHALE_DB = -19.0
SLIDE_REL, SLIDE_DRIVE = 0.0, 3.0   # slide layer (no click): peak level with the snip's click, soft-clipped (denser)
TDIP_DB, TDIP_HALF, TDIP_RAMP, TDIP_OVER = -3.0, 0.075, 0.04, 1.0   # buried-tick dips (song 1-4 kHz louder than its opening median +1 dB)
DIP_DB, DIP_HALF, DIP_RAMP = -4.5, 0.12, 0.06   # preview song dip: about 0.3 s around the sniff and the blow, 60 ms ramps


def open_file():
    return REAL if REAL.exists() else STANDIN


def load_cues(timing=FINAL / "timing.json"):
    """Return (timing dict, sfx list, opening json path). sfx: the v5 opening cues + timing.json's cues after it."""
    T = json.loads(Path(timing).read_text())
    op = open_file(); O = json.loads(op.read_text())
    fps = O.get("fps", T["fps"]); nopen = O.get("frames", 176)
    later = [c for c in T["sfx"] if not (c["frame"] < nopen and c["sound"] in OPEN_SOUNDS)]
    cues = []
    def cue(sound, frame, **kw):
        cues.append(dict(sound=sound, frame=int(frame), t=round(frame / fps, 3), **kw))
    sn = sorted(O["snips"])
    for i, f in enumerate(sn):
        cue("snip", f, n=i + 1, of=len(sn), v5=True, note="opening snip, speeding up")
    tuft = O.get("tuft_lands")
    ticks = sorted(set(O.get("ticks", [])) | ({tuft} if tuft is not None else set()))[:6]
    for f in ticks:
        cue("tick", f, tuft=(f == tuft), v5=True, note="nose-tuft lands" if f == tuft else "hair lands on his face")
    if O.get("sniff") is not None:
        cue("sniff", O["sniff"], v5=True, note="nose wrinkles at the tuft")
    if O.get("blow") is not None:
        cue("blow", O["blow"], v5=True, note="he blows the tuft off (pff)")
    if O.get("exhale") is not None:
        cue("exhale", O["exhale"], v5=True, note="defeated little exhale, shoulders drop")
    if O.get("tuft_off") is not None:
        cue("flutter", O["tuft_off"], v5=True, note="tuft flies off")
    sfx = sorted(cues + later, key=lambda c: (c["frame"], c["sound"]))
    return T, sfx, op


def song_level(song, s0):
    """Callable (a, b) -> the song's median 10 ms level (dB, 1-4 kHz, the phone band) over reel window a..b, read
    from the song source; s0 = song source time at reel 0 (mix_preview: BAR_SNIP - first snip)."""
    import subprocess
    import numpy as np

    def at(a, b):
        x = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{s0 + a:.3f}", "-t", f"{b - a:.3f}", "-i", str(song),
                            "-ac", "1", "-ar", "48000", "-f", "f32le", "-"], capture_output=True, check=True).stdout
        x = np.frombuffer(x, np.float32).astype(float)
        X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / 48000); X[(f < 1000) | (f >= 4000)] = 0
        y = np.fft.irfft(X, len(x)); h = 480
        fr = [np.sqrt(np.mean(y[i:i + h] ** 2)) for i in range(0, len(y) - h, h // 2)]
        return 20 * np.log10(np.median(fr) + 1e-12)
    return at


def dips(sfx, song_at=None):
    """Preview song dips. About 0.3 s around the sniff and the blow (windows closer than 0.3 s merge: no pumping).
    With song_at (callable: reel window (a, b) -> the song's median 10 ms level in dB, 1-4 kHz), also a 3 dB, 0.15 s dip around each tick whose
    song neighbourhood is louder than the opening's median by TDIP_OVER dB (a buried tick); chosen from the song
    itself, so it follows the cues if they move. A tick dip within 0.3 s after a bigger dip starts where it ends."""
    w = sorted((c["t"] - DIP_HALF, c["t"] + DIP_HALF + 0.05) for c in sfx if c["sound"] in ("sniff", "blow", "exhale"))
    out = []
    for a, b in w:
        if out and a - out[-1][1] < 0.3:
            out[-1] = (out[-1][0], max(b, out[-1][1]))
        else:
            out.append((a, b))
    res = [(a, b, DIP_DB, DIP_RAMP) for a, b in out]
    if song_at is not None:
        import numpy as np
        med = float(np.median([song_at(x, x + 0.18) for x in np.arange(0.3, 5.8, 0.09)]))
        for c in sfx:
            if c["sound"] != "tick" or not c.get("v5"):
                continue
            a, b = c["t"] - TDIP_HALF, c["t"] + TDIP_HALF
            lv = song_at(c["t"] - 0.03, c["t"] + 0.15)      # the window check.py measures poke-out in
            c["song_over_median"] = round(lv - med, 1)
            if lv - med < TDIP_OVER:
                continue
            for a0, b0, d0, r0 in res:
                if d0 == DIP_DB and 0 <= a - b0 < 0.3:
                    a = b0
                if d0 == DIP_DB and a < b0 and b > a0:          # inside a bigger dip already
                    a = None; break
            if a is not None:
                res.append((a, b, TDIP_DB, TDIP_RAMP))
    return sorted(res)


def render(c, load, lvl, fade, put):
    """Place one v5 opening cue (load/lvl/fade/put are the calling mix script's helpers). True if handled."""
    if not c.get("v5"):
        return False
    s, t = c["sound"], c["t"]
    if s == "snip":
        k = (c["n"] - 1) / max(1, c["of"] - 1)
        db = SNIP_DB[0] + k * (SNIP_DB[1] - SNIP_DB[0]); st = SNIP_ST[0] + k * (SNIP_ST[1] - SNIP_ST[0])
        a = SNIP_ON[(c["n"] - 1) % len(SNIP_ON)]; r = 2 ** (st / 12); ps = f"asetrate={48000 * r:.1f},aresample=48000"
        put(fade(lvl(load(792726, a - 0.01, a + 0.30, ps), db), 0.003, 0.12), t - 0.01)
        # blade slide: 393059 from 0.300 s up to 1 ms before its own click (0.373 s), high-passed and soft-clipped to a
        # dense, crisp "shh" that runs into OUR click; its own click is left out so the two peaks never stack.
        # Pitch shift shortens it by r, so it is placed to end r-scaled on the click.
        import numpy as np
        x = load(393059, 0.300, 0.372, "highpass=f=1200," + ps)
        x = np.tanh(SLIDE_DRIVE * x / (np.max(np.abs(x)) + 1e-12))
        put(fade(lvl(x, db + SLIDE_REL), 0.02, 0.003), t - len(x) / 48000 - 0.001)
    elif s == "tick":
        db, st = (TUFT_DB, TUFT_ST) if c.get("tuft") else (TICK_DB - (c["frame"] % 3) * 0.7, TICK_ST + (c["frame"] % 2))
        r = 2 ** (st / 12)
        put(fade(lvl(load(623624, 0.0, 0.12, f"highpass=f=350,asetrate={48000 * r:.1f},aresample=48000,highpass=f=500"),
                     db), 0.002, 0.04), t - 0.004)
    elif s == "sniff":
        put(fade(lvl(load(67167, 1.44, 1.72, "highpass=f=250,lowpass=f=9000"), SNIFF_DB), 0.02, 0.06), t - 0.03)
    elif s == "blow":
        put(fade(lvl(load(432170, 8.40, 8.72, "highpass=f=150"), BLOW_DB), 0.004, 0.10), t - 0.02)
    elif s == "exhale":     # V5-BRIEF beat e: the same CC0 mouth-air file, another puff, low-passed and slow in: a small sigh out
        put(fade(lvl(load(432170, 4.48, 4.86, "highpass=f=200,lowpass=f=2600"), EXHALE_DB), 0.07, 0.2), t - 0.03)
    elif s == "flutter":
        put(fade(lvl(load(569258, 0.16, 0.42, "highpass=f=900,lowpass=f=8000"), FLUTTER_DB), 0.03, 0.10), t - 0.01)
    else:
        return False
    return True
