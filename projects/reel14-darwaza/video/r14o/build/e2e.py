"""end to end: decode r14n and r14o whole, per frame: identical / codec-only / changed; and the clips vs r14o."""
import subprocess, json, numpy as np
FB = 1080 * 1920 * 3
def pipe(p): return subprocess.Popen(["ffmpeg", "-v", "error", "-i", p, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
A, B = pipe("r14n/darwaza-r14n.mp4"), pipe("r14o/darwaza-r14o.mp4")
REP = [(2358, 2507), (2537, 2581), (2656, 2684), (2819, 2843), (2959, 3034), (3292, 3316), (3364, 3529), (3876, 4010)]
inrep = lambda f: any(a <= f < b for a, b in REP)
ident, codec, changed, other = 0, [], [], []
f = 0
while True:
    a = A.stdout.read(FB); b = B.stdout.read(FB)
    if len(a) < FB or len(b) < FB: break
    if a == b: ident += 1
    else:
        d = np.abs(np.frombuffer(a, np.uint8).astype(np.int16) - np.frombuffer(b, np.uint8).astype(np.int16))
        m = float(d.mean())
        (changed if inrep(f) else codec).append((f, round(m, 2)))
    f += 1
res = dict(frames=f, identical=ident, outside_ranges_not_identical=len(codec), outside_worst_mean=max([m for _, m in codec] or [0]),
           in_ranges_changed=len(changed), in_ranges_identical=sum(b - a for a, b in REP) - len(changed))
print(json.dumps(res)); json.dump(dict(res, codec_frames=codec[:400]), open("r14o/check-e2e.json", "w"), indent=1)
