"""Thoda Waqt, Scene 2 audio for picture v12 (worker "trim2", 2026-11-17; anim/S2/TRIM-PROPOSAL.md, orchestrator GO).

v12 = S2-FINAL-v10b (mix_s2_v10.py --no-reprise) with 2.667 s of dead time taken out between her sitting down and his
lean: four cuts on held drawings, room tone only (no voice, breath, swallow or foley is touched). The same stems
(voice stems-A, room stems-norain, fx stems-v10, Scene 1's ring-out stems-norain/music) are cut at the same points with
a 60 ms equal-power crossfade inside the room bed, then the same master chain as mix_s2_v10.py.
Check: with no cuts the same code reproduces S2-FINAL-v10b.wav (residual printed).
Run:  .venv-voice/bin/python projects/thoda-waqt-hi/audio/S2/mix_s2_v12.py
Out:  S2-FINAL-v12.wav/.mp3, stems-v12/{voice,room,fx,ring}.wav, timing-v12.json (beats on the v12 clock)
"""
import json
import subprocess
from pathlib import Path

import numpy as np
import soundfile as sf

HERE = Path(__file__).resolve().parent
SR = 48000
MASTER_DB = json.loads((HERE.parent / "S1" / "timing.json").read_text())["master_gain_db"]   # 11.42
TJ = json.loads((HERE / "timing.json").read_text())
END11 = TJ["total"]                                   # 30.763
N11 = int(round(END11 * SR))

# (source start, length) on the v11 clock; lengths are multiples of 1/6 s (whole frames at 24 and 30 fps)
CUTS = [(17.8333333, 7 / 6), (20.8333333, 3 / 6), (22.3, 2 / 6), (23.4, 4 / 6)]
XF = 0.060                                            # equal-power crossfade, centred on each splice


def src_of(t_out):
    """v12 time -> v11 time."""
    off = 0.0
    for a, d in CUTS:
        if t_out + off >= a - 1e-9:
            off += d
    return t_out + off


def out_of(t_src):
    """v11 time -> v12 time (None inside a cut)."""
    off = 0.0
    for a, d in CUTS:
        if t_src >= a + d - 1e-9:
            off += d
        elif t_src >= a:
            return None
    return t_src - off


def load(p):
    x, sr = sf.read(p, dtype="float32", always_2d=True)
    assert sr == SR
    return x[:N11]


def cut(x):
    """Remove every CUT span; each splice is an equal-power crossfade of XF centred on it."""
    h = int(round(XF / 2 * SR))
    u = np.linspace(0, 1, 2 * h, dtype=np.float32)[:, None]
    fo, fi = np.cos(u * np.pi / 2), np.sin(u * np.pi / 2)
    out, pos = [], 0
    for a, d in CUTS:
        s, e = int(round(a * SR)), int(round((a + d) * SR))
        out.append(x[pos:s - h])
        out.append(x[s - h:s + h] * fo + x[e - h:e + h] * fi)
        pos = e + h
    out.append(x[pos:])
    return np.concatenate(out)


def master(x, path):
    x = x.copy()
    x[-int(0.05 * SR):] *= np.linspace(1, 0, int(0.05 * SR))[:, None]
    pre = HERE / "_premix_v12.wav"
    sf.write(pre, x, SR, subtype="FLOAT")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(pre), "-af",
                    f"volume={MASTER_DB:.2f}dB,aresample=192000,alimiter=limit=0.8035:attack=1:release=150:asc=1:"
                    "level=0,aresample=48000", "-c:a", "pcm_s24le", str(path)], check=True)
    pre.unlink()
    y, _ = sf.read(path, dtype="float32", always_2d=True)
    y[:240] *= np.linspace(0, 1, 240)[:, None]
    sf.write(path, y, SR, subtype="PCM_24")
    return y


def main():
    st = {"voice": load(HERE / "stems-A/voice.wav"), "room": load(HERE / "stems-norain/room.wav"),
          "fx": load(HERE / "stems-v10/fx.wav"), "ring": load(HERE / "stems-norain/music.wav")}
    # check: the uncut stems through this chain = S2-FINAL-v10b
    chk = master(sum(st.values()), HERE / "_chk_v10b.wav")
    ref, _ = sf.read(HERE / "S2-FINAL-v10b.wav", dtype="float32", always_2d=True)
    n = min(len(chk), len(ref))
    r = 20 * np.log10(np.sqrt(np.mean((chk[:n] - ref[:n]) ** 2)) / np.sqrt(np.mean(ref[:n] ** 2)) + 1e-12)
    (HERE / "_chk_v10b.wav").unlink()
    print(f"uncut rebuild vs S2-FINAL-v10b.wav: residual {r:.1f} dB")
    # nothing but room in the removed spans (and in the crossfade halves)
    for a, d in CUTS:
        s, e = int((a - XF) * SR), int((a + d + XF) * SR)
        for k in ("voice", "fx", "ring"):
            assert np.abs(st[k][s:e]).max() < 1e-4, (k, a, np.abs(st[k][s:e]).max())
    (HERE / "stems-v12").mkdir(exist_ok=True)
    cs = {k: cut(v) for k, v in st.items()}
    for k, v in cs.items():
        sf.write(HERE / "stems-v12" / f"{k}.wav", v, SR, subtype="FLOAT")
    out = HERE / "S2-FINAL-v12.wav"
    y = master(sum(cs.values()), out)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(out), "-c:a", "libmp3lame", "-b:a", "192k",
                    str(out.with_suffix(".mp3"))], check=True)
    end12 = len(y) / SR
    beats = {}
    for k, v in TJ["beats"].items():
        if isinstance(v, list):
            beats[k] = [None if out_of(x) is None else round(out_of(x), 3) for x in v]
        else:
            beats[k] = None if out_of(v) is None else round(out_of(v), 3)
    beats["scene_end"] = round(end12, 3)
    beats["settled_hold"] = [beats["settled_hold"][0], round(end12, 3)]
    beats["silence"] = [beats["silence"][0], round(out_of(19.263), 3)]
    lines = [dict(l, voice_on=round(out_of(l["voice_on"]), 3), end=round(out_of(l["end"]), 3)) for l in TJ["lines"]]
    json.dump(dict(scene="Thoda Waqt S2 v12", total=round(end12, 3), sample_rate=SR, master_gain_db=MASTER_DB,
                   from_v11=dict(total=END11, cuts=[dict(start=round(a, 4), length=round(d, 4),
                                                         out_at=round(a - sum(dd for aa, dd in CUTS if aa < a), 4)) for a, d in CUTS],
                                 crossfade=XF),
                   join=TJ["join"], lines=lines, beats=beats,
                   note="v12 clock (Scene 2 time 0 = Scene 1's cut). Beats inside a cut are None (silence end moved)."),
              open(HERE / "timing-v12.json", "w"), indent=1)
    print("done", out, f"{end12:.3f} s (v11 {END11}, cut {END11 - end12:.3f})")


if __name__ == "__main__":
    main()
