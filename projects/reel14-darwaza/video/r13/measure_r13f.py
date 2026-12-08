"""Reel 14 Darwaza r13 + the flight insert (video/r13: copy of sound/r13/measure_r13.py on reel-r13-flight.wav, the r13 clock; EVERY line): Whisper intelligibility of EVERY line on the reel mix (FIX-R6-SOUND-BRIEF.md).
For each line in reel-r13.json: Whisper large-v3-turbo (mlx_whisper, language hi) on the clean voice stem, then on the
mix as mono, a phone sim (mono, 300-3400 Hz band-pass) and phone sim + room noise (-30 dBFS); similarity (difflib on
the romanised text, as qa-r5b-audio.md) of each to the clean result. Pass: 0.95 or better on phone + noise.
Run from the repo root after mix_r13.py: .venv-voice/bin/python projects/reel14-darwaza/sound/r13/measure_r13.py
Writes sound/r13/whisper-r13-flight.json ("vs r12" columns compare with the sound agent's whisper-r13.json).
"""
import json, difflib
from pathlib import Path
import numpy as np
import soundfile as sf
import mlx_whisper
from scipy.signal import butter, sosfilt, resample_poly

D = Path("projects/reel14-darwaza/sound/r13")
J = json.load(open(D / "reel-r13.json"))
DS = 122 / 30
for L in J["lines"]:
    if L["at"] >= 41.167:
        L["at"] += DS; L["end"] += DS
J["lines"] = [L for L in J["lines"] if L["line"] != "s4 A"]
J["lines"].insert(8, dict(line="s4 A airport", text="Mummy! Pahunch gaya!", at=44.833, end=46.39))
SR = 48000
mix = sf.read(D / "reel-r13-flight.wav")[0].mean(1)
voice = sf.read(D / "stems-flight/voice.wav")[0].mean(1)
M = "mlx-community/whisper-large-v3-turbo"
rng = np.random.default_rng(6)


def bp(x): return sosfilt(butter(4, [300, 3400], "band", fs=SR, output="sos"), x)


def asr(x):
    y = resample_poly(x, 1, 3).astype(np.float32)
    y = y / (np.abs(y).max() + 1e-9) * 0.9
    r = mlx_whisper.transcribe(y, path_or_hf_repo=M, language="hi", temperature=0.0, condition_on_previous_text=False)
    return r["text"].strip()


def sim(a, b):
    from unicodedata import normalize
    f = lambda s: "".join(ch for ch in normalize("NFC", s) if ch.isalnum())   # noqa: E731
    return round(difflib.SequenceMatcher(None, f(a), f(b)).ratio(), 2)


REF = {"hook": "\u0906 \u0930\u0939\u0940 \u0939\u0942\u0901!"}   # the script text, for a clean-stem loop
W12 = {w["line"]: w for w in json.load(open("projects/reel14-darwaza/sound/r13/whisper-r13.json"))}
W12["s4 A airport"] = W12.get("s4 A", {})
out = []
for L in J["lines"]:
    a, b = int(max(0, L["at"] - 0.3) * SR), int((L["end"] + 0.35) * SR)
    clean = asr(voice[a:b]) if np.abs(voice[a:b]).max() > 1e-3 else asr(mix[a:b])   # s6 boy: in v7c's own mix (no stem): mono mix is the reference
    if len(clean) > 3 * len(L["text"]):                 # Whisper looped on the clean stem: use the script text
        clean = REF.get(L["line"], clean)
    m = mix[a:b]; ph = bp(m)
    noise = rng.normal(0, 1, len(ph)); noise = bp(noise) / np.sqrt(np.mean(bp(noise) ** 2)) * 10 ** (-30 / 20)
    r = dict(line=L["line"], text=L["text"], clean=clean)
    for k, x in (("mix_mono", m), ("phone", ph), ("phone_noise", ph + noise)):
        t = asr(x); r[k] = t; r[k + "_sim"] = sim(clean, t)
    r12c = W12.get(L["line"], {}).get("clean", "")
    r["phone_noise_vs_r12_clean"] = sim(r12c, r["phone_noise"]); r["clean_vs_r12_clean"] = sim(r12c, clean)
    out.append(r)
    print(r["line"], "| mono %.2f phone %.2f phone+noise %.2f | vs r12 clean: clean %.2f phone+noise %.2f" % (r["mix_mono_sim"], r["phone_sim"], r["phone_noise_sim"], r["clean_vs_r12_clean"], r["phone_noise_vs_r12_clean"]))
json.dump(out, open(D / "whisper-r13-flight.json", "w"), indent=1, ensure_ascii=False)
