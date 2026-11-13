"""base drawings on the plates: rooster (S1-27), pump woman (S1-28). Measure against the cards."""
import sys, numpy as np; sys.path.insert(0, 'prod/lib'); import s1lib as L
W = '/tmp/s1lib/b3/'
for cut, raw, crop, ex, inb in [
    ('S1-27', 'rooster-key-raw.png', [735, 190, 1185, 490], [[1700, 380, 2300, 940]], [1650, 340, 2360, 960]),
    ('S1-28', 'woman-key-raw.png', [970, 300, 1630, 740], [[2260, 620, 2700, 1440]], [2240, 600, 2720, 1450])]:
    d = 'prod/cuts/%s/' % cut; P = L.load(d + 'assets/plate.png')
    full, m, info = L.pose(d + raw, base=P, plate=P, exclude=ex, inbox=inb, crop=crop)
    np.save(W + cut + '-base-m.npy', m); L.save(full, W + cut + '-base-full.png'); L.save(info['fg'], W + cut + '-base-fg.png')
    ys, xs = np.where(m > 0.5); print(cut, 'figure master px x %d-%d y %d-%d h %d' % (xs.min() / 2, xs.max() / 2, ys.min() / 2, ys.max() / 2, (ys.max() - ys.min()) / 2))
