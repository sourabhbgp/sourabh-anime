"""Version E3: E2 without the pause (worker gapqa, 2026-11-18, AUDIO-BRIEF-E2-GAP.md).
Measured on E2: Edits' song plays its G/C chord at full to song 147.737 and changes section right there (hard -15 dB,
Eb/Gb from 147.74, = the strict beat after the 147.15 G/C onset); E2 faded K3b out from 38.433 (eating the chord's
loudest 0.15 s), then 0.20 s of digital silence, then the repeat struck at 38.949, 0.16 s behind the beat.
E3: repeat 5 frames earlier (clip 38.767, strike on the beat ~38.78), K3b full to 38.767 and a 1-frame crossfade.
Cut S1 > S2 moves with the repeat: 40.467 - 5 frames = 40.300 (frame 1209), same place in the repeat as E2.
Same build as make_loop2_cut.py but Scene 1 frames 0..1189 from S1-motion-v14-steps (approved footsteps fix,
only ~16.8 to 19.8 s differ from v13; orchestrator 2026-11-18) (to f1189, S1's own renderer for 1190..1208, then the v2 cut from S2 f1110).
Run: .venv-parler/bin/python projects/thoda-waqt-hi/audio/edits-s1s2/make_loop3_cut.py
Out: S1S2-master-cut-endE3-30fps.mp4, loop3-cut.json.
"""
import json
import subprocess

import numpy as np

import make_echo_cuts as M
import make_loop2_cut as L

J, E, HERE, SR, FPS = M.J, M.E, M.HERE, M.SR, M.FPS
CUT = 40.300
L.EXT = HERE / "work-gap" / "ext"
E.S1V = M.PROJ / "anim/S1/steps/S1-motion-v14-steps-30fps.mp4"


def main():
    n1 = int(round(CUT * FPS))
    first = L.render_ext(n1)
    v2 = E.V2
    rest = J.load(v2)[int(round(37.0 * SR)):]
    nv2 = J.nframes(v2)
    xf = int(0.03 * SR)
    s1 = E.bus(M.scene1(CUT), "E3")
    c = int(round(CUT * SR))
    a = s1[:c + xf].copy()
    a[c:] *= J.fade(xf, "qsin")[::-1, None]
    mix = np.zeros((c + len(rest), 2), np.float32)
    mix[:len(a)] += a
    mix[c:] += rest
    wav = E.WORK / "endE3.wav"
    J.write(wav, mix)
    out = HERE / "S1S2-master-cut-endE3-30fps.mp4"
    fc = (f"[0:v]trim=end_frame={first},setpts=PTS-STARTPTS[a];[1:v]setpts=PTS-STARTPTS[x];"
          "[2:v]trim=start_frame=1110,setpts=PTS-STARTPTS[b];[a][x][b]concat=n=3:v=1:a=0,fps=30[v]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(E.S1V), "-framerate", "30", "-start_number", str(first),
                    "-i", str(L.EXT / "e%04d.png"), "-i", str(v2), "-i", str(wav),
                    "-filter_complex", fc, "-map", "[v]", "-map", "3:a", "-c:v", "libx264", "-preset", "slow",
                    "-crf", "14", "-pix_fmt", "yuv420p", "-r", "30", "-c:a", "aac", "-b:a", "320k", "-ar", "48000",
                    "-movflags", "+faststart", "-shortest", str(out)], check=True)
    nf = J.nframes(out)
    rep = {"cut": CUT, "cut_frame": n1, "rendered_frames": [first, n1 - 1], "frames": nf,
           "expected_frames": n1 + nv2 - 1110, "seconds": round(nf / FPS, 3), "file": out.name}
    print(rep, flush=True)
    (HERE / "loop3-cut.json").write_text(json.dumps(rep, indent=1))


if __name__ == "__main__":
    main()
