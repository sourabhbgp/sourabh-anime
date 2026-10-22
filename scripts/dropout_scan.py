"""Find 1-3 frame element dropouts in a render (an element vanishes or half-draws for a frame or three, then returns).

Usage: python3 dropout_scan.py <video.mp4>
Prints the frame count, the number of suspect frames and a comma-separated list of suspect frame numbers (0-based).

flicker_scan.py catches whole-frame flashes (an image plate failing to draw); this catches small ones it misses: a crowd,
a document, a coin stack or half a sheet missing for 1-3 frames because Chrome captured the frame before it finished
painting (seen under heavy machine load). A run of frames i..i+r-1 is flagged when frame i-1 and frame i+r agree
with each other but every frame in the run differs from both. Fast periodic motion (a trembling nib) can give false
hits, so look at each hit before re-rendering. Fix: re-render the flagged frames alone and splice them in.
"""
import subprocess, sys

if len(sys.argv) != 2:
    sys.exit(__doc__)
W, H = 192, 108
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', sys.argv[1], '-vf', f'scale={W}:{H},format=gray', '-f', 'rawvideo', '-'], capture_output=True).stdout
n = len(raw) // (W * H)
fr = [raw[i * W * H:(i + 1) * W * H] for i in range(n)]


def d(a, b):  # fraction of (every other) pixel differing by more than 24 grey levels
    return sum(1 for x, y in zip(a[::2], b[::2]) if abs(x - y) > 24) / (W * H / 2)


bad = set()
for r in (1, 2, 3):
    for i in range(1, n - r):
        a, b = fr[i - 1], fr[i + r]
        c = d(a, b)
        ds = [min(d(fr[j], a), d(fr[j], b)) for j in range(i, i + r)]
        if min(ds) > 0.004 and c < 0.35 * min(ds):
            bad.update(range(i, i + r))
bad = sorted(bad)
print(n, 'frames,', len(bad), 'suspect frames')
print(','.join(map(str, bad)))
