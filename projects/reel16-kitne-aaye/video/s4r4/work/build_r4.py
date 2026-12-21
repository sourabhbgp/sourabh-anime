"""Scene 4 round 4: 20 frames out of shot S4-1 (r3 frames 0 to 5 and 39 to 52, both with the mouth shut and nothing moving but the push). Run from the reel folder: build_r4.py CACHE
New frame n shows r3 picture n+6 (n < 33) or n+20. The camera is r3's at n+20 throughout: same speed, one even push, no jump, and from n = 33 every frame is the r3 frame."""
import os, sys, cv2
sys.path.insert(0, 'video/s4r3/work'); import build as b
OFF = lambda n: 6 if n < 33 else 20
def frame(n):
    f = n + 20; t = f / 146; c, x0, y0 = .62 + (.574 - .62) * t, .185 + .010 * t, .012 * t      # build.frame, shot 1
    return b.shoot(b.P1(n + OFF(n)), 1 / c, x0 / (1 - c), y0 / (1 - c))
if __name__ == '__main__':
    C = sys.argv[1]; os.makedirs(C, exist_ok=True)
    for n in range(127): cv2.imwrite(f'{C}/{n:04d}.png', frame(n), [cv2.IMWRITE_PNG_COMPRESSION, 1])
