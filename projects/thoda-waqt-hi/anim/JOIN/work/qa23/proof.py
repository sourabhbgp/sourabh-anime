"""qa23 proofs: before/after strips at each fixed window (24 fps), whole-file comparisons."""
import json, sys, subprocess
from pathlib import Path
import numpy as np
A = Path("/Users/sourabh/Desktop/sourabh-anime/projects/thoda-waqt-hi/anim")
sys.path.insert(0, str(A / "JOIN"))
import qafix_tools as Q
O = A / "JOIN/work/qa23/ba"
S2O, S2N = A / "S2/S2-slideshow-v13.mp4", A / "S2/S2-slideshow-v14.mp4"
S3O, S3N = A / "S3/S3-slideshow-v5d.mp4", A / "S3/S3-slideshow-v5e.mp4"
items = [  # (name, old, new, f0, f1) scene frames at 24 fps
    ("N2-match-cut", S2O, S2N, 0, 12), ("S9-eyes-start", S2O, S2N, 201, 213), ("S10-hard-cut", S2O, S2N, 398, 410),
    ("S11-inbetween", S2O, S2N, 518, 526), ("N4-1610", S2O, S2N, 560, 572),
    ("S12-S13-shot2-3", S3O, S3N, 120, 132), ("S15-settle", S3O, S3N, 128, 142), ("S14-slide", S3O, S3N, 142, 158),
    ("S16-phone", S3O, S3N, 380, 392), ("N5-dissolve-07c-08", S3O, S3N, 688, 704), ("S17-A-eyes", S3O, S3N, 740, 750),
    ("B9-S3-10", S3O, S3N, 900, 910), ("S18-fist", S3O, S3N, 952, 964)]
for name, old, new, a, b in items:
    Q.sheet([("before", a, list(Q.decode(old, a, b))), ("after", a, list(Q.decode(new, a, b)))],
            O / f"{name}-strip.jpg", sc=0.16)
res = {}
for tag, old, new in (("S2", S2O, S2N), ("S3", S3O, S3N)):
    rows, md5, pcm = Q.compare(old, new)
    ch = [r[0] for r in rows if r[2] > 1.0]
    rng = []
    for n in ch:
        if rng and n == rng[-1][1] + 1:
            rng[-1][1] = n
        else:
            rng.append([n, n])
    res[tag] = dict(frames=len(rows), frames_mean_diff_over_1=len(ch), ranges=rng,
                    audio_packets_identical=md5[0] == md5[1], audio_pcm_identical=pcm[0] == pcm[1])
(O / "compare.json").write_text(json.dumps(res, indent=1, default=str))
print(json.dumps(res, default=str)[:3000])
