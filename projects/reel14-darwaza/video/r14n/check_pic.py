#!/usr/bin/env python3
"""r14n: end-to-end picture check against r14m and the package clips (one decode pass).
Every r14m frame outside the replaced and deleted ranges must equal its r14n frame (shifted by the deletions before it)
pixel for pixel, except frames inside re-encoded GOPs (codec only, listed); every frame inside a replaced range is
compared with the clip's own decoded frame. Run: ../../.venv-parler/bin/python video/r14n/check_pic.py <r14n.mp4> <json>"""
import sys, subprocess, json
import numpy as np
W, H = 1080, 1920; FB = W * H * 3
P = "video/r14n/parts"
REP = [(606, 655, f"{P}/nearly/nearly-cab-r14m-606-655.mkv"), (919, 927, f"{P}/nearly/nearly-air-r14m-919-927.mkv"),
       (1095, 1110, f"{P}/nearly/nearly-flare-r14m-1095-1110.mkv"), (1507, 1512, f"{P}/nearly/nearly-m55-r14m-1507-1512.mkv"),
       (1945, 1966, f"{P}/nearly/nearly-trunk-r14m-1945-1966.mkv"), (2406, 2732, f"{P}/n9/s9-r14m-2406-2732.mkv"),
       (3000, 3039, f"{P}/n10/n10-3000-3039.mkv"), (3462, 3572, f"{P}/n10/n10-3462-3572.mkv"),
       (3720, 3756, f"{P}/n10/n10-3720-3756.mkv"), (3840, 3858, f"{P}/n10/n10-3840-3858.mkv"),
       (3900, 3982, f"{P}/n10/n10-3900-3982.mkv"), (4081, 4231, f"{P}/n10/n10-4081-4231.mkv")]
DEL = [(1547, 1586), (1626, 1635), (2732, 2875), (3063, 3084)]
def dec(p):
    return subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(p), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
def rd(d):
    b = d.stdout.read(FB); return None if len(b) < FB else np.frombuffer(b, np.uint8)
dm, dn = dec("video/r14m/darwaza-r14m.mp4"), dec(sys.argv[1])
rep_at = {a: (b, c) for a, b, c in REP}
outside_equal = outside_codec = 0; codec = []; ranges = {}
i = 0; o = 0
while True:
    if i in rep_at:
        b, c = rep_at[i]; dc = dec(c); ds = []
        for _ in range(i, b):
            rd(dm); y, z = rd(dn), rd(dc); o += 1
            ds.append(float(np.abs(y.astype(np.int16) - z).mean()))
        dc.kill()
        ranges[f"[{i},{b}) {c.split('/')[-1]}"] = dict(frames=b - i, mean=round(float(np.mean(ds)), 2), worst=round(max(ds), 2))
        i = b; continue
    if any(a <= i < b for a, b in DEL):
        rd(dm); i += 1; continue
    x = rd(dm)
    if x is None: break
    y = rd(dn)
    if y is None: break
    if np.array_equal(x, y): outside_equal += 1
    else:
        dd = np.abs(x.astype(np.int16) - y); outside_codec += 1; codec.append((i, o, int(dd.max()), round(float(dd.mean()), 2)))
    i += 1; o += 1
extra = rd(dn)
res = dict(r14m_frames_read=i, r14n_frames_read=o, r14n_has_extra_frames=extra is not None,
           outside_identical=outside_equal, outside_codec_only=outside_codec,
           outside_codec_worst_mean=max([c[3] for c in codec] or [0]), outside_codec_r14m_frames=[c[0] for c in codec],
           ranges=ranges)
json.dump(res, open(sys.argv[2], "w"), indent=1)
print(json.dumps({k: v for k, v in res.items() if k != "outside_codec_r14m_frames"}, indent=1))
