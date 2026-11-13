import sys; sys.path.insert(0, 'prod/lib'); import s1lib as L
M = 'render/cuts/S1-29-B.mp4'; C = 'prod/cuts/S1-29-B/chk/'
L.crops(M, [14, 15, 17, 20, 22, 24, 27, 30], [1380, 150, 1840, 850], C + 'door.jpg', cols=4)
L.crops(M, [55, 56, 60, 64, 68], [1440, 560, 1840, 860], C + 'step.jpg', cols=5)
L.crops(M, [73, 74, 80, 83], [1480, 170, 1800, 470], C + 'head.jpg', cols=4)
L.strip(M, [0, 15, 17, 20, 22, 24, 27, 30, 45, 56, 60, 64, 68, 74, 80, 83], C + 'strip.jpg', k=0.33, cols=8)
