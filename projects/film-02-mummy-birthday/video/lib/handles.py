#!/usr/bin/env python3
"""Handles (MOTION-DESIGN 3.11, job 5): 12 extra frames before (handle_in.mp4) and after (handle_out.mp4) a cut,
rendered from the SAME frame function that built its out.mp4 (every frame is a function of f), so a dissolve or a
LUMA reveal centred on a cut has real motion on both sides. out.mp4 is never touched.

Usage (.venv-parler/bin/python):
  handles.py --transitions      handles for every cut on an XD / LUMA join in assemble.TRANSITIONS
  handles.py CUT [CUT ...]      handles for these cuts
  add --check to only write the contact sheets (no encode)

Every handle is written next to the cut (video/cuts/<CUT>/handle_in.mp4, handle_out.mp4) and listed in
video/cuts/handles.json with the out.mp4 frame count it continues. A handle whose out.mp4 does not have the v5 frame
count is NOT written (its continuation would not match the clip on disk): re-render the cut on v5 first.
Frame functions were written for 0 <= f < n; look at every handle frame (contact sheet in video/lib/test/handles/)."""
import json, os, subprocess, sys
import numpy as np
from PIL import Image

LIB = os.path.dirname(os.path.abspath(__file__))
FILM = os.path.abspath(os.path.join(LIB, '..', '..'))
CUTS = os.path.join(FILM, 'video', 'cuts')
sys.path.insert(0, LIB)
import motion as M

HANDLE = 12
A_CUTS = {'H1', 'H2', 'H3a', 'H3b', 'H3c', 'H4', 'H5', 'H6', 'H7', 'S1-01', 'S1-02', 'S1-03', 'S1-04', 'S1-05', 'S1-06',
          'S1-07', 'S1-08', 'S2-01', 'S2-02', 'S2-03', 'S2-04', 'S2-05', 'S2-06', 'S2-07', 'S2-08', 'S2-09', 'S2-10'}
B_HOOK = {'S5-07': 'H3b', 'S5-08': 'H3c', 'S5-09': 'H4'}  # block B copies these from block A's hook cuts


def frame_fn(cid):
    """f -> PIL 1920x1080 from the block builder that owns the cut."""
    if cid in A_CUTS or cid in B_HOOK:
        sys.path.insert(0, os.path.join(CUTS, 'H1')); import build_A as A
        src = B_HOOK.get(cid, cid); n = A.FRAMES[src]
        return lambda f: A.CUTFN[src](f, n)
    if cid.startswith(('S3', 'S4', 'S5')):
        sys.path.insert(0, os.path.join(CUTS, '_B')); import cuts_b as B
        B.load_mouths(cid); fn = B.CUTS_FN[cid]
        return fn
    sys.path.insert(0, os.path.join(CUTS, 'S6-01')); import build_C as C
    return C.cuts()[cid]()


def nframes(path):
    r = subprocess.run(['ffprobe', '-v', 'error', '-count_frames', '-select_streams', 'v:0', '-show_entries', 'stream=nb_read_frames',
                        '-of', 'csv=p=0', path], capture_output=True, text=True).stdout.strip()
    return int(r) if r.isdigit() else None


MATCH = 4.0  # mean abs levels between a decoded clip frame and the builder's frame (codec noise is 1 to 2.5)


def decode(path, j):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-vf', 'select=eq(n\\,%d)' % j, '-vframes', '1', '-f', 'rawvideo',
                          '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(M.H, M.W, 3).astype(np.float32)


def encode(path, frames):
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (M.W, M.H), '-r', str(M.FPS), '-i', '-',
                          '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-crf', '14', '-preset', 'medium',
                          '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-an', path], stdin=subprocess.PIPE)
    for im in frames: p.stdin.write(np.asarray(im.convert('RGB')).tobytes())
    p.stdin.close(); p.wait()


def sheet(cid, fn, n, out_dir):
    """All 24 handle frames plus the cut's first and last frame, small, in one sheet (for the look at every frame)."""
    fs = list(range(-HANDLE, 0)) + [0, n - 1] + list(range(n, n + HANDLE))
    tiles = [fn(f).resize((320, 180)) for f in fs]
    cols = 7; rows = (len(tiles) + cols - 1) // cols
    sh = Image.new('RGB', (cols * 320, rows * 180))
    for i, t in enumerate(tiles): sh.paste(t, ((i % cols) * 320, (i // cols) * 180))
    os.makedirs(out_dir, exist_ok=True); sh.save(os.path.join(out_dir, cid + '.jpg'), quality=82)


def make(cid, check=False):
    c = M.cut_info(cid); n = c['frames']; d = os.path.join(CUTS, cid); out = os.path.join(d, 'out.mp4')
    have = nframes(out) if os.path.exists(out) else None
    if have != n:
        print('%s: SKIP, out.mp4 has %s frames, v5 wants %d: re-render the cut on v5, then its handles' % (cid, have, n)); return None
    fn = frame_fn(cid)
    for j in (0, n - 1):  # the clip on disk must still be what the builder draws (drawings change under it)
        diff = float(np.abs(np.asarray(fn(j), np.float32) - decode(out, j)).mean())  # (was `d`, which overwrote the cut dir)
        if diff > MATCH:
            print('%s: SKIP, out.mp4 frame %d differs from the builder by %.1f levels (drawings or code changed since the '
                  'render): re-render the cut, then its handles' % (cid, j, diff)); return None
    sheet(cid, fn, n, os.path.join(LIB, 'test', 'handles'))
    if check: return None
    encode(os.path.join(d, 'handle_in.mp4'), (fn(f) for f in range(-HANDLE, 0)))
    encode(os.path.join(d, 'handle_out.mp4'), (fn(f) for f in range(n, n + HANDLE)))
    print('%s: handles written (%d + %d frames)' % (cid, HANDLE, HANDLE))
    return {'out_frames': have, 'handle': HANDLE, 'out_mtime': os.path.getmtime(out)}


if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]; check = '--check' in sys.argv
    if '--transitions' in sys.argv:
        import assemble
        args = sorted({x for t in assemble.TRANSITIONS if t[2] in ('XD', 'LUMA') for x in t[:2]})
    man_p = os.path.join(CUTS, 'handles.json')
    man = json.load(open(man_p)) if os.path.exists(man_p) else {}
    for cid in args:
        r = make(cid, check)
        if r: man[cid] = r
    if not check: json.dump(man, open(man_p, 'w'), indent=1)
