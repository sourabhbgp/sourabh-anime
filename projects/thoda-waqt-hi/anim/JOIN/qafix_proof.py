"""Before/after strips and the whole-file check for the QA fixes (worker qafix)."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import qafix_tools as Q

OUTD = Path(__file__).parent / "work" / "qafix"


def proof(old, new, items, tag):
    for name, a, b in items:
        Q.sheet([("before", a, list(Q.decode(old, a, b))), ("after", a, list(Q.decode(new, a, b)))],
                OUTD / f"{name}-before-after{tag}.jpg", sc=0.16)
    rows, md5, pcm = Q.compare(old, new)
    ch = [r for r in rows if r[1] > 0]
    kf, n = Q.keyframes(old)
    res = dict(old=str(old), new=str(new), frames=n, frames_differing=len(ch),
               differing_ranges=_ranges([r[0] for r in ch]), audio_packets_identical=md5[0] == md5[1],
               audio_pcm_identical=pcm[0] == pcm[1],
               outside_fix_windows_max_mean=None)
    return res, rows


def _ranges(ns):
    out = []
    for n in ns:
        if out and n == out[-1][1] + 1:
            out[-1][1] = n
        else:
            out.append([n, n])
    return out
