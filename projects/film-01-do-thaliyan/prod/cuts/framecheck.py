"""framecheck.py <CUT> [x0,y0,x1,y1 of a region that must NOT change apart from the camera]: steps every rendered
frame (prod/cuts/<CUT>/fr). Prints: frame count, identical consecutive frames, the mean frame-to-frame change and its
spikes (drawn swaps should be the only ones), and black frames."""
import sys, os, glob
import numpy as np
from PIL import Image
cut = sys.argv[1]; d = os.path.join(os.path.dirname(os.path.abspath(__file__)), cut, 'fr')
fs = sorted(glob.glob(d + '/*.png')); prev = None; ch = []; ident = []; black = []
for i, p in enumerate(fs):
    a = np.asarray(Image.open(p).convert('RGB').resize((480, 270), Image.BILINEAR), np.float32)
    if a.mean() < 2: black.append(i)
    if prev is not None:
        df = np.abs(a - prev).mean(); ch.append(df)
        if df < 1e-4: ident.append(i)
    prev = a
ch = np.array(ch); med = np.median(ch)
spikes = [(i + 1, round(float(v), 2)) for i, v in enumerate(ch) if v > max(3 * med, med + 0.6)]
print('%s: %d frames | identical consecutive: %s | change median %.3f max %.2f | spikes (frame, change): %s | black: %s' % (cut, len(fs), ident or 'none', med, ch.max(), spikes or 'none', black or 'none'))
