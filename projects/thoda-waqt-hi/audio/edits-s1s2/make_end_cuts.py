"""Scene 1 song-ending auditions (worker end3, 2026-11-18, AUDIO-BRIEF-S1-END-AUDITION.md): our S1+S2 master cut at
three S1 > S2 cut times, for Edits. A = 37.0 (= S1S2-master-cut-v2-30fps.mp4), B = 37.6, C = 38.2.

Picture: Scene 1 v13 (30 fps) frames 0 .. cut, then the v2 master cut from its frame 1110 (Scene 2's 0) to its end
(the S2 > S3 dissolve end): every Scene 2 frame moves by (cut - 37.0).
Sound: Scene 1 rebuilt by join_s1_s5.scene1_nomusic(new=cut) (hold57's rain extension past the stem end, the rain stops
on the cut) through the FULL film's bus (gain +2.89 dB, audio-s7-30.json, the same 4x limiter at -2 dBFS), its 30 ms
equal-power tail over the cut, then the v2 master cut's sound from 37.0 laid at the cut.
Checks: S1 v13 frames 0..1109 = the v2 cut's (picture); the rebuilt A sound vs the v2 cut's sound 0..36.9 (residual).
Run: .venv-parler/bin/python projects/thoda-waqt-hi/audio/edits-s1s2/make_end_cuts.py
Out: S1S2-master-cut-end{A,B,C}-30fps.mp4 (A only for the check, the v2 file is A's master).
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
PROJ = HERE.parents[1]
sys.argv = [sys.argv[0], "--fps", "30"]
sys.path.insert(0, str(PROJ / "anim/JOIN"))
import join_s1_s5 as J  # noqa: E402

SR, FPS = J.SR, 30
V2 = HERE / "S1S2-master-cut-v2-30fps.mp4"
S1V = PROJ / "anim/S1/S1-motion-v13-30fps.mp4"
BUS = json.loads((PROJ / "anim/JOIN/audio-s7-30.json").read_text())["master_gain_db"]
CUTS = {"A": 37.0, "B": 37.6, "C": 38.2}
WORK = HERE / "work-end"
WORK.mkdir(exist_ok=True)


def frame(p, i):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-vf", f"select=eq(n\\,{i})", "-vframes", "1",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).astype(np.float32)


def bus(x, tag):
    pre, out = WORK / f"_pre_{tag}.wav", WORK / f"_bus_{tag}.wav"
    J.write(pre, x, "pcm_f32le")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(pre), "-af",
                    f"volume={BUS:.2f}dB,aresample=192000,alimiter=limit={10 ** (-2.0 / 20):.4f}:attack=1:"
                    "release=150:asc=1:level=0,aresample=48000", "-c:a", "pcm_f32le", str(out)], check=True)
    y = J.load(out)
    pre.unlink()
    out.unlink()
    return y


def main():
    rep = {"bus_gain_db": BUS}
    d = np.abs(frame(S1V, 1109) - frame(V2, 1109)).mean()
    rep["s1v13_vs_v2cut_frame1109_meanabs"] = round(float(d), 2)
    print("S1 v13 vs v2 cut, frame 1109:", d)
    v2a = J.load(V2)
    rest = v2a[int(round(37.0 * SR)):]
    nv2 = J.nframes(V2)
    xf = int(0.03 * SR)
    for k, cut in CUTS.items():
        s1, _ = J.scene1_nomusic(new=cut)
        s1 = bus(s1, k)
        c = int(round(cut * SR))
        a = s1[:c + xf].copy()
        a[c:] *= J.fade(xf, "qsin")[::-1, None]
        mix = np.zeros((c + len(rest), 2), np.float32)
        mix[:len(a)] += a
        mix[c:] += rest
        if k == "A":
            m = int(36.9 * SR)
            r = J.resid_db(mix[int(1 * SR):m], v2a[int(1 * SR):m])
            rep["A_rebuild_vs_v2cut_sound_1_to_36.9_residual_db"] = round(float(r), 1)
            print("A rebuild vs v2 cut sound:", r)
        wav = WORK / f"end{k}.wav"
        J.write(wav, mix)
        n1 = int(round(cut * FPS))
        out = HERE / f"S1S2-master-cut-end{k}-30fps.mp4"
        fc = (f"[0:v]trim=end_frame={n1},setpts=PTS-STARTPTS[a];[1:v]trim=start_frame=1110,setpts=PTS-STARTPTS[b];"
              "[a][b]concat=n=2:v=1:a=0,fps=30[v]")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(S1V), "-i", str(V2), "-i", str(wav), "-filter_complex",
                        fc, "-map", "[v]", "-map", "2:a", "-c:v", "libx264", "-preset", "slow", "-crf", "14",
                        "-pix_fmt", "yuv420p", "-r", "30", "-c:a", "aac", "-b:a", "320k", "-ar", "48000",
                        "-movflags", "+faststart", "-shortest", str(out)], check=True)
        nf = J.nframes(out)
        rep[k] = {"cut": cut, "cut_frame": n1, "frames": nf, "expected_frames": n1 + nv2 - 1110,
                  "seconds": round(nf / FPS, 3), "file": out.name}
        print(k, rep[k], flush=True)
    (HERE / "end-cuts.json").write_text(json.dumps(rep, indent=1))


if __name__ == "__main__":
    main()
