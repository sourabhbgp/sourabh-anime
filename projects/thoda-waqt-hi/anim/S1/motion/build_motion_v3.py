"""Thoda Waqt S1 motion v3: motion v2 with the final shot made from ONE picture (2026-11-16).

Sourabh on v2: the push plate S1-08b4q (about 0:32) is wrong, the final frame S1-08c4q (0:34) is right: "both images
are the same, reuse that one with some zoom." So shot 15, from its join (32.15) to the last frame (39.67), is only
S1-08c4q: full picture (zoom 1.00) when it starts to come in, then the same steady creep as the v2 ending
(vA.CREEP, zoom +0.75% a second) toward his bowed head, never stopping. No S1-08b/b4q anywhere.
Second change in this round (Sourabh): "the air-flow approach only works on things far away (trees, flowers in the
distance). On close things (hair, near leaves, near cloth) it looks like a wave going through, which is wrong. Do not
use it there." So every flutter is gone (his hair, her hair, her hem and skirt) and the leaf layer keeps only the
DISTANT foliage regions (KEEP_LEAVES below, the shots.py ROI indices per plate); near or large-in-frame foliage
(overhanging canopies, potted plants, every plant in a close-up) is still. Rain, rings and drips are unchanged.
Everything else (timing, rain, drips, audio) is v2: this file only patches it.
Run with .venv-parler:
  python build_motion_v3.py [--fps 30] [--jobs 4]  -> ../S1-motion-v3.mp4 (or ../S1-motion-v3-30fps.mp4)
  python build_motion_v3.py --still T              -> work/v3/still_T.png
  python build_motion_v3.py --checks               -> work/v3/checks/ and work/v3/checks.json
"""
import os, subprocess, sys, tempfile
from pathlib import Path
from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build_motion_v2 as B              # noqa: E402  (v2: the settings, the hair, the weather)
import shots as S                        # noqa: E402
import shots_v2 as S2                    # noqa: E402

# the leaf ROIs (index into shots.V1[...]["leaves"] / V1_PILOT_LEAVES) that are DISTANT foliage: small on screen,
# beyond the characters' plane. Every other ROI (and every plate not listed) has no wind.
KEEP_LEAVES = {
    "S1-00w": [1, 2, 3],        # the far tree up the lane, the far houses' plants; not the overhanging canopy (0)
    "S1-01": [1, 2, 3],         # the house creeper and gate pot behind him, the plants over the far wall; not 0
    "S1-03c": [1], "S1-03d": [1],   # the far trees down the lane at the right edge; not the eave leaves (0)
    "S1-03ha": [],              # see CUSTOM_LEAVES: the bushes right behind the fence are large in frame
    "S1-05ta": [1, 2],          # the far trees (top right), the wall plants seen from high; not the near canopy (0)
    "S1-05pb": [1, 2], "S1-05pc": [1, 2],   # the far houses and trees down the lane; not the top canopy (0) or the
                                            # plants on the near wall at the right (3)
    # S1-06a/b: none (the leaves at the top right hang by the roof, large in a medium close-up)
    "S1-07a": [1, 2, 3, 4], "S1-07b": [1, 2, 3, 4], "S1-07c": [1, 2, 3, 4],   # the wide: all but the canopy (0)
    "S1-07t": [1, 2, 3],        # the top view: the yard and wall plants far below; not the canopy near the lens (0)
}
CUSTOM_LEAVES = {"S1-03ha": [(480, 150, 941, 360, 1.0)]}   # only the far trees above the fence behind her
for _n in list(S.V1):
    _full = S.V1[_n].get("leaves") or []
    S.V1[_n] = dict(S.V1[_n], leaves=CUSTOM_LEAVES.get(_n) or [_full[i] for i in KEEP_LEAVES.get(_n, [])
                                                              if i < len(_full)])
for _n in list(S.V1_PILOT_LEAVES):
    S.V1_PILOT_LEAVES[_n] = [S.V1_PILOT_LEAVES[_n][i] for i in KEEP_LEAVES.get(_n, [])]
S2.HIS_HAIR.clear()                      # his hair: no wind layer
_build_v2 = S2.build_v2


def build_v3(name, plate):
    cfg = _build_v2(name, plate)
    cfg["flutters"] = []                 # her hair, hem, skirt: still
    return cfg


S2.build_v2 = build_v3

vA = B.vA
FINAL = "S1-08c4q"
_last = vA.SHOTS[-1]
_last.update(ids=[FINAL], plates=[FINAL], fades=[], fixed={FINAL})
_a15 = vA.vis(_last["start"], _last["end"], False, True)[0]     # 32.15: shot 15 starts to come in


def creep_box(t):
    """S1-08c4q from the start of its join: zoom 1.00 at 32.15, then +CREEP a second toward his head, never stops."""
    return vA.at_zoom(1.0 + vA.CREEP * max(0.0, t - _a15), *_last["subj"][1])


vA.creep_box = creep_box                 # vA.box_for uses it for the shot's fixed plate

VER = "v3"
B.VER = VER
B.CHECK_DIR = CHECK_DIR = HERE / "work" / VER
RFPS = B.RFPS
OUT = HERE.parent / ("S1-motion-v3.mp4" if RFPS == 24 else f"S1-motion-v3-{RFPS}fps.mp4")
B.OUT = OUT
frame = B.frame


def render_chunk(job):
    f0, f1, path = job
    enc = subprocess.Popen(
        ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{B.W}x{B.H}", "-r", str(RFPS),
         "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-pix_fmt", "yuv420p", path],
        stdin=subprocess.PIPE)
    for n in range(f0, f1):
        enc.stdin.write(frame(n / RFPS).tobytes())
        if (n - f0) % 48 == 0:
            print(f"  [{os.getpid()}] {n / RFPS:.1f} s", flush=True)
    enc.stdin.close()
    enc.wait()
    return path


def render_full(jobs):
    from multiprocessing import get_context
    N = B.nframes_total()
    tmp = Path(tempfile.mkdtemp(prefix="s1v3_", dir=str(HERE / "work")))
    cuts = [round(N * k / jobs) for k in range(jobs + 1)]
    work = [(cuts[k], cuts[k + 1], str(tmp / f"part{k:02d}.mp4")) for k in range(jobs)]
    with get_context("spawn").Pool(jobs) as pool:
        parts = pool.map(render_chunk, work)
    lst = tmp / "list.txt"
    lst.write_text("".join(f"file '{p}'\n" for p in parts))
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-i", str(vA.AUDIO),
                    "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest",
                    "-movflags", "+faststart", str(OUT)], check=True)
    for p in parts:
        os.remove(p)
    lst.unlink()
    tmp.rmdir()
    print("wrote", OUT, N, "frames")


if __name__ == "__main__":
    if "--still" in sys.argv:
        t = float(B.arg("--still", 0))
        CHECK_DIR.mkdir(parents=True, exist_ok=True)
        Image.fromarray(frame(t)).save(CHECK_DIR / f"still_{t:.2f}.png")
    elif "--checks" in sys.argv:
        import checks_v1
        checks_v1.run(B)                 # B is patched (shot 15, no flutters, distant leaves only, CHECK_DIR v3)
    else:
        render_full(int(B.arg("--jobs", 4)))
