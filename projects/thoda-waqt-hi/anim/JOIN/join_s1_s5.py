"""Thoda Waqt: Scenes 1 to 5 joined into one reel draft (worker "join5", 2026-11-17; ANIM-BRIEF-JOIN-S1-S5.md).

join_s1_s4.py (worker "join") with Scene 5 added; S1 to S4 and their three joins are unchanged from it.

  S5 FINAL  anim/S5/S5-v2.mp4 (+30fps)               audio: audio/S5/S5-FINAL-music.wav (Simple Duet "the lift")
  4. S4 > S5  0.7 s DISSOLVE, centred on Scene 5's 0 = Scene 4's 7.25 (its file time 7.60). Scene 5's own file starts
     at its -0.35 (= Scene 4's file time 7.25) and already carries the whole dissolve: Scene 4's frames re-rendered by
     build_s4_v4.py with ONLY the title exit moved to 6.92..7.22 (S5 builder s4_frame), under S5-01. So the reel is
     Scene 4's file to its frame before 7.25, then Scene 5's file, exactly as anim/S5/S4S5-join-v2.mp4 (24 fps:
     S4 frames 0..173, then S5-v2 from its frame 0).
     30 fps: 7.25 s = 217.5 frames, and the S5 30 fps file's dissolve picked its Scene 4 frames by round(): 218, 218,
     220, 220, 222, 222 ... (Scene 4 at 15 fps under the dissolve). Here Scene 5 is laid at Scene 4's frame 217 and the
     dissolve frames are re-rendered live by the same S5 v2 builder with Scene 4 frames 217, 218, 219 ... (title exit
     as v2's); from the first frame with no Scene 4 in it the S5 file is used. The picture sits 1/60 s before its sound
     (the audio stays sample-exact on the designed 7.25 handover; 17 ms with the sound late is far inside lip sync).
     Sound: as mix_s5.py's join: Scene 4's file to its 7.25, then a 0.2 s equal-gain (linear) crossfade into Scene 5's
     file from its start. Scene 5's first 0.7 s carry Scene 4's own stems sample-exact (its music in its near-silent
     dip, out by S5 t 0.03; Simple Duet's lift in from -70 dB): one track, no jump.
  End: the reel stops at Scene 5's file end (S5 t 12.35, the laugh, no Scene 6 yet); sound fade over the last 0.55 s
     (the music runs on into Scene 6).

QA fix (worker qafix, 2026-11-17): S1 v11, S2 v13, S3 v5d = v10, v12, v5c with blockers B1-B6 as hard cuts
(spliced, audio identical; proofs anim/JOIN/work/qafix/). The join audio is the pre-fix join's stream, copied.
Scene 5 = v5 (worker s5laugh3, 2026-11-17: all three laugh, ANIM-BRIEF-S5-LAUGH3.md): S5-v5.mp4 (+30fps), its audio
audio/S5/S5-FINAL-music.wav (mix_s5.py v5); the 30 fps S4 > S5 dissolve heads re-rendered by build_s5_v5.
Everything below is join_s1_s4.py's text.

Every scene is its approved FINAL file; only the joins are built here. No scene's content is changed.

  S1 FINAL  anim/S1/S1-motion-v11.mp4 (+30fps)       audio: S1-FINAL-space-cut3642 WITHOUT the music stem (below)
  S2 FINAL  anim/S2/S2-slideshow-v13.mp4 (+30fps)    audio: S2-FINAL-v12 WITHOUT Scene 1's ring-out (below)
            (v12 = v11 with 2.667 s of dead time cut before his lean, worker "trim2", anim/S2/TRIM-PROPOSAL.md)
  S3 FINAL  anim/S3/S3-slideshow-v5d.mp4 (+30fps)    audio: audio/S3/S3-FINAL-music.wav (Simple Duet, CC BY)
  S4 FINAL  anim/S4/S4-v4.mp4 (+30fps)               audio: audio/S4/S4-v3-FINAL-music.wav (Simple Duet continued)

The joins (designed by each scene's builder; times on each scene's own clock):
  1. S1 > S2  HARD MATCH CUT on his hair at Scene 1's 37.0 (hold57; was 36.42) = Scene 2's 0 (S2 opens at Scene 1's last framing and
     zooms out). Picture: Scene 1's frames with t < 37.0, then Scene 2 from its frame 0. Sound: Scene 1's rain to the
     cut (30 ms equal-power tail over the cut, no click), Scene 2 from its 0 (rain has stopped: morning).
     The 3 s music fade across this cut belongs to the Instagram tracks placed in Edits at the very end: the masters
     carry NO licensed music (audio/S1/FINAL.md, HANDOFF-2026-11-17.md), so both no-music mixes are rebuilt here from
     the scenes' own stems and master chain (checked: adding the music back reproduces the approved files).
  2. S2 > S3  0.7 s DISSOLVE (time passes) from S2-16c, centred on Scene 3's 0, which sits 0.15 s before Scene 2's
     end (S3 builder: S2_AT0 = 30.613). Scene 3's own file starts at that centre and its first 0.35 s carries the S2
     side drawn by Scene 3's builder from Scene 2 **v8** (an older S2-16c plate and v8's camera: a different drawing
     and framing from v11's last shot). So the whole dissolve is rebuilt here: the S2 side is Scene 2 v11's own frames
     (its file to its last frame, then v11's builder rendering S2-16c past the end with its push continued at the same
     rate and the last sobs drawing held), the S3 side is Scene 3 v5c's builder rendering its first shot live (faces,
     friends and layers patches on). Mix k = ease_io((t + 0.35) / 0.7), as Scene 3's frame(). Sound as Scene 3's
     join(): Scene 2's last 0.35 s faded out (qsin), Scene 3 from its 0.
  3. S3 > S4  0.7 s DISSOLVE (months pass), centred on Scene 3's end 45.6 = Scene 4's 0, exactly as
     build_s4_v4.py join_final() (the approved S3S4-join-final.mp4): Scene 3's file frames, then S3-12 rendered live
     past 45.6 (its pull-back eases on to 1.00 at 45.95), mixed with Scene 4's file frames (its 0.35 s in-handle).
     Sound: Scene 3 faded out over 0.2 s (tri) from the dissolve start, Scene 4 (whose file starts at its -0.35 and
     already carries Scene 3's street tail and the Simple Duet continued) faded in over 0.2 s.
  End: the reel stops at Scene 4's file end (its out-handle, title gone); the sound fades over the last 0.55 s because
     the handle carries Scene 5's lead-in (the stall, -43 dB) and the music phrase that crosses into Scene 5.

Frame grid: each join is placed on a whole frame of the reel; where a designed offset is not a whole frame (24 fps:
S2>S3 30.613 -> 30.625; 30 fps: S2>S3 30.613 -> 30.600, S3>S4 45.25 -> 45.267) the scene is shifted by under half a
frame and its sound with it (lips stay on their words).

Loudness: the four scene mixes share Scene 1's master scale (gain 11.42 dB, the same limiter); the joined mix gets one
gain and a 4x-oversampled bus limiter (attack 1 ms, release 150 ms) to the delivery level of sound-mix: -14 LUFS
integrated, true peak -1.5 dBTP or lower, measured on the final MP4 after AAC, BUT with its other rule: the pre-limiter
peak at most 3 dB over the ceiling. The scenes' speech peaks already sit at their limiter, so the 3 dB rule decides
the gain (see build_audio) and the integrated level is reported, not forced.

Run (one at a time on the 16 GB Mac):
  .venv-parler/bin/python projects/thoda-waqt-hi/anim/JOIN/join_s1_s5.py [--fps 24|30]
     (renders the live join frames in two worker processes, then the audio, then the reel)
  --worker s2|s3 --fps N   internal: render the live frames of one builder into work/live<N>/
  --audio-only             only the audio (work/reel-<fps>.wav and the loudness report)
Out: thoda-waqt-S1-S5.mp4 (24 fps) / thoda-waqt-S1-S5-30fps.mp4, plan-s5-<fps>.json, audio-s5-<fps>.json; live frames in work/live<fps>/ (s5head_* at 30 fps).
"""
import json
import math
import subprocess
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ANIM = HERE.parent
PROJ = ANIM.parent
AU = PROJ / "audio"
ROOT = PROJ.parents[1]
W, H = 1080, 1920
SR = 48000


def arg(name, default):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default


FPS = int(arg("--fps", 24))
LIVE = HERE / "work" / f"live{FPS}"
LIVE.mkdir(parents=True, exist_ok=True)

SRC = {24: dict(s1=ANIM / "S1/steps/S1-motion-v14-steps.mp4", s2=ANIM / "S2/S2-slideshow-v14.mp4",
                s3=ANIM / "S3/S3-slideshow-v5g.mp4", s4=ANIM / "S4/S4-v5.mp4", s5=ANIM / "S5/S5-v6.mp4"),
       30: dict(s1=ANIM / "S1/steps/S1-motion-v14-steps-30fps.mp4", s2=ANIM / "S2/S2-slideshow-v14-30fps.mp4",
                s3=ANIM / "S3/S3-slideshow-v5g-30fps.mp4", s4=ANIM / "S4/S4-v5-30fps.mp4",
                s5=ANIM / "S5/S5-v6-30fps.mp4")}[FPS]
SUFFIX = __import__("os").environ.get("JOIN_SUFFIX", "")   # join8: e.g. "-qafix" -> a new file, the approved one kept
OUT = HERE / (f"thoda-waqt-S1-S5{SUFFIX}.mp4" if FPS == 24 else f"thoda-waqt-S1-S5{SUFFIX}-{FPS}fps.mp4")
TAG = f"s5-{FPS}{SUFFIX}"  # this builder's own plan/audio/work names (join_s1_s4.py's files are kept)

# ---------------------------------------------------------------- designed join points (each scene's own clock)
S1_CUT = {30: 1209 / 30, 24: 967 / 24}[FPS]   # final 2026-11-18: Sourabh's approved E3 ending (audio/edits-s1s2/LOOP.md):
                        # the cut 40.300 (30 fps frame 1209) in the middle of the song's loop repeat; 24 fps the nearest
                        # frame, 967 = 40.2917 (8 ms early). Scene 1 = v14-steps (footsteps fix) to its last frame
                        # (39.633 / 39.625), then S1's own renderer (build_motion_v13.frame) for the extra frames
                        # (worker_s1, LIVE/s1x_*.png): the last shot's creep push and the rain run on.
S1_CUT_HOLD57 = 37.0    # hold57 2026-11-18: the cut on Dil Ki Khamoshi's tonic (audio/edits-s1s2/AUDIO-QA.md; was 36.42 =
                        # Scene 1 v10's cut, build_motion_v10.py). S1 v13 runs to 39.67: its own push carries on, no redraw.
                        # 24 fps 888 frames, 30 fps 1110 frames: both exactly 37.000
S2_END = 30.763 - 16 / 6  # Scene 2 v12's clock end (v11 30.763 minus the four trim cuts, 2.667 s) = 28.0963
S2_AT0 = S2_END - 0.15  # Scene 3's 0 on Scene 2's clock: 0.15 s before its end (S3 build_slideshow_v5.py, there 30.613)
XIN = 0.7               # the S2 > S3 dissolve, -0.35 .. 0.35 on Scene 3's clock
S3_END = 45.6           # Scene 3's end = Scene 4's 0 (the S3 > S4 dissolve centre)
S4_T0 = -0.35           # Scene 4's file starts at its -0.35 (s4v3_clock.T0)
DIS = 0.7               # the S3 > S4 dissolve
S5_AT = 7.25            # Scene 5's file start (its t -0.35) on Scene 4's FILE clock (S4 t 6.90; S5 builder S4_FILE_AT)
S5_T0 = -0.35           # Scene 5's file starts at its -0.35; its 0 is the S4 > S5 dissolve centre
S5_DX = 0.7             # the S4 > S5 dissolve
S5_XF = 0.2             # the audio handover, equal-gain linear (mix_s5.py join)
END_FADE = 0.55


def nframes(p):
    return int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-count_packets", "-show_entries",
                               "stream=nb_read_packets", "-of", "csv=p=0", str(p)],
                              capture_output=True, text=True, check=True).stdout.strip())


def ease_io(x):
    x = min(1.0, max(0.0, x))
    return 0.5 - 0.5 * math.cos(math.pi * x)


def plan():
    """Frame indices of every piece of the reel, at FPS."""
    f = FPS
    n = {k: nframes(v) for k, v in SRC.items()}
    s1_n = math.ceil(S1_CUT * f - 1e-9)            # Scene 1 frames with t < S1_CUT (37.0: 888 / 1110)
    s3_at = round(S2_AT0 * f)                      # Scene 2 frame index that carries Scene 3's 0
    h = math.floor(XIN / 2 * f + 1e-9)             # dissolve frames each side of the centre (k = -h .. h)
    d1 = [dict(k=k, t3=k / f, s2=s3_at + k, w3=ease_io((k / f + XIN / 2) / XIN)) for k in range(-h, h + 1)]
    s4_at = round((S3_END + S4_T0) * f)            # Scene 3 frame index that meets Scene 4's frame 0
    d2 = []
    for i in range(n["s4"]):
        k = ease_io(i / f / DIS)
        if k >= 1 - 1e-4:
            break
        d2.append(dict(i=i, s3=s4_at + i, t3=(s4_at + i) / f, w4=k))
    # Scene 5: laid at Scene 4's frame s5_at (floor: 24 fps 174 exact; 30 fps 217.5 -> 217, the picture 1/60 s early).
    # The S5 file's dissolve frames show Scene 4 frame round((t + 7.60) * f) (its builder's s4_frame); where that is not
    # s5_at + i (30 fps: round-half-even gives 218, 218, 220, 220 ...) the frame is re-rendered live (d3).
    s5_at = math.floor(S5_AT * f + 1e-9)
    n_dx = math.ceil(S5_DX * f - 1e-9)            # S5 file frames with Scene 4 in them (t < 0.35)
    d3 = [dict(i=i, t5=S5_T0 + i / f, s4=s5_at + i, file_s4=int(round((S5_T0 + i / f + 7.60) * f))) for i in range(n_dx)]
    live5 = any(r["s4"] != r["file_s4"] for r in d3)
    s1_file = min(s1_n, n["s1"])
    pieces = [("s1", 0, s1_file)] + ([("s1x", s1_file, s1_n)] if s1_n > s1_file else []) + [("s2", 0, s3_at - h), ("d1", 0, len(d1)), ("s3", h + 1, s4_at), ("d2", 0, len(d2)),
              ("s4", len(d2), s5_at)] + ([("d3", 0, n_dx), ("s5", n_dx, n["s5"])] if live5 else [("s5", 0, n["s5"])])
    total = sum(b - a for _, a, b in pieces)
    r2 = s1_n / f
    r3 = r2 + s3_at / f
    r4 = r3 + s4_at / f
    r5 = r4 + s5_at / f
    return dict(fps=f, files={k: str(v.relative_to(PROJ)) for k, v in SRC.items()}, frames_in_files=n,
                pieces=pieces, total_frames=total, seconds=total / f, d1=d1, d2=d2, d3=d3 if live5 else [],
                reel_starts=dict(s1=0.0, s2=r2, s3=r3, s4=r4, s5=r5),
                s5_audio_at=r4 + S5_AT,
                shift_vs_design=dict(s2_after_s1=round(r2 - S1_CUT, 4), s3_on_s2=round(s3_at / f - S2_AT0, 4),
                                     s4_on_s3=round(s4_at / f - (S3_END + S4_T0), 4),
                                     s5_picture_on_s4=round(s5_at / f - S5_AT, 4), s5_sound_on_s4=0.0),
                live_s2=[r["s2"] for r in d1 if r["s2"] >= n["s2"]], live_s1=list(range(s1_file, s1_n)),
                live_s3_tail=[r["s3"] for r in d2 if r["s3"] >= n["s3"]])


# ---------------------------------------------------------------- live workers (one builder per process)
def worker_s1(P):
    """Scene 1 past its file end (final, E3 ending): build_motion_v13.frame at this fps (its own renderer; v14-steps only
    differs from v13 at ~16.8 to 19.8 s). Also renders the file's last frame to prove the renderer matches the file."""
    from PIL import Image
    sys.argv = [sys.argv[0], "--fps", str(FPS)]
    sys.path.insert(0, str(ANIM / "S1/motion"))
    import build_motion_v13 as V      # noqa: E402
    assert V.RFPS == FPS, (V.RFPS, FPS)
    for j in P["live_s1"]:
        Image.fromarray(V.frame(j / FPS)).save(LIVE / f"s1x_{j:05d}.png")
    last = P["live_s1"][0] - 1
    Image.fromarray(V.frame(last / FPS)).save(LIVE / f"s1x_check_{last:05d}.png")
    print("S1 extra frames", P["live_s1"][0], "to", P["live_s1"][-1], "rendered; check frame", last)


def worker_s2(P):
    """Scene 2 v12's S2-16c past its file end: shot 7's push continued (log-zoom, same rate), last sobs drawing held
    (build_slideshow_v12.live)."""
    sys.argv = [sys.argv[0], "--fps", str(FPS)]
    sys.path.insert(0, str(ANIM / "S2"))
    import build_slideshow_v12 as b2
    from PIL import Image
    assert abs(b2.SCENE_END - S2_END) < 1e-6, (b2.SCENE_END, S2_END)
    live = b2.live

    # check: the live renderer at the file's last frame against the builder's own frame()
    nl = P["frames_in_files"]["s2"] - 1
    ref = b2.frame(nl / FPS).astype(np.float32)
    chk = np.abs(live(nl / FPS).astype(np.float32) - ref).mean()
    print(f"s2 live vs builder frame() at {nl / FPS:.3f}: mean abs diff {chk:.3f}")
    for j in P["live_s2"]:
        Image.fromarray(live(j / FPS)).save(LIVE / f"s2_{j:05d}.png")
        print("s2 live", j, flush=True)


def worker_s3(P):
    """Scene 3 v5c's builder: the first shot alone (its S2 side is dropped: rebuilt from v12) and S3-12 past 45.6."""
    sys.argv = [sys.argv[0], "--fps", str(FPS), "--no-walk", "--json-only"]
    sys.path.insert(0, str(ANIM / "S3"))
    import build_slideshow_v5 as b3
    from PIL import Image
    # S3's own S2_AT0 (30.613) is on Scene 2 v11's clock; its S2 side is not used here (rebuilt from v12), only the
    # rule "0.15 s before Scene 2's end" is, so the check is on that offset
    assert abs((b3.S2_AT0 - 30.763) - (S2_AT0 - S2_END)) < 1e-9 and abs(b3.XIN - XIN) < 1e-9 and \
        abs(b3.SCENE_END - S3_END) < 1e-9
    first, lastshot = b3.SHOTS[0], b3.SHOTS[-1]

    def filef(j):
        o = subprocess.run(["ffmpeg", "-v", "error", "-i", str(SRC["s3"]), "-vf", f"select=eq(n\\,{j})", "-vsync", "0",
                            "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
        return np.frombuffer(o, np.uint8).reshape(H, W, 3).astype(np.float32)

    # checks: the live renders against Scene 3's own file where both exist (encode noise only)
    j = P["d1"][-1]["k"] + 1
    print(f"s3 head live vs file frame {j}: mean abs diff "
          f"{np.abs(np.clip(b3.render_shot(first, j / FPS) + 0.5, 0, 255).astype(np.uint8) - filef(j)).mean():.3f}")
    j = P["frames_in_files"]["s3"] - 1
    print(f"s3 tail live vs file frame {j}: mean abs diff "
          f"{np.abs(np.clip(b3.render_shot(lastshot, j / FPS) + 0.5, 0, 255).astype(np.uint8) - filef(j)).mean():.3f}")
    for r in P["d1"]:
        im = b3.render_shot(first, r["t3"])
        Image.fromarray(np.clip(im + 0.5, 0, 255).astype(np.uint8)).save(LIVE / f"s3head_{r['k'] + 50:03d}.png")
        print("s3 head", r["k"], flush=True)
    for j in P["live_s3_tail"]:
        im = b3.render_shot(lastshot, j / FPS)
        Image.fromarray(np.clip(im + 0.5, 0, 255).astype(np.uint8)).save(LIVE / f"s3tail_{j:05d}.png")
        print("s3 tail", j, flush=True)


def worker_s5(P):
    """Scene 5 v2's builder: the S4 > S5 dissolve frames with Scene 4 frames s5_at + i (30 fps only, see plan())."""
    sys.argv = [sys.argv[0], "--fps", str(FPS)]
    sys.path.insert(0, str(ANIM / "S5"))
    import build_s5_v6 as b5          # join8: S5 v6 (draws Scene 4 with build_s4_v5)
    from PIL import Image
    assert abs(b5.S4_FILE_AT - (S5_AT - S5_T0)) < 1e-9 and abs(b5.T0 - S5_T0) < 1e-9 and abs(b5.DX - S5_DX) < 1e-9
    charts = ANIM / "S5/work/charts-v6.json"
    keep = charts.read_bytes() if charts.exists() else None
    b5.make_charts()                                   # the mouth/uncle charts frame() reads (deterministic)
    if keep is not None:
        assert charts.read_bytes() == keep, "S5 charts changed"
    orig = b5.s4_frame

    def filef(j):
        o = subprocess.run(["ffmpeg", "-v", "error", "-i", str(SRC["s5"]), "-vf", f"select=eq(n\\,{j})", "-vsync", "0",
                            "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
        return np.frombuffer(o, np.uint8).reshape(H, W, 3).astype(np.float32)

    # check 1: the builder with its OWN s4_frame reproduces the file's dissolve frame (encode noise only)
    print(f"s5 live (file's s4 choice) vs file frame 3: mean abs diff "
          f"{np.abs(b5.frame(S5_T0 + 3 / FPS).astype(np.float32) - filef(3)).mean():.3f}", flush=True)
    S4 = b5.s4_mod()
    s4cache = {}

    def s4_seq(t):
        i = int(round((t - S5_T0) * FPS))
        idx = math.floor(S5_AT * FPS + 1e-9) + i
        if idx not in s4cache:
            s4cache[idx] = S4.frame(S4.T0 + idx / FPS).astype(np.float32)
        return s4cache[idx]

    b5.s4_frame = s4_seq
    # check 2: the first frame with no Scene 4 in it, live against the file
    j = len(P["d3"])
    print(f"s5 live vs file frame {j} (no Scene 4): mean abs diff "
          f"{np.abs(b5.frame(S5_T0 + j / FPS).astype(np.float32) - filef(j)).mean():.3f}", flush=True)
    for r in P["d3"]:
        Image.fromarray(b5.frame(r["t5"])).save(LIVE / f"s5head_{r['i']:03d}.png")
        print("s5 head", r["i"], "s4 frame", r["s4"], "(file had", r["file_s4"], ")", flush=True)
    b5.s4_frame = orig


# ---------------------------------------------------------------- audio
def load(p, start=0.0, dur=None):
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{start}", "-i", str(p)]
    if dur:
        cmd += ["-t", f"{dur}"]
    cmd += ["-ac", "2", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).copy()


def write(p, x, codec="pcm_s24le"):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", codec,
                    str(p)], input=np.ascontiguousarray(x, np.float32).tobytes(), check=True)


def master(x, gain_db, tag):
    """The scenes' master chain: gain, 4x-oversampled limiter at -1.9 dBFS (mix_s1/mix_s2/extend_cut_s1)."""
    pre = HERE / "work" / f"_pre_{tag}.wav"
    out = HERE / "work" / f"_m_{tag}.wav"
    write(pre, x, "pcm_f32le")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(pre), "-af",
                    f"volume={gain_db:.2f}dB,aresample=192000,alimiter=limit=0.8035:attack=1:release=150:asc=1:"
                    "level=0,aresample=48000", "-c:a", "pcm_f32le", str(out)], check=True)
    y = load(out)
    pre.unlink()
    out.unlink()
    return y


def resid_db(a, b):
    n = min(len(a), len(b))
    return 20 * np.log10(np.sqrt(np.mean((a[:n] - b[:n]) ** 2)) / np.sqrt(np.mean(b[:n] ** 2)) + 1e-12)


def scene1_nomusic(new=None):
    """extend_cut_s1.py's mix (S1-FINAL-space-cut3642) with the music stem left out; same rain, fx, voice, chain.
    hold57: the rain splice end NEW follows S1_CUT (37.0); the with-music check against the approved 36.42 file is
    built at NEW 36.42 (same code), so it still proves the chain; the delivered no-music mix uses S1_CUT."""
    s1 = AU / "S1"
    gain = json.loads((s1 / "timing.json").read_text())["master_gain_db"]
    sd = s1 / "stems-S1-FINAL-space-v12"   # qa1: S1 v12 audio (A2 ride, A5 rain shelf; mix_s1_v12.py)
    S = {k: load(sd / f"{k}.wav") for k in ["voice", "rain", "fx", "music"]}
    N = len(S["music"])
    OLD, G, X = 34.67, 0.80, 0.3
    main = np.zeros((N, 2), np.float32)
    m = load(s1 / "stems" / "rain-v12.wav")[:N]
    main[:len(m)] = m * G
    t = np.arange(N) / SR

    def ramp(a, b):
        return (np.clip((t - a) / (b - a), 0, 1) ** 0.5).astype(np.float32)

    def rain_at(NEW):
        main_x = main
        L = len(m) / SR                            # the main rain stem ends at 36.67
        if NEW - 0.1 + X > L - 0.02:              # 36.42: the splice ends 36.62, inside the stem: unchanged
            # hold57: the main rain must run past its stem end (to NEW + 0.2). It carries on with its own rain from
            # 2.5 s earlier (source 33.9 to 34.8, steady -53 dB, no event), joined by a 0.3 s equal-power crossfade
            # ending 0.02 s before the stem's end. Only for cuts after 36.42, so the 36.42 reference check is unchanged.
            DS, XF = 2.5, 0.3
            ext = np.zeros((N, 2), np.float32)
            ds = int(round(DS * SR))
            ext[ds:] = main[:N - ds]
            a = L - 0.02 - XF
            u = np.clip((t - a) / XF, 0, 1).astype(np.float32)
            main_x = main * np.cos(u * np.pi / 2)[:, None] + ext * np.sin(u * np.pi / 2)[:, None]
            assert NEW - 0.1 + X < L + DS - 0.05
        tail = np.zeros((N, 2), np.float32)
        d = int(round((NEW - OLD) * SR))
        tail[d:] = S["rain"][:N - d]
        w_in, w_out = ramp(OLD - X - 0.1, OLD - 0.1), ramp(NEW - 0.1, NEW - 0.1 + X)
        return S["rain"] * (1 - w_in)[:, None] + main_x * (w_in * (1 - w_out))[:, None] + tail * (w_in * w_out)[:, None]

    def build(with_music, NEW):
        x = S["voice"] + rain_at(NEW) + S["fx"] + (S["music"] if with_music else 0)
        x = x.astype(np.float32)
        x[:int(0.12 * SR)] *= np.linspace(0, 1, int(0.12 * SR))[:, None]
        x[-int(0.05 * SR):] *= np.linspace(1, 0, int(0.05 * SR))[:, None]
        return master(x, gain, "s1m" if with_music else "s1")

    ref = load(s1 / "S1-FINAL-space-cut3642-v12.wav")
    r = resid_db(build(True, 36.42), ref)
    print(f"S1 rebuild with music (NEW 36.42) vs S1-FINAL-space-cut3642-v12.wav: residual {r:.1f} dB")
    NEW = S1_CUT if new is None else new
    if NEW > 38.5:                                 # final (E3 cut 40.3): past the stems' end, the echo1/loop builder
        return scene1_long(NEW), r
    assert N > int((NEW + 0.05) * SR), "Scene 1 stems end before the cut"
    return build(False, NEW), r


def scene1_long(NEW, PAD=41.0):
    """audio/edits-s1s2/make_echo_cuts.scene1, copied unchanged (it made the approved E3 master cut's Scene 1 sound):
    scene1_nomusic with the stems padded with silence past 39.67 (voice ends 34.0, fx 33.4) and the main rain run on
    past 39.17 with a second splice from 7.0 s earlier (steady -53.7 dB, no event). Identical to scene1_nomusic up to
    39.1 (echo-cuts.json residual)."""
    s1 = AU / "S1"
    gain = json.loads((s1 / "timing.json").read_text())["master_gain_db"]
    sd = s1 / "stems-S1-FINAL-space-v12"
    N = int(PAD * SR)

    def pad(x):
        y = np.zeros((N, 2), np.float32)
        y[:len(x)] = x[:N]
        return y

    S = {k: pad(load(sd / f"{k}.wav")) for k in ["voice", "rain", "fx"]}
    n0 = len(load(sd / "voice.wav"))
    OLD, G, X = 34.67, 0.80, 0.3
    m = load(s1 / "stems" / "rain-v12.wav")
    main = pad(m * G)
    t = np.arange(N) / SR

    def ramp(a, b):
        return (np.clip((t - a) / (b - a), 0, 1) ** 0.5).astype(np.float32)

    L = len(m) / SR
    main_x = main
    for k, (DS, end) in enumerate([(2.5, L - 0.02), (7.0, L + 2.5 - 0.05)]):
        if k == 1 and NEW - 0.1 + X < L + 2.5 - 0.05:
            break
        XF = 0.3
        ext = np.zeros((N, 2), np.float32)
        ds = int(round(DS * SR))
        ext[ds:] = main[:N - ds]
        u = np.clip((t - (end - XF)) / XF, 0, 1).astype(np.float32)
        main_x = main_x * np.cos(u * np.pi / 2)[:, None] + ext * np.sin(u * np.pi / 2)[:, None]
    assert NEW - 0.1 + X < L + 7.0 - 0.05
    tail = np.zeros((N, 2), np.float32)
    d = int(round((NEW - OLD) * SR))
    tail[d:] = S["rain"][:N - d]
    w_in, w_out = ramp(OLD - X - 0.1, OLD - 0.1), ramp(NEW - 0.1, NEW - 0.1 + X)
    rain = S["rain"] * (1 - w_in)[:, None] + main_x * (w_in * (1 - w_out))[:, None] + tail * (w_in * w_out)[:, None]
    x = (S["voice"] + rain + S["fx"]).astype(np.float32)
    x[:int(0.12 * SR)] *= np.linspace(0, 1, int(0.12 * SR))[:, None]
    if NEW + 0.1 < n0 / SR:
        x = x[:n0]
    x[-int(0.05 * SR):] *= np.linspace(1, 0, int(0.05 * SR))[:, None]
    return master(x, gain, "s1echo")


def scene2_nomusic():
    """mix_s2_v12.py (S2-FINAL-v12: v10b's stems cut for the trim) with Scene 1's ring-out left out; same chain."""
    s2 = AU / "S2"
    gain = json.loads((AU / "S1" / "timing.json").read_text())["master_gain_db"]
    N = int(round(S2_END * SR))
    st = {k: load(s2 / f"stems-v12/{k}.wav")[:N] for k in ("voice", "room", "fx", "ring")}
    # join8: S2 v14 audio = v12's stems with mix_s2_v14's -2 dB ride on "nahi?" (voice stem 7.04 to 7.56)
    sys.path.insert(0, str(s2))
    import mix_s2_v14 as M14
    st["voice"] = (st["voice"] * M14.ride(len(st["voice"]))).astype(np.float32)

    def build(with_ring):
        x = (st["voice"] + st["room"] + st["fx"] + (st["ring"] if with_ring else 0)).astype(np.float32)
        x[-int(0.05 * SR):] *= np.linspace(1, 0, int(0.05 * SR))[:, None]
        y = master(x, gain, "s2m" if with_ring else "s2")
        y[:240] *= np.linspace(0, 1, 240)[:, None]
        return y

    ref = load(s2 / "S2-FINAL-v14.wav")
    r = resid_db(build(True), ref)
    print(f"S2 rebuild with ring-out vs S2-FINAL-v14.wav: residual {r:.1f} dB")
    return build(False), r


def fade(n, kind):
    u = np.linspace(0, 1, n, dtype=np.float32)
    if kind == "qsin":
        return np.sin(u * np.pi / 2)
    return u                                           # tri (linear)


def lufs(path):
    o = subprocess.run(["ffmpeg", "-nostats", "-i", str(path), "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    s = o[o.rfind("Summary:"):]
    i = float(s.split("I:")[1].split("LUFS")[0])
    lra = float(s.split("LRA:")[1].split("LU")[0])
    tp = float(s.split("Peak:")[1].split("dBFS")[0])
    return i, lra, tp


def build_audio(P):
    r = P["reel_starts"]
    s1, res1 = scene1_nomusic()
    s2, res2 = scene2_nomusic()
    s3 = load(AU / "S3/S3-FINAL-music.wav")
    s4 = load(AU / "S4/S4-v3-FINAL-music.wav")
    s5 = load(AU / "S5/S5-FINAL-music.wav")
    total = int(round(P["seconds"] * SR))
    mix = np.zeros((total + 2 * SR, 2), np.float32)
    at = {k: int(round(v * SR)) for k, v in r.items()}
    c5 = int(round(S5_AT * SR))                        # Scene 5's audio on Scene 4's file clock (sample-exact)
    at["s5a"] = at["s4"] + c5

    # 1. S1 > S2: Scene 1 to the cut, a 30 ms equal-power tail over it; Scene 2 from its 0
    xf = int(0.03 * SR)
    a = s1[:at["s2"] + xf].copy()
    a[at["s2"]:] *= fade(xf, "qsin")[::-1, None]
    mix[:len(a)] += a
    # 2. S2 > S3: Scene 2 with its last 0.35 s faded (qsin), Scene 3 from its 0 (S3 join())
    b = s2.copy()
    nf = int(round(XIN / 2 * SR))
    b[-nf:] *= fade(nf, "qsin")[::-1, None]
    mix[at["s2"]:at["s2"] + len(b)] += b
    # 3. S3 > S4: Scene 3 faded over 0.2 s (tri) from the dissolve start, Scene 4 faded in over 0.2 s (join_final())
    cut3 = at["s4"] - at["s3"]
    x2 = int(0.2 * SR)
    c = s3[:cut3 + x2].copy()
    c[cut3:] *= fade(x2, "tri")[::-1, None]
    mix[at["s3"]:at["s3"] + len(c)] += c
    x5 = int(round(S5_XF * SR))
    assert len(s4) >= c5 + x5, (len(s4), c5 + x5)
    d = s4[:c5 + x5].copy()
    d[:x2] *= fade(x2, "tri")[:, None]
    # 4. S4 > S5: Scene 4 to its file time 7.25, then 0.2 s equal-gain (linear) into Scene 5 from its start (mix_s5.py)
    d[c5:] *= fade(x5, "tri")[::-1, None]
    mix[at["s4"]:at["s4"] + len(d)] += d
    e = s5.copy()
    e[:x5] *= fade(x5, "tri")[:, None]
    mix[at["s5a"]:at["s5a"] + len(e)] += e
    assert at["s5a"] + len(e) >= total - int(0.05 * SR), ("Scene 5 audio shorter than its picture", at["s5a"] + len(e), total)
    mix = mix[:total]
    ef = int(END_FADE * SR)
    mix[-ef:] *= fade(ef, "qsin")[::-1, None]

    pre = HERE / "work" / f"reel-{TAG}-scenelevel.wav"
    write(pre, mix)
    i0, lra0, tp0 = lufs(pre)
    print(f"joined at the scenes' level: I {i0:.1f} LUFS, LRA {lra0:.1f}, TP {tp0:.1f}")
    # one reel gain + the bus limiter. sound-mix: the pre-limiter peak at most 3 dB over the ceiling (PROVEN). The
    # scenes' speech peaks already sit at their own limiter (-1.9 dBFS) with an integrated -18.7 LUFS (LRA ~22: no music
    # in Scenes 1 and 2), so -14 LUFS would need about 10 dB of limiting on every line; the 3 dB rule wins and the
    # integrated level is reported (the delivery level is reset once the Edits music is on).
    out = HERE / "work" / f"reel-{TAG}.wav"
    pk = float(np.abs(mix).max())
    ceil_db, over_db = -2.0, 3.0
    gain = ceil_db + over_db - 20 * np.log10(pk)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(pre), "-af",
                    f"volume={gain:.2f}dB,aresample=192000,alimiter=limit={10 ** (ceil_db / 20):.4f}:attack=1:"
                    "release=150:asc=1:level=0,aresample=48000", "-c:a", "pcm_s24le", str(out)], check=True)
    i1, lra1, tp1 = lufs(out)
    print(f"reel master: gain {gain:+.2f} dB -> I {i1:.1f} LUFS, LRA {lra1:.1f}, TP {tp1:.1f}")
    scen = {}
    for k, y in [("s1", s1[:at["s2"]]), ("s2", s2), ("s3", s3), ("s4", s4[:c5]), ("s5", s5)]:
        p = HERE / "work" / f"_lv_{k}.wav"
        write(p, y)
        scen[k] = lufs(p)
        p.unlink()
    rep = dict(fps=FPS, s1_residual_db=round(float(res1), 1), s2_residual_db=round(float(res2), 1),
               scene_lufs={k: dict(I=v[0], LRA=v[1], TP=v[2]) for k, v in scen.items()},
               joined_scene_level=dict(I=i0, LRA=lra0, TP=tp0), master_gain_db=round(float(gain), 2), limiter_ceiling_dbfs=ceil_db,
               prelimiter_peak_over_ceiling_db=over_db,
               reel_wav=dict(I=i1, LRA=lra1, TP=tp1))
    json.dump(rep, open(HERE / f"audio-{TAG}.json", "w"), indent=1)
    return out


# ---------------------------------------------------------------- picture
class Reader:
    def __init__(self, p):
        self.p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(p), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                                  stdout=subprocess.PIPE)
        self.i = -1
        self.cur = None

    def get(self, j):
        assert j >= self.i, (j, self.i)
        while self.i < j:
            buf = self.p.stdout.read(W * H * 3)
            if len(buf) < W * H * 3:
                return None
            self.cur = np.frombuffer(buf, np.uint8).reshape(H, W, 3)
            self.i += 1
        return self.cur

    def close(self):
        self.p.stdout.close()
        self.p.kill()


def png(p):
    from PIL import Image
    return np.asarray(Image.open(p).convert("RGB"))


def frames(P):
    R = {k: Reader(v) for k, v in SRC.items()}
    n = P["frames_in_files"]
    diffs = {}
    for kind, a, b in P["pieces"]:
        for j in range(a, b):
            if kind in ("s1", "s2", "s3", "s4", "s5"):
                yield R[kind].get(j)
            elif kind == "s1x":
                yield png(LIVE / f"s1x_{j:05d}.png")
            elif kind == "d3":
                yield png(LIVE / f"s5head_{P['d3'][j]['i']:03d}.png")
            elif kind == "d1":
                r = P["d1"][j]
                s2f = R["s2"].get(r["s2"]) if r["s2"] < n["s2"] else png(LIVE / f"s2_{r['s2']:05d}.png")
                s3f = png(LIVE / f"s3head_{r['k'] + 50:03d}.png")
                w = r["w3"]
                yield np.clip(s2f.astype(np.float32) * (1 - w) + s3f.astype(np.float32) * w + 0.5, 0, 255
                              ).astype(np.uint8)
            else:
                r = P["d2"][j]
                s3f = R["s3"].get(r["s3"]) if r["s3"] < n["s3"] else png(LIVE / f"s3tail_{r['s3']:05d}.png")
                s4f = R["s4"].get(r["i"])
                w = r["w4"]
                yield np.clip(s3f.astype(np.float32) * (1 - w) + s4f.astype(np.float32) * w + 0.5, 0, 255
                              ).astype(np.uint8)
    for x in R.values():
        x.close()


def main():
    P = plan()
    json.dump(P, open(HERE / f"plan-{TAG}.json", "w"), indent=1)
    if "--worker" in sys.argv:
        {"s1": worker_s1, "s2": worker_s2, "s3": worker_s3, "s5": worker_s5}[arg("--worker", "")](P)
        return
    print(json.dumps({k: P[k] for k in ("pieces", "total_frames", "seconds", "reel_starts", "shift_vs_design",
                                        "live_s2", "live_s3_tail", "s5_audio_at")}))
    if "--audio-only" not in sys.argv:
        py = sys.executable
        if P["live_s1"] and (not all((LIVE / f"s1x_{j:05d}.png").exists() for j in P["live_s1"]) or "--fresh" in sys.argv):
            subprocess.run([py, __file__, "--worker", "s1", "--fps", str(FPS)], check=True)
        for w in ("s2", "s3"):
            need = P["live_s2"] if w == "s2" else P["d1"]
            done = all((LIVE / f"s2_{j:05d}.png").exists() for j in P["live_s2"]) if w == "s2" else \
                all((LIVE / f"s3head_{r['k'] + 50:03d}.png").exists() for r in need) and \
                all((LIVE / f"s3tail_{j:05d}.png").exists() for j in P["live_s3_tail"])
            if not done or "--fresh" in sys.argv:
                subprocess.run([py, __file__, "--worker", w, "--fps", str(FPS)], check=True)
        if P["d3"] and (not all((LIVE / f"s5head_{r['i']:03d}.png").exists() for r in P["d3"]) or "--fresh" in sys.argv):
            subprocess.run([py, __file__, "--worker", "s5", "--fps", str(FPS)], check=True)
    wav = build_audio(P)
    if "--audio-only" in sys.argv:
        return
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
           "-i", "-", "-i", str(wav), "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "slow", "-crf", "16",
           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", str(SR), "-movflags", "+faststart", str(OUT)]
    enc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    k = 0
    for im in frames(P):
        assert im is not None, f"missing frame at reel frame {k}"
        enc.stdin.write(np.ascontiguousarray(im).tobytes())
        k += 1
        if k % 240 == 0:
            print("frame", k, flush=True)
    enc.stdin.close()
    enc.wait()
    assert k == P["total_frames"], (k, P["total_frames"])
    print("frames", k, "->", OUT)
    i, lra, tp = lufs(OUT)
    rep = json.load(open(HERE / f"audio-{TAG}.json"))
    rep["mp4"] = dict(I=i, LRA=lra, TP=tp)
    json.dump(rep, open(HERE / f"audio-{TAG}.json", "w"), indent=1)
    print(f"mp4 loudness: I {i:.1f} LUFS, LRA {lra:.1f}, TP {tp:.1f}")


if __name__ == "__main__":
    main()
