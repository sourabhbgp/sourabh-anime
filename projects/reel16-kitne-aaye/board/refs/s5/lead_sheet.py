"""lead_sheet.py: thumb and snap put in, his skin set to the approved S5 head (her small hands to S1-sister-evening), six 16:9 cells -> S5-lead-poses slot."""
import os, sys, numpy as np
from PIL import Image, ImageFilter, ImageDraw
S = '/private/tmp/claude-501/s/148420935558/scratchpad/'
L = lambda p: Image.open(p).convert('RGB')
def mode(a, m, lo=225):
    p = a[m & (a[..., 0] > lo)]; h, e = np.histogramdd(p, bins=(10, 25, 35), range=((lo, 255), (140, 215), (90, 195)))
    i = np.unravel_index(h.argmax(), h.shape); c = np.array([(e[k][i[k]]+e[k][i[k]+1])/2 for k in range(3)])
    return np.median(p[np.abs(p-c).max(1) < 8], 0)
def his(a):   # brown skin: green/red .62-.79, blue/green .60-.80 (cloth yellow has far less blue, wood more green, her skin more blue)
    r = np.maximum(a[..., 0], 1); g = np.maximum(a[..., 1], 1); f = lambda x, lo, hi: np.clip((x-lo)/.02, 0, 1)*np.clip((hi-x)/.02, 0, 1)
    return f(g/r, .60, .775)*f(a[..., 2]/g, .60, .80)*np.clip((r-70)/60, 0, 1)
g = L('lead-gripclose-1.png'); h = L('hand-1.png').resize((320, 320), 1); m = Image.new('L', g.size, 0)
ImageDraw.Draw(m).polygon([(x/3.92+1070, y/3.92+560) for x, y in ((250, 1235), (250, 1040), (330, 900), (400, 560), (520, 340), (600, 215), (780, 110), (890, 120), (1080, 260), (1165, 460), (1160, 700), (1100, 860), (860, 900), (760, 1235))], fill=255)
full = g.copy(); full.paste(h, (1070, 560)); g.paste(full, (0, 0), m.filter(ImageFilter.GaussianBlur(1.5)))
d = L('lead-desk-1.png')
d.paste(L('snap-fit.png'), (836, 0))
ims = {'desk': d, 'guilt': L('lead-guilt-1.png'), 'reach': L('lead-reach-1.png'), 'kneel': L('lead-kneel-1.png'), 'sorry': L('lead-sorry-1.png'), 'grip': g}
r = np.array(L('../s3/headS5-final.png')).astype(float); T = mode(r, his(r) > .95); print('approved', T)
for k, im in ims.items():
    a = np.array(im).astype(float); w = his(a)
    m0 = mode(a, w > .95); o = a*(1+w[..., None]*(T/m0-1)); print(k, m0, '->', mode(o, his(o) > .95)); 
    if k == 'grip':                                            # her hands, to S1-sister-evening
        from skin import weight
        b = np.zeros(w.shape); b[355:745, 545:836] = 1; b[355:680, 1382:1672] = 1; lab = Image.fromarray((w > .5).astype('uint8')*255).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.MaxFilter(9))
        v = weight(a, 'x')*b*(np.array(lab) == 0)*(a[..., 2]/np.maximum(a[..., 0], 1) < .72); q = np.median(a[(v > .95) & (a[..., 0] > 240)], 0)
        o = np.where(v[..., None] > 0, a*(1+v[..., None]*(np.array([254, 184, 141])/q-1)), o); print('her hands', q)
    im2 = Image.fromarray(o.clip(0, 255).round().astype('uint8')); im2.save('lead-'+k+'-F.png'); ims[k] = im2
    Image.fromarray((w*255).astype('uint8')).resize((836, 470)).save(S+'wl-'+k+'.png')
W, H, G = 1672, 941, 14; o = Image.new('RGB', (2*W+G, 3*H+2*G), (250, 248, 247))
for i, k in enumerate(('desk', 'guilt', 'reach', 'kneel', 'sorry', 'grip')): o.paste(ims[k], ((i % 2)*(W+G), (i//2)*(H+G)))
o.save('../../frames/.S5-lead-poses.tmp.png'); os.rename('../../frames/.S5-lead-poses.tmp.png', '../../frames/S5-lead-poses.png'); print(o.size)
o = Image.new('L', (1672, 1410))
for i, k in enumerate(ims): o.paste(Image.open(S+'wl-'+k+'.png'), ((i % 2)*836, (i//2)*470))
o.save(S+'wl.png')
