"""S1-29-B round 5 look: 1:1 crops of the doorway f13 to f32 (five sheets of 4) and one strip. Run: prod/lib/py prod/cuts/S1-29-B/look_r5.py"""
import sys; sys.path.insert(0, 'prod/lib'); import s1lib as L
M = 'render/cuts/S1-29-B.mp4'; C = 'prod/cuts/S1-29-B/chk/'; B = [1290, 160, 1830, 860]
for n, fs in (('a', range(13, 17)), ('b', range(17, 21)), ('c', range(21, 25)), ('d', range(25, 29)), ('e', range(29, 33))):
    L.crops(M, list(fs), B, C + 'r5-door-%s.jpg' % n, cols=4)
L.strip(M, list(range(12, 36, 2)) + [56, 64, 80, 83], C + 'r5-strip.jpg', k=0.3, cols=8)
