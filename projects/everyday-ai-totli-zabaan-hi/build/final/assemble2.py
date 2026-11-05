#!/usr/bin/env python3
"""film-FINAL2 / film-UNCUT2 (2026-11-06): assemble.py with (FINAL2) the MED press-1 trim taken out of CUTS_S45 and the S2d moment (J2 frames
1136..1291) re-rendered with the push moved up (build/f2/s2d.py, QA fault 2); (both) s78n frames 779..878 and 1155..1185 taken from
build/s78n2 (make_s78n2.py: QA faults 1 and 4), through the same colour path as make_s78n frames (build/f2/rt.py). Everything else as assemble.py.
UNCUT2 keeps film-UNCUT.mp4's AAC stream (its audio is unchanged). Run: ../../lab/draw-test/.venv/bin/python build/final/assemble2.py FINAL2|UNCUT2
Old doc: film-FINAL / film-UNCUT picture: scenes decoded (bt709, tv range), edited per build/final/edl.py, one H.264 crf 14 encode, then the wav from
final_audio.py muxed as AAC 256k. Run from the project: ../../lab/draw-test/.venv/bin/python build/final/assemble.py FINAL|UNCUT"""
import sys, os, subprocess, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from edl import *
os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, 'build/f2'); import cv2
CUTS_S45 = [c for c in CUTS_S45 if not c[0].startswith('MED')]   # FINAL2: both call button presses play
MODE = sys.argv[1]; W, H = 1080, 1920; FS = W * H * 3
class Src:
    def __init__(s, path, n):
        s.p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', path, '-frames:v', str(n), '-vf', 'scale=in_color_matrix=bt709:in_range=tv:out_range=full,format=rgb24',
                                '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE, bufsize=FS * 2)
        s.buf = {}; s.next = 0; s.n = n
    def get(s, i):
        while i >= s.next:
            b = s.p.stdout.read(FS); assert len(b) == FS, (s.next, len(b))
            s.buf[s.next] = np.frombuffer(b, np.uint8).reshape(H, W, 3); s.next += 1
        return s.buf[i]
    def drop_below(s, i):
        for k in [k for k in s.buf if k < i]: del s.buf[k]
def plain(n): return [[(i, 1.0)] for i in range(n)]
def s12_recipe(n):
    r = plain(n)
    for k in FAST2_S12: r[k - 1] = [(k - 1, 2 / 3), (k, 1 / 3)]; r[k] = [(k - 1, 1 / 3), (k, 2 / 3)]
    return r
def s45_recipe(cuts):
    r = plain(1890); a, b = FIX_S45
    for j, f in enumerate(range(a + 1, b)):
        w = (j + 1) / (b - a); r[f] = [(a, 1 - w), (b, w)]
    if not cuts: return r
    drop = set()
    for nm, A, B, k, xf in CUTS_S45:
        for j in range(k):
            w = (j + .5) / k; f = A - k + j; r[f] = [(f, 1 - w), (f + B - A, w)]
        drop |= set(range(A, B))
    d = DIP_S45
    for f in range(d['f0'], d['f1']): drop.add(f)
    out = []
    for f in range(1890):
        if f == d['f0']: out += [[(g, 1.0)] for g in d['keep']]
        if f not in drop: out.append(r[f])
    return out
from rt import roundtrip_bgr_to_rgb
def s78_new(i): return roundtrip_bgr_to_rgb([cv2.imread('build/s78n2/f%04d.png' % i)])[0]
OV78 = {i: s78_new for i in list(range(779, 879)) + list(range(1155, 1186))}
if MODE == 'FINAL2':
    import s2d
    OV12 = {i: (lambda i: np.ascontiguousarray(s2d.frame(i)[..., ::-1])) for i in range(1136, 1292)}
    parts = [('render/s1s2-J2.mp4', 1370, s12_recipe(1370), OV12), ('render/e6-pic.mp4', 1890, s45_recipe(True), {})]
else:
    parts = [('render/s1-test-C17.mp4', 1497, s12_recipe(1497), {}), ('render/e6-pic.mp4', 1890, s45_recipe(False), {})]
parts += [('render/s6-F.mp4', 720, plain(720), {}), ('render/s78n-F.mp4', 1410, plain(1410), OV78)]
vid = f'build/final/film-{MODE}-video.mp4'
enc = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-',
                        '-vf', 'scale=in_range=full:out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'medium', '-crf', '14',
                        '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv', '-video_track_timescale', '15360', '-an', vid], stdin=subprocess.PIPE)
total = 0; starts = []
for path, n, rec, ov in parts:
    s = Src(path, n); starts.append(total)
    for q, mix in enumerate(rec):
        if len(mix) == 1 and mix[0][1] == 1.0 and mix[0][0] in ov: s.get(mix[0][0]); fr = ov[mix[0][0]](mix[0][0])
        elif len(mix) == 1 and mix[0][1] == 1.0: fr = s.get(mix[0][0])
        else: fr = np.clip(sum(s.get(i).astype(np.float32) * w for i, w in mix) + .5, 0, 255).astype(np.uint8)
        enc.stdin.write(fr.tobytes()); total += 1
        s.drop_below(min((i for m in rec[q + 1:q + 60] for i, _ in m), default=s.next))
        if total % 300 == 0: print(total, flush=True)
    s.p.stdout.close(); s.p.wait()
enc.stdin.close(); enc.wait()
if MODE == 'FINAL2': aud = ['-i', 'render/film-FINAL2.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k']
else: aud = ['-i', 'render/film-UNCUT.mp4', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'copy']
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', vid] + aud + ['-movflags', '+faststart', f'render/film-{MODE}.mp4'], check=True)
print(json.dumps(dict(mode=MODE, frames=total, scene_starts=starts, seconds=total / 30)))
