"""Reel eight Scene 4 light, S4L-v3 = S4L-v2 (make_s4l2.py on make_s4l1.py, imported) with the full-film picture QA fixes
(render/new1-qa/PICTURE-QA.md, 2026-11-09):
1. shot 6 LOOK: base LOOK-A (near, paralysed right arm curled at her chest, far left arm reaching), blink LOOKA-BL, eyes to jug LOOKA-B;
2. shot 8 BELL-DOOR2 (room flipped) dropped: the bell insert (BELL-HAND) starts at 10.8 and takes both presses (clicks 11.2, 12.6);
3. swallow to cry: an 8-frame dip to near black, hard cut in the middle (no two faces);
4. cry to end wide: a 10-frame dissolve (was 1.2 s);
5. plug tilt ends with the socket and the plug at y ~950 to 1450 (above the caption area; the drawing has only 227 px of floor
   under the plug, so the socket cannot also sit below 1100 without inventing floor);
6. END-WIDE-B (in-place edit): the button hangs off the far rail by its cord, as in PLUG, no longer on the blanket;
7. lips close (REST) by 34.87 after "..ta"; one more small opening in the "b.. b.." hum (frames 983-984).
Audio: the assembler lays the fixed L3 audio; this file is muxed with audio-s4-light/mix-S4-L2.wav (same timing) for review.
Run (repo root): ~/Desktop/blender-experiments/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/s4-light/make_s4l3.py [frames...]"""
import os, sys, json, subprocess, numpy as np, cv2
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import make_s4l1 as m
# 7: mouths (must be set before make_s4l2 builds its mouth timeline)
mm = [e for e in m.MOUTH if e[0] < 1041] + [(1041, "PART"), (1046, "REST")]
mm = [e for e in mm if e[0] not in (980,)] + [(980, "B"), (983, "PART"), (985, "B")]
m.MOUTH[:] = sorted(mm)
import make_s4l2 as v2
P, FPS, W, HH, N, fr, cam, timeline = m.P, m.FPS, m.W, m.HH, m.N, m.fr, m.cam, m.timeline
AUD = v2.AUD

# 1: LOOK on LOOK-A
m.S[6] = (fr(6.9), "6 profile look", timeline(m.with_blinks([(fr(8.1), "LOOKA_b", 8)], [(fr(7.6), "LOOKA_bl", "LOOKA_half")], "LOOKA"), "LOOKA"),
          cam(6.75, 9.3, 1.02, 1.30, (.4, .45), (.33, .42)))
_plate = m.plate
def plate(name):
    if name == "LOOKA_half": return 0.5 * m.img("LOOKA") + 0.5 * m.img("LOOKA_bl")
    if name == "END-WIDE": return m.img("END-WIDE-B")
    return _plate(name)
m.plate = plate
# 2: drop shot 8; bell insert from 10.8 with both presses
m.ORDER.remove(8)
m.S[9] = (fr(10.8), "9 bell hand (both presses)", timeline([(fr(11.17), "BH_b", 2), (fr(11.5), "BELL-HAND-A", 2), (fr(12.55), "BH_b", 2),
                                                           (fr(13.03), "BELL-HAND-A", 2), (fr(13.6), "BH_c", 4)], "BELL-HAND-A"),
          cam(10.6, 14.1, 1.00, 1.05, (.45, .62), (.45, .6)))
m.XF[9] = 12
# 5: plug tilt
m.S[10] = (fr(14.1), "10 plug tilt", timeline([], "PLUG"), cam(14.1, 15.5, 1.90, 1.90, (.55, .52), (.72, .737)))
# 3, 4: transitions
m.XF[14] = 0; m.XF[15] = 10
F14 = m.S[14][0]; DIP = {-4: .8, -3: .55, -2: .3, -1: .1, 0: .1, 1: .3, 2: .55, 3: .8}
_frame = m.frame
def frame(f):
    out = _frame(f)
    if f - F14 in DIP: out = out * DIP[f - F14]
    return out
m.frame = frame

if __name__ == "__main__":
    R = f"{P}/render/s4-light"; out = f"{R}/S4L-v3.mp4"
    d = v2.shot_table(); d["transitions"] = {"into 14": "8-frame dip to near black, hard cut at 24.5", "into 15": "10-frame dissolve", "dropped": "shot 8 BELL-DOOR2"}
    json.dump(d, open(f"{R}/S4L-v3-shots.json", "w"), indent=1)
    only = [int(a) for a in sys.argv[1:]]
    if only:
        for f in only: cv2.imwrite(f"{R}/dbg_{f:04d}.png", np.clip(frame(f), 0, 255).astype(np.uint8))
        sys.exit()
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{HH}", "-r", str(FPS), "-i", "-",
                           "-i", AUD, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-b:a", "320k", "-t", str(m.DUR), "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for f in range(N):
        ff.stdin.write(np.clip(frame(f) + 0.5, 0, 255).astype(np.uint8).tobytes())
        if f % 200 == 0: print(f, flush=True)
    ff.stdin.close(); ff.wait(); print(out)
