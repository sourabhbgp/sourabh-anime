"""v11 (Sourabh, 2026-10-30): he is not using his phone, so Mummy's "Phone rakho," is cut from her line (audio:
audio_full_v4.py fills 56.38-57.62 with room tone); her lips stay closed for that stretch, then "So jao. Kal Diwali hai."
Writes out/s5-v11-picture.mp4. Otherwise = v10.
v10 (QA full-v4 A#3): the held-breath MOUTH patch graded to N5g's own skin ring around the lips too (it carried a
lighter oval of skin); writes out/s5-v11-picture.mp4. Otherwise = v9.
v9 (qa-full-v3b #1 #2): the eye patch graded to N5g's own skin around it (no lighter, warmer patch); "Haan
Mummy": the m onset closed 2 frames (and the mm as v8). Writes out/s5-v11-picture.mp4.
v8 (qa-full-v2 #2-#4): eyes and mouth only (no brows/cheek/jaw), one change on step 3, the lips closed on
"Mummy"'s m and mm. Writes out/s5-v8-picture.mp4. v7: S5 v7 = S5 v6 (render_s5v6.py, unchanged) + Beta's expression states (ART-MAP 2026-10-29, face-only edits on the
N5g-ext canvas) cut on the sound cues while he is in frame before the reveal:
  steps 1, 3, 5   N5g-dart (eyes darting to the door); steps 2, 4, 6 back on N5g's own face (the darting)
  music cut       N5g-hold (lips pressed, breath held) through the silence
  the creak       N5g-flinch (eyes wider, brows up) to the reveal
Only his face region changes (the state minus N5g-ext, inside his face box). Writes out/s5-v7-picture.mp4 and the
599-frame join copy out/s5-v7-picture-trim.mp4 (as s5-v6).
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/v11/render_s5v7.py [--frames 47.5,55.0]
"""
import argparse
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import render_s5v6 as R  # noqa: E402

G, S, FPS, W, H_ = R.G, R.S, R.FPS, R.W, R.H_


def _big_of(n):
    im = Image.open(R.ART / f"{n}-hd.png").convert("RGB")
    sc = 2160 / 2057
    im = im.resize((round(im.size[0] * sc), round(im.size[1] * sc)), Image.LANCZOS)
    a = np.asarray(im).astype(np.float32)[:, 36:].copy()
    E = 5
    a[:E] = a[E]; a[:, -E:] = a[:, -E - 1:-E]; a[-E:] = a[-E - 1]
    return a[:2160, :1440]


_ext = _big_of("N5g-ext")
# qa-full-v2 #2/#3: only the EYES and the MOUTH change (never the brows, cheek or jaw): small feathered ellipses at
# N5g's own eyes and mouth; no darting alternation (the drawn dart looks away from the door): one change on step 3
_EYES = [((1225.0, 1756.0), (34.0, 25.0)), ((1315.0, 1748.0), (38.0, 27.0))]
_MOUTH = [((1233.0, 1828.0), (44.0, 20.0))]


def _ell(parts):
    m = np.zeros(R.yy.shape, np.float32)
    for (cx, cy), (rx, ry) in parts:
        m = np.maximum(m, ((((R.xx - cx) / rx) ** 2 + ((R.yy - cy) / ry) ** 2) < 1).astype(np.float32))
    return R.gaussian_filter(m, 4)[..., None]


M_EYES, M_MOUTH = _ell(_EYES), _ell(_MOUTH)
_fl, _ho = _big_of("N5g-flinch"), _big_of("N5g-hold")


def _state(eyes, mouth):
    """N5g's face with only the eyes and/or the mouth from a state"""
    a, m = _ext.copy(), np.zeros_like(M_EYES)
    if eyes is not None:  # v9: the patch graded to the skin ring around the eyes (N5g's own level and warmth)
        ring = (M_EYES[..., 0] < 0.02) & (_ell([((cx, cy), (rx * 1.6, ry * 1.8)) for (cx, cy), (rx, ry) in _EYES])[..., 0] > 0.5)
        k = _ext[ring].mean(0) / np.maximum(eyes[ring].mean(0), 1.0)
        a = a * (1 - M_EYES) + np.clip(eyes * k, 0, 255) * M_EYES
        m = np.maximum(m, M_EYES)
    if mouth is not None:  # v10: graded to the skin ring around the lips, as the eyes
        ring = (M_MOUTH[..., 0] < 0.02) & (_ell([((cx, cy), (rx * 1.7, ry * 2.2)) for (cx, cy), (rx, ry) in _MOUTH])[..., 0] > 0.5)
        k = _ext[ring].mean(0) / np.maximum(mouth[ring].mean(0), 1.0)
        a = a * (1 - M_MOUTH) + np.clip(mouth * k, 0, 255) * M_MOUTH
        m = np.maximum(m, M_MOUTH)
    return a, m


STATE = {"wide": _state(_fl, None), "wide+hold": _state(_fl, _ho), "flinch": _state(_fl, _fl)}
ST = S["steps"]
SCHED = [(G(ST[2]), G(S["cut"]), "wide"), (G(S["cut"]), G(S["creak"]), "wide+hold"),
         (G(S["creak"]), R.LEAN[0], "flinch")]

# qa-full-v2 #4: "Haan Mummy": the lips close on the m onset and on the middle mm (the envelope dip)
# v11: Mummy's lips closed over the cut "Phone rakho," (her first voiced frame = full-reel 56.40; the cut ends 57.62)
_mt0, _mst = R.LIP["N5j"]
_mst = np.array(_mst).copy()
_f0 = int(np.argmax(_mst > 0))
_mst[max(0, _f0 - 1):_f0 + int(round((57.62 - 56.40) * FPS))] = 0
R.LIP["N5j"] = (_mt0, _mst)
_t0, _st = R.LIP["N5g-r"]
_x = R.MB.dec(*R.MB.BE)
_w = int(R.MB.SR / FPS)
_e = np.array([np.sqrt((_x[i * _w:(i + 1) * _w] ** 2).mean()) if i * _w < len(_x) else 0.0 for i in range(len(_st))])
_st = _st.copy()
_runs, _i = [], 0
while _i < len(_st):
    if _st[_i] > 0:
        _j = _i
        while _j < len(_st) and _st[_j] > 0:
            _j += 1
        _runs.append((_i, _j))
        _i = _j
    else:
        _i += 1
if len(_runs) >= 2:  # the last voiced run is "Mummy"
    a0, a1 = _runs[-1]
    _st[a0:a0 + 2] = 0  # v9: the m onset closed 2 frames
    if a1 - a0 >= 5:  # the take says "Mummy" smoothly (no envelope dip): the mm sits about 55% into the word
        k = a0 + int(round(0.55 * (a1 - a0)))
        _st[k:k + 2] = 0
R.LIP["N5g-r"] = (_t0, _st)
MUMMY_RUN = _runs[-1] if _runs else None


def state_at(t):
    for t0, t1, n in SCHED:
        if t0 <= t < t1:
            return n
    return None


def frame_at(t, fi):
    n = state_at(t)
    if n is None:
        return R.frame_at(t, fi)
    a = R.door_plate(t, fi)
    s, m = STATE[n]
    a = a * (1 - m) + s * m
    if R.BIG_G is None:
        R.BIG_G = R.grade(R.BIG)
    z, cx, cy = R.cam(t)
    return R.view(R.pad(R.grade(a)), z, cx, cy)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--frames")
    args = ap.parse_args()
    f0, f1 = round(R.START * FPS), round(R.END * FPS)
    if args.frames:
        d = R.OUT / "frames" / "s5v11"
        d.mkdir(parents=True, exist_ok=True)
        for ts in args.frames.split(","):
            fi = round(float(ts) * FPS)
            Image.fromarray(R.finish(frame_at(fi / FPS, fi), fi)).save(d / f"f{fi:04d}.png")
        return
    dst = R.OUT / "s5-v11-picture.mp4"
    ff = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H_}", "-r", str(FPS),
         "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-tune", "grain", "-pix_fmt", "yuv420p",
         "-r", str(FPS), str(dst)], stdin=subprocess.PIPE)
    n = 0
    for fi in range(f0, f1):
        if n >= 599:  # the join copy: S5 is 599 frames in the reel (s5-v6-picture-trim)
            break
        ff.stdin.write(R.finish(frame_at(fi / FPS, fi), fi).tobytes())
        n += 1
    ff.stdin.close()
    ff.wait()
    print("wrote", dst, n, "frames; Mummy run", MUMMY_RUN, "states", list(R.LIP["N5g-r"][1]))


if __name__ == "__main__":
    main()
