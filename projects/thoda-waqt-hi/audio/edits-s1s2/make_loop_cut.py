"""Scene 1 loop repeat, version E (worker loop3, 2026-11-18, AUDIO-BRIEF-S1-LOOP.md). Our S1+S2 master cut with the
S1 > S2 cut at 39.067 (frame 1172) = B's 37.6 + half the loop (44 frames), the middle of the quiet repeat.
Same build as make_echo_cuts.py (S1 v13 to the cut, rain past 39.17 with the 7 s-back splice, Scene 2 from the v2 cut's
frame 1110 so the morning keeps its length), only the cut differs.
Run: .venv-parler/bin/python projects/thoda-waqt-hi/audio/edits-s1s2/make_loop_cut.py
Out: S1S2-master-cut-endE-30fps.mp4, loop-cut.json; loop-alone.wav (the loop from the reference recording).
"""
import json
import subprocess

import numpy as np

import make_echo_cuts as M

J, E, HERE, SR, FPS = M.J, M.E, M.HERE, M.SR, M.FPS
CUT = 39.067
REF = M.PROJ / "audio/S1/music-cands/11-ref-harrykehl-PRIVATE.wav"
REF_OFF = 123.2015                      # song = file + 123.2015 (sample cross-correlation with the Edits export, 0.976)
LOOP_IN, LOOP_OUT = 143.53, 146.53      # F bass attack 143.549 .. just before the next attack 146.536


def loop_alone():
    y = J.load(REF)
    a, b = int(round((LOOP_IN - REF_OFF) * SR)), int(round((LOOP_OUT - REF_OFF) * SR))
    x = y[a:b].copy()
    n = int(0.01 * SR)
    x[:n] *= np.linspace(0, 1, n)[:, None]
    x[-n:] *= np.linspace(1, 0, n)[:, None]
    J.write(HERE / "loop-alone.wav", x)


def main():
    loop_alone()
    v2 = E.V2
    rest = J.load(v2)[int(round(37.0 * SR)):]
    nv2 = J.nframes(v2)
    xf = int(0.03 * SR)
    s1 = E.bus(M.scene1(CUT), "E")
    c = int(round(CUT * SR))
    a = s1[:c + xf].copy()
    a[c:] *= J.fade(xf, "qsin")[::-1, None]
    mix = np.zeros((c + len(rest), 2), np.float32)
    mix[:len(a)] += a
    mix[c:] += rest
    wav = E.WORK / "endE.wav"
    J.write(wav, mix)
    n1 = int(round(CUT * FPS))
    out = HERE / "S1S2-master-cut-endE-30fps.mp4"
    fc = (f"[0:v]trim=end_frame={n1},setpts=PTS-STARTPTS[a];[1:v]trim=start_frame=1110,setpts=PTS-STARTPTS[b];"
          "[a][b]concat=n=2:v=1:a=0,fps=30[v]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(E.S1V), "-i", str(v2), "-i", str(wav),
                    "-filter_complex", fc, "-map", "[v]", "-map", "2:a", "-c:v", "libx264", "-preset", "slow",
                    "-crf", "14", "-pix_fmt", "yuv420p", "-r", "30", "-c:a", "aac", "-b:a", "320k", "-ar", "48000",
                    "-movflags", "+faststart", "-shortest", str(out)], check=True)
    nf = J.nframes(out)
    rep = {"cut": CUT, "cut_frame": n1, "frames": nf, "expected_frames": n1 + nv2 - 1110,
           "seconds": round(nf / FPS, 3), "file": out.name, "loop_source": [LOOP_IN, LOOP_OUT]}
    print(rep, flush=True)
    (HERE / "loop-cut.json").write_text(json.dumps(rep, indent=1))


if __name__ == "__main__":
    main()
