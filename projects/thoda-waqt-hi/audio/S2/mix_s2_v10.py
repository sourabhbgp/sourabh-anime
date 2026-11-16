"""Thoda Waqt, Scene 2 audio for picture v10 (written by the Scene 2 motion builder; mix_s2*.py and foley.py, the
audio agent's, are untouched). The QA-v9 sync fixes: the fx stem is rebuilt from foley_v10.py (same clips and levels
as foley.py, each sound moved onto its picture, none without a cause); everything else is S2-FINAL-reprise's stems
unchanged (voice: stems-A; room: stems-norain, no rain; Scene 1's 3 s ring-out: stems-norain/music; the scratch
reprise: stems-reprise/music2). Master: Scene 1's gain and limiter.
Check: the same code with foley.py reproduces stems-A/fx.wav (residual printed).
Run:  .venv-voice/bin/python projects/thoda-waqt-hi/audio/S2/mix_s2_v10.py
Out:  S2-FINAL-v10.wav/.mp3, stems-v10/fx.wav
      --no-reprise: S2-FINAL-v10b.wav/.mp3 = the same WITHOUT the scratch reprise (Sourabh: Scene 2's final music is an
      Edits track placed at the end): Scene 1's 3 s ring-out fade after the cut, then no music.
"""
import sys
import subprocess
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
src = (HERE / "mix_s2.py").read_text()
head = src.split("# ================================================================ FOLEY")[0]
g = {"__file__": str(HERE / "mix_s2.py"), "__name__": "mix_s2_head"}
exec(compile(head, "mix_s2_head", "exec"), g)
SR, N, load, write, db = g["SR"], g["N"], g["load"], g["write"], g["db"]


def peak_ctl(x, ceil, att=0.002, rel=0.08):          # as mix_s2.py
    from scipy.ndimage import maximum_filter1d
    a = np.abs(x).max(1)
    pk = maximum_filter1d(a, int(att * SR) * 2 + 1)
    gg = np.minimum(1.0, ceil / (pk + 1e-9))
    k = np.exp(-1 / (rel * SR))
    out = np.empty_like(gg)
    cur = 1.0
    for i in range(len(gg)):
        cur = gg[i] if gg[i] < cur else gg[i] + (cur - gg[i]) * k
        out[i] = cur
    return (x.T * out).T


def build_fx(foley_file):
    g["fx"] = np.zeros((N, 2), np.float32)
    exec((HERE / foley_file).read_text(), g)
    return peak_ctl(g["fx"], g["SPEECH_RMS"] * db(6.0))


ref = load(HERE / "stems-A" / "fx.wav")[:N]
chk = build_fx("foley.py")
print("rebuilt fx (foley.py) vs stems-A/fx.wav: residual %.1f dB" %
      (20 * np.log10(np.sqrt(np.mean((chk - ref) ** 2)) / np.sqrt(np.mean(ref ** 2)) + 1e-12)))
fx = build_fx("foley_v10.py")
write(HERE / "stems-v10" / "fx.wav", fx)
st = {"voice": load(HERE / "stems-A" / "voice.wav")[:N], "room": load(HERE / "stems-norain" / "room.wav")[:N],
      "ring": load(HERE / "stems-norain" / "music.wav")[:N], "rep": load(HERE / "stems-reprise" / "music2.wav")[:N]}
NO_REP = "--no-reprise" in sys.argv
mix = st["voice"] + st["room"] + fx + st["ring"] + (0 if NO_REP else st["rep"])
mix[-int(0.05 * SR):] *= np.linspace(1, 0, int(0.05 * SR))[:, None]
pre = HERE / "_premix_v10.wav"
write(pre, mix)
out = HERE / ("S2-FINAL-v10b.wav" if NO_REP else "S2-FINAL-v10.wav")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(pre), "-af",
                f"volume={g['MASTER_DB']:.2f}dB,aresample=192000,alimiter=limit=0.8035:attack=1:release=150:asc=1:level=0,"
                "aresample=48000", "-c:a", "pcm_s24le", str(out)], check=True)
pre.unlink()
y = load(out)
y[:240] *= np.linspace(0, 1, 240)[:, None]
write(out, y)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(out), "-c:a", "libmp3lame", "-b:a", "192k",
                str(out.with_suffix(".mp3"))], check=True)
print("done", out)
