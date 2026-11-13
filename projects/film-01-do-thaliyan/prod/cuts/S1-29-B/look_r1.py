import sys; sys.path.insert(0, 'prod/lib'); import s1lib as L
M = 'render/cuts/S1-29-B.mp4'; C = 'prod/cuts/S1-29-B/chk/'
L.crops(M, [14, 15, 17, 21], [1380, 150, 1840, 850], C + 'r1-door-a.jpg', cols=4)
L.crops(M, [23, 26, 29, 31], [1380, 150, 1840, 850], C + 'r1-door-b.jpg', cols=4)
L.crops(M, [55, 56, 60, 64, 68], [1440, 560, 1840, 860], C + 'r1-step.jpg', cols=5)
L.crops(M, [73, 74, 80, 83], [1480, 170, 1800, 470], C + 'r1-head.jpg', cols=4)
L.crops(M, [17, 21, 23, 26], [1500, 420, 1760, 640], C + 'r1-hand.jpg', cols=4)
L.strip(M, [0, 15, 17, 21, 23, 26, 29, 31, 45, 56, 60, 64, 68, 74, 80, 83], C + 'r1-strip.jpg', k=0.33, cols=8)
