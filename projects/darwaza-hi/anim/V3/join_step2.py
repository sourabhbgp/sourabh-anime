"""Darwaza v3 step 2: the final join. Blends the scene segments (step2/seg-*.mov + .json, silent, reel clock, handles)
with the joins exactly as step 1 has them (build_v3.py: hard, soft n frames, dissolves 1.6 s into Scene 1, 1.3 s into
Scene 2, konte's 0.8 / 0.6 / 1.0 s), black from bell 8, and muxes the approved v3b mix unchanged (AAC 320k, the same
as step 1). Any shot no segment covers is rendered as step 1 (so a partial join can be checked before every segment
lands; the report lists them).

Weights: at reel time t each step 1 shot i has an on-screen weight k_i (build_v3.join_k, summing to 1). A segment's
frame already holds its own internal joins, and at its edges its shot runs on unblended, so the final frame is
sum over segments of seg_frame * (sum of k_i of its shots), plus step 1 renders for uncovered shots.
Run: H/py join_step2.py [--from T0 --to T1] [--out name.mp4]
"""
import json, subprocess, sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "step2/H"))
import seglib as L  # noqa: E402
B = L.B
W, H, FPS = B.W, B.H, B.FPS
SEG_DIR = HERE / "step2"
# a shot two segments carry: S3-07 (the floor, with E1-01 on the same locked plate) is drawn in seg-S3; seg-E1's head
# is a plain step 1 copy of it for the cut into E1-02, so seg-S3 wins
PREFER = {"S3-07": "S3", "E3-01": "E3"}


class Reader:
    def __init__(self, meta):
        self.meta = meta
        self.n0 = meta["first_frame"]
        self.cur = self.n0 - 1
        self.frame = None
        self.p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(SEG_DIR / meta["file"]), "-f", "rawvideo",
                                   "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)

    def get(self, n):
        if n < self.n0 or n >= self.n0 + self.meta["frames"]:
            raise IndexError(f"{self.meta['scene']}: reel frame {n} outside its segment")
        while self.cur < n:
            buf = self.p.stdout.read(W * H * 3)
            if len(buf) < W * H * 3:
                raise IOError(f"{self.meta['scene']}: short read at {self.cur + 1}")
            self.frame = np.frombuffer(buf, np.uint8).reshape(H, W, 3)
            self.cur += 1
        return self.frame


def load_segments():
    segs = []
    for j in sorted(SEG_DIR.glob("seg-*.json")):
        m = json.load(open(j))
        if (SEG_DIR / m["file"]).exists():
            segs.append(m)
    return segs


def main():
    args = sys.argv
    t_from = float(args[args.index("--from") + 1]) if "--from" in args else 0.0
    t_to = float(args[args.index("--to") + 1]) if "--to" in args else B.N_FRAMES / FPS
    out = HERE / (args[args.index("--out") + 1] if "--out" in args else "darwaza-v3-step2.mp4")
    segs = load_segments()
    owner = {}
    for m in segs:
        for sid in m["shots"]:
            if sid in owner and PREFER.get(sid) == owner[sid]["scene"]:
                continue
            if sid in owner and PREFER.get(sid) != m["scene"]:
                raise SystemExit(f"shot {sid} is in two segments: {owner[sid]['scene']} and {m['scene']}")
            owner[sid] = m
    uncovered = [s["id"] for s in B.SHOTS if s["id"] not in owner]
    print("segments:", [m["scene"] for m in segs], "| step 1 fallback for:", uncovered or "none")
    readers = {m["scene"]: Reader(m) for m in segs}
    n0, n1 = round(t_from * FPS), round(t_to * FPS)
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
           "-i", "-"]
    if n0 == 0:
        cmd += ["-i", str(B.AUDIO), "-map", "0:v", "-map", "1:a", "-c:a", "aac", "-b:a", "320k", "-ar", "48000"]
        if n1 < B.N_FRAMES:
            cmd += ["-shortest"]
    cmd += ["-c:v", "libx264", "-preset", "slow", "-crf", "16", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(out)]
    enc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for n in range(n0, n1):
        t = n / FPS
        if t >= B.BLACK_AT - 1e-6:
            enc.stdin.write(np.zeros((H, W, 3), np.uint8).tobytes())
            continue
        acc = np.zeros((H, W, 3), np.float32)
        wseg = {}
        for i, s in enumerate(B.SHOTS):
            if not (s["a"] - 1e-9 <= t < s["b"]):
                continue
            k = B.join_k(i, t)
            if k <= 1e-4:
                continue
            if s["id"] in owner:
                sc = owner[s["id"]]["scene"]
                wseg[sc] = wseg.get(sc, 0.0) + k
            else:
                acc += L.frame_t(t, [s["id"]], {}).astype(np.float32) * k
        for sc, k in wseg.items():
            acc += readers[sc].get(n).astype(np.float32) * k
        enc.stdin.write(np.clip(acc + 0.5, 0, 255).astype(np.uint8).tobytes())
        if (n - n0) % 300 == 0:
            print("frame", n, "/", n1, flush=True)
    enc.stdin.close()
    enc.wait()
    for r in readers.values():
        r.p.kill()
    print("wrote", out, n1 - n0, "frames; step 1 fallback:", uncovered or "none")


if __name__ == "__main__":
    main()
