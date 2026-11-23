"""Render a builder2 segment (S1 or S2) in ONE process, frame by frame, with builder2's own Seg and plate functions
imported unchanged (step2/seglib.py + S1/build_s1.py or S2/build_s2.py). Their Pool(fork) render hung twice in
S1-07 (18:01 and 19:4x, right after frame 584) while single frames render fine; this avoids the fork pool.
Optional chunking: --part K N renders the K-th of N equal frame ranges to seg-<scene>.partK.mov (join with --concat).
Output and json exactly as their seglib.main writes them.
Run (from step2/H): ../../../H/py render_seg_single.py S1 [--part 0 2] | --concat S1 2
"""
import importlib.util, json, subprocess, sys, os
from pathlib import Path
import numpy as np

STEP2 = Path(__file__).resolve().parents[1]


def load(scene):
    d = STEP2 / scene
    sys.path.insert(0, str(STEP2))
    sys.path.insert(0, str(d))
    os.chdir(d)
    spec = importlib.util.spec_from_file_location(f"build_{scene.lower()}", d / f"build_{scene.lower()}.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def write_json(G, seg, scene, out):
    json.dump(dict(scene=scene, shots=[x["id"] for x in seg.shots], file=out.name, handle=G.HANDLE,
                   clock="reel seconds; frame k of the mov = reel frame first_frame + k", start=round(seg.t0, 3),
                   end=round(seg.t1, 3), handles=G.HANDLE, scene_start=G.SCENES[scene]["start"],
                   scene_end=G.SCENES[scene]["end"], first_frame=seg.n0, frames=seg.n1 - seg.n0, fps=G.FPS,
                   size=[G.W, G.H], rendered_by="joiner, single process (step2/H/render_seg_single.py)",
                   note="reel clock; frame k of the .mov = reel frame first_frame + k. The first shot is fully on "
                        "from the start and the last shot to the end: the joins into and out of the scene are made "
                        "by the joiner exactly as step 1 (build_v3.py)."),
              open(STEP2 / f"seg-{scene}.json", "w"), indent=1)


def main():
    a = sys.argv
    scene = a[1] if a[1] != "--concat" else a[2]
    if a[1] == "--concat":
        n = int(a[3])
        lst = STEP2 / f"seg-{scene}.parts.txt"
        lst.write_text("".join(f"file 'seg-{scene}.part{k}.mov'\n" for k in range(n)))
        out = STEP2 / f"seg-{scene}.mov"
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy",
                        str(out)], check=True, cwd=STEP2)
        m = load(scene)
        seg = m.G.Seg(scene, m.PLATES)
        write_json(m.G, seg, scene, out)
        print("concat", out)
        return
    m = load(scene)
    G = m.G
    seg = G.Seg(scene, m.PLATES)
    n0, n1 = seg.n0, seg.n1
    out = STEP2 / f"seg-{scene}.mov"
    if "--part" in a:
        k, n = int(a[a.index("--part") + 1]), int(a[a.index("--part") + 2])
        size = (n1 - n0 + n - 1) // n
        n0, n1 = seg.n0 + k * size, min(seg.n1, seg.n0 + (k + 1) * size)
        out = STEP2 / f"seg-{scene}.part{k}.mov"
    enc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s",
                            f"{G.W}x{G.H}", "-r", str(G.FPS), "-i", "-", "-c:v", "prores_ks", "-profile:v", "3",
                            "-pix_fmt", "yuv422p10le", "-vendor", "apl0", str(out)], stdin=subprocess.PIPE)
    for f in range(n0, n1):
        enc.stdin.write(seg.frame(f).tobytes())
        if (f - n0) % 60 == 0:
            print(scene, "frame", f, "of", n0, n1, flush=True)
    enc.stdin.close()
    enc.wait()
    if "--part" not in a:
        write_json(G, seg, scene, out)
    print("wrote", out, n1 - n0, "frames")


if __name__ == "__main__":
    main()
