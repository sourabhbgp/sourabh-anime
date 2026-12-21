"""skin.py [write]: main skin tone per single vs approved S1-sister-evening; 'write' makes <name>-sk.png with only the skin scaled to it."""
import sys, numpy as np
from PIL import Image, ImageFilter
def load(p): return np.array(Image.open(p).convert('RGB')).astype(float)
def weight(a, f):
    r, g, b = a[..., 0], a[..., 1], a[..., 2]; gr = g/np.maximum(r, 1); bg = b/np.maximum(g, 1)
    ramp = lambda x, lo, hi, s: np.clip((x-lo)/s, 0, 1)*np.clip((hi-x)/s, 0, 1)
    w = ramp(gr, .58, .835, .02)*ramp(bg, .70, .90, .02)*np.clip((r-70)/60, 0, 1)
    if f.startswith('sis-full'): w[:, :92][(r < 200)[:, :92]] = 0          # the brown door post
    if f.startswith('grip'): w[825:] = 0                                   # the blade
    if f.startswith('sis-stand'): w[498:908, 955:1053] = 0                # the bat below her hands
    return w
def main(a, w):
    p = a[(w > .95) & (a[..., 0] > 240)]; h, e = np.histogramdd(p, bins=(8, 40, 50), range=((240, 256), (160, 210), (110, 180)))
    i = np.unravel_index(h.argmax(), h.shape); return np.array([(e[k][i[k]]+e[k][i[k]+1])/2 for k in range(3)]), np.median(p, 0), len(p)
if __name__ == '__main__':
    ref = load('../../frames/S1-sister-evening.png'); T, med, n = main(ref, weight(ref, 'ref')); print('approved', T, 'median', med, n)
    for f in ('grip-A2', 'grip-B1', 'grip-C1', 'sis-full-3', 'sis-stand-3', 'sis-near-2', 'sis-heads-3'):
        a = load(f+'.png'); w = weight(a, f); m, md, n = main(a, w); print(f, 'main', m, 'median', md, n)
        if len(sys.argv) > 1:
            o = a*(1+w[..., None]*(med/md-1)); Image.fromarray(o.clip(0, 255).round().astype('uint8')).save(f+'-sk.png')
            m2, md2, _ = main(o, weight(o, f)); print('   ->', md2, 'changed %.1f %%' % (100*(np.abs(o-a).max(2) > 1.5).mean()))
            Image.fromarray((w*255).astype('uint8')).save('/private/tmp/claude-501/s/148420935558/scratchpad/w-'+f+'.png')
