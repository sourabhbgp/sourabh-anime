"""Is the picture one flat still under the push? Decodes FILM frames 894+520..571, tracks points from scene frame 522 (optical flow), compares with the push. args FILM.mp4"""
import cv2, sys, subprocess, numpy as np
cv2.setNumThreads(2); A, B = 520, 572
raw = subprocess.run(['ffmpeg','-v','error','-threads','2','-i',sys.argv[1],'-vf',f'select=between(n\\,{894+A}\\,{894+B-1})','-fps_mode','passthrough','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout
I = np.frombuffer(raw, np.uint8).reshape(-1, 1920, 1080, 3); assert len(I) == B - A; G = [cv2.cvtColor(i, cv2.COLOR_BGR2GRAY) for i in I]
z = lambda f: 1 + .04 * (f - 506) / 66
fx = .48 * 1080; fy = .42 * 1920                                   # the still point of the push on screen
P = {'shoulder L': (465,560), 'shoulder R': (985,545), 'shawl fold': (560,610), 'wall frame': (692,110), 'almirah': (185,380), 'book': (608,1046)}
g0 = G[522-A]; pts = {}
for n, (x, y) in P.items():
    m = np.zeros_like(g0); m[y-45:y+45, max(0,x-45):x+45] = 255; pts[n] = cv2.goodFeaturesToTrack(g0, 12, .02, 6, mask=m, blockSize=7)
C = np.float32([fx, fy]); R = {n: [] for n in P}; scale = []
for f in range(522, B):
    k = z(f) / z(522); a0, a1 = [], []
    for n, p in pts.items():
        q, st, _ = cv2.calcOpticalFlowPyrLK(g0, G[f-A], p, ((p - C) * k + C).astype(np.float32), winSize=(31,31), maxLevel=2, criteria=(3,60,.001), flags=cv2.OPTFLOW_USE_INITIAL_FLOW)
        ok = st[:,0] == 1; R[n].append(np.median((q - ((p - C) * k + C))[ok,0], 0)); a0.append(p[ok,0]); a1.append(q[ok,0])
    M, _ = cv2.estimateAffinePartial2D(np.vstack(a0), np.vstack(a1)); scale.append((float(np.hypot(M[0,0], M[1,0])), k))
print(sys.argv[1])
for n in P: r = np.array(R[n]); w = np.abs(r).max(0); print(f'{n:11s} off the push by at most x {w[0]:.2f} y {w[1]:.2f} px (y worst at frame {522+np.abs(r[:,1]).argmax()}); biggest one-frame step {np.abs(np.diff(r,axis=0)).max():.2f}')
s = np.array(scale); print(f'fitted zoom 522 to 571: {s[-1,0]:.5f}, push asks {s[-1,1]:.5f}, worst gap {np.abs(s[:,0]-s[:,1]).max():.5f}')
d = [np.abs(I[i].astype(int) - I[i-1]).mean() for i in range(1, len(I))]; print('frame change 521>522 %.2f; 522>523..570>571 min %.2f max %.2f; 535>536 %.2f 536>537 %.2f' % (d[1], min(d[2:]), max(d[2:]), d[536-A-1], d[537-A-1]))
if len(sys.argv) > 2:                                              # which rendered frame is each decoded one? (guards against an off by one)
    for f in (521, 522, 536, 571): e = {g: np.abs(I[f-A].astype(int) - cv2.imread(f'{sys.argv[2]}/{g:04d}.png')).mean() for g in range(f-1, min(f+2, B))}; print('decoded', f, 'is closest to render', min(e, key=e.get), {g: round(float(v), 2) for g, v in e.items()})
