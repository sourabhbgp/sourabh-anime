import sys; sys.path.insert(0, 'prod/lib'); import s1lib as L
M = 'render/cuts/S1-29-B.mp4'; C = 'prod/cuts/S1-29-B/chk/'
B = [1380, 150, 1840, 850]
L.crops(M, [14, 15, 16, 17], B, C + 'r3-door-a.jpg', cols=4); L.crops(M, [18, 19, 20, 21], B, C + 'r3-door-b.jpg', cols=4)
L.crops(M, [22, 23, 24, 25], B, C + 'r3-door-c.jpg', cols=4); L.crops(M, [26, 27, 28, 29], B, C + 'r3-door-d.jpg', cols=4)
L.crops(M, [30, 31, 32], B, C + 'r3-door-e.jpg', cols=3)
L.strip(M, [15, 17, 21, 23, 26, 29], C + 'r3-bottom-3x.jpg', [1440, 740, 1840, 840], 3.0, 2)
L.strip(M, [17, 21, 23], C + 'r3-edge-3x.jpg', [1500, 440, 1760, 640], 3.0, 3)
