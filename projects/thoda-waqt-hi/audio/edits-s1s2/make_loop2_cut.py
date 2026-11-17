"""Scene 1 loop repeat, version E2 (worker loop4, 2026-11-18, AUDIO-BRIEF-S1-LOOP2.md).
Measured first: the song Edits plays is NOT the reference recording after song 147.72 (probe export with K3b run to
152: from 147.72 Edits' version drops ~10 dB and modulates, Ebm > Eb7 > Ab from 149.17; the reference's G/C turnaround
> F at 148.30 does not exist in Edits). What Edits' song does after the C landing (145.97): C, C, then C with G on top
rising (147.15 to 147.70, the connecting chord), a short breath, and its next phrase strikes at 147.959 (bass attack).
So: the original runs on to 147.700 (the C bar with its G/C chord, fade 0.3), and the quiet copy of the loop strikes
its F where the song's own next phrase strikes (147.959 = reel 38.992; Edits frame snap puts it at 38.982).
Cut S1 > S2 at 40.467 (frame 1214) = the copy's F strike + 1.485 (half the loop, as E).
Picture: S1 v13 frames 0..1189 (to 39.633), then S1's own renderer (build_motion_v13.frame) for frames 1190..1213:
the last shot's camera creep (vA.CREEP) and the rain keep running on the real clock (render of f1189 matches the file:
blurred mean abs 1.08 vs 15 between frames 29 apart; frame steps across the seam 1.79 vs 1.70 around it). Then the
v2 cut from Scene 2's frame 1110 (morning unchanged).
Sound: make_echo_cuts.scene1(cut) (rain run on past 39.17 with the 7 s-back splice), the FULL bus, 30 ms tail, then
the v2 cut's sound from 37.0 at the cut.
Run: .venv-parler/bin/python projects/thoda-waqt-hi/audio/edits-s1s2/make_loop2_cut.py
Out: S1S2-master-cut-endE2-30fps.mp4, loop2-cut.json.
"""
import json
import subprocess
import sys

import numpy as np
from PIL import Image

import make_echo_cuts as M

J, E, HERE, SR, FPS = M.J, M.E, M.HERE, M.SR, M.FPS
CUT = 40.467
S1_LAST = 1189                          # v13's last frame (39.633)
EXT = HERE / "work-loop2" / "ext"


def render_ext(n1):
    sys.argv = [sys.argv[0], "--fps", "30"]
    sys.path.insert(0, str(M.PROJ / "anim/S1/motion"))
    import build_motion_v13 as V      # noqa: E402
    EXT.mkdir(parents=True, exist_ok=True)
    for n in range(S1_LAST + 1, n1):
        Image.fromarray(V.frame(n / FPS)).save(EXT / f"e{n:04d}.png")
    return S1_LAST + 1


def main():
    n1 = int(round(CUT * FPS))
    first = render_ext(n1)
    v2 = E.V2
    rest = J.load(v2)[int(round(37.0 * SR)):]
    nv2 = J.nframes(v2)
    xf = int(0.03 * SR)
    s1 = E.bus(M.scene1(CUT), "E2")
    c = int(round(CUT * SR))
    a = s1[:c + xf].copy()
    a[c:] *= J.fade(xf, "qsin")[::-1, None]
    mix = np.zeros((c + len(rest), 2), np.float32)
    mix[:len(a)] += a
    mix[c:] += rest
    wav = E.WORK / "endE2.wav"
    J.write(wav, mix)
    out = HERE / "S1S2-master-cut-endE2-30fps.mp4"
    fc = (f"[0:v]trim=end_frame={first},setpts=PTS-STARTPTS[a];[1:v]setpts=PTS-STARTPTS[x];"
          "[2:v]trim=start_frame=1110,setpts=PTS-STARTPTS[b];[a][x][b]concat=n=3:v=1:a=0,fps=30[v]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(E.S1V), "-framerate", "30", "-start_number", str(first),
                    "-i", str(EXT / "e%04d.png"), "-i", str(v2), "-i", str(wav),
                    "-filter_complex", fc, "-map", "[v]", "-map", "3:a", "-c:v", "libx264", "-preset", "slow",
                    "-crf", "14", "-pix_fmt", "yuv420p", "-r", "30", "-c:a", "aac", "-b:a", "320k", "-ar", "48000",
                    "-movflags", "+faststart", "-shortest", str(out)], check=True)
    nf = J.nframes(out)
    rep = {"cut": CUT, "cut_frame": n1, "rendered_frames": [first, n1 - 1], "frames": nf,
           "expected_frames": n1 + nv2 - 1110, "seconds": round(nf / FPS, 3), "file": out.name}
    print(rep, flush=True)
    (HERE / "loop2-cut.json").write_text(json.dumps(rep, indent=1))


if __name__ == "__main__":
    main()
