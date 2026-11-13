import sys; sys.path.insert(0, 'prod/lib'); import s1lib as L
M = 'render/cuts/S1-29-B.mp4'; C = 'prod/cuts/S1-29-B/chk/'; t = sys.argv[1] if len(sys.argv) > 1 else 'r2'
L.crops(M, [21, 22, 23, 24, 25], [1440, 560, 1840, 860], C + t + '-leafbottom.jpg', cols=5)
L.crops(M, [56, 59, 60, 63, 64], [1440, 560, 1840, 860], C + t + '-step.jpg', cols=5)
