"""S1-29-B round 4 look: 1:1 crops of the doorway f14 to f32 (four sheets) and one strip. Run: prod/lib/py prod/cuts/S1-29-B/look_r4.py"""
import sys; sys.path.insert(0, 'prod/lib'); import s1lib as L
M = 'render/cuts/S1-29-B.mp4'; C = 'prod/cuts/S1-29-B/chk/'; B = [1290, 160, 1830, 860]
for n, fs in (('a', range(14, 19)), ('b', range(19, 24)), ('c', range(24, 29)), ('d', range(29, 33))):
    L.crops(M, list(fs), B, C + 'r4-door-%s.jpg' % n, cols=5)
L.strip(M, list(range(12, 36, 2)) + [56, 64, 80, 83], C + 'r4-strip.jpg', k=0.3, cols=8)
