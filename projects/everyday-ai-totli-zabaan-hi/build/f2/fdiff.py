import sys, subprocess, numpy as np
a, b, mode = sys.argv[1], sys.argv[2], sys.argv[3]
w, h = 135, 240; FS = w * h
def rd(p): return subprocess.Popen(['ffmpeg', '-v', 'error', '-i', p, '-vf', f'scale={w}:{h}:flags=area,format=gray', '-f', 'rawvideo', '-'], stdout=subprocess.PIPE)
A = [np.frombuffer(x, np.uint8) for x in iter(lambda p=rd(a): p.stdout.read(FS), b'')]
B = [np.frombuffer(x, np.uint8) for x in iter(lambda p=rd(b): p.stdout.read(FS), b'')]
print(len(A), len(B))
def m(n): return n if (mode == 'U' or n < 1641) else (None if n < 1690 else n - 45)
bad = []
for n in range(len(B)):
    k = m(n)
    if k is None: continue
    d = ((A[k].astype(float) - B[n]) ** 2).mean(); p = 99 if d == 0 else 10 * np.log10(255 ** 2 / d)
    if p < 45: bad.append(n)
runs = []; 
for n in bad:
    if runs and n == runs[-1][1] + 1: runs[-1][1] = n
    else: runs.append([n, n])
print([(r0, r1, round(r0 / 30, 2), round((r1 + 1) / 30, 2)) for r0, r1 in runs])
