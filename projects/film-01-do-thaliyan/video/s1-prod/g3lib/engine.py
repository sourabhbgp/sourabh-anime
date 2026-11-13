#!/usr/bin/env python3
"""G3 cut engine (S1-08 to S1-13, S1-23/24). Same approach as the pilots (video/s1-prod/s1-06, s1-38-40): one fixed
plate, drawn states swapped on frame numbers, kit overlays, one camera. Everything is a pure function of the frame:
the cut's build.py makes a Cut, adds nodes (images or divs in plate pixels) and writes one row per frame (camera +
per node opacity / whole-layer shift / whole-layer turn); the composition only looks the row up.
Nothing is warped or skewed; a turn is only ever applied to a whole separate layer (a leaf spray, a moth)."""
import json, math, os, shutil
FPS, W, H, SAFE = 24, 1920, 1080, 1.012
LIB = os.path.dirname(os.path.abspath(__file__))
def lerp(a, b, u): return a + (b - a) * u
def clamp(u): return max(0.0, min(1.0, u))
def smooth(u): u = clamp(u); return u * u * (3 - 2 * u)
def ease_out(u): u = clamp(u); return 1 - (1 - u) ** 2.2
def pick(lst, f):
    v = None
    for a, b in lst:
        if f >= a: v = b
    return v
def hash3(a, b, c):
    v = math.sin(a * 127.1 + b * 311.7 + c * 74.7) * 43758.5453; return v - math.floor(v)

class Cut:
    def __init__(self, here, cid, frames, iw, ih):
        self.here, self.cid, self.frames, self.iw, self.ih = here, cid, frames, iw, ih
        self.nodes, self.screen, self.rows = [], [], [{'n': {}} for _ in range(frames)]
        self.s0 = max(W / iw, H / ih)
        os.makedirs(os.path.join(here, 'assets'), exist_ok=True); os.makedirs(os.path.join(here, 'compositions'), exist_ok=True)
    # ---- nodes (plate px). kind img: src; kind div: cls/style
    def img(self, nid, src, x, y, w=None, h=None, style='', origin=None, on=False):
        size = ('width:%gpx;' % w if w else '') + ('height:%gpx;' % h if h else '')
        og = 'transform-origin:%gpx %gpx;' % origin if origin else ''
        self.nodes.append('<img %s src="assets/%s" decoding="sync" alt="" style="left:%gpx;top:%gpx;%s%s%s"/>' % ('class="on"' if on else 'data-n="%s"' % nid, src, x, y, size, og, style))
    def div(self, nid, x, y, w, h, cls='', style='', inner=''):
        self.nodes.append('<div data-n="%s" class="%s" style="left:%gpx;top:%gpx;width:%gpx;height:%gpx;%s">%s</div>' % (nid, cls, x, y, w, h, style, inner))
    def screen_div(self, nid, style):
        self.screen.append('<div data-n="%s" style="position:absolute;left:0;top:0;width:1920px;height:1080px;opacity:0;%s"></div>' % (nid, style))
    # ---- rows
    def set(self, f, nid, op=1.0, dx=0.0, dy=0.0, rot=0.0, sx=1):
        if 0 <= f < self.frames: self.rows[f]['n'][nid] = [round(op, 4), round(dx, 3), round(dy, 3), round(rot, 4), sx]
    def cam(self, f, z, cx, cy):
        """z = zoom over cover-fit (SAFE added here), cx, cy = window centre as image fractions (clamped to stay inside)."""
        s = self.s0 * z * SAFE
        hw, hh = W / 2 / (self.iw * s), H / 2 / (self.ih * s)
        cx, cy = min(max(cx, hw), 1 - hw), min(max(cy, hh), 1 - hh)
        self.rows[f]['cam'] = [round(W / 2 - cx * self.iw * s, 3), round(H / 2 - cy * self.ih * s, 3), round(s, 6)]
    # ---- kit
    def seq(self, prefix, srcs, x, y, schedule, shift=None, w=None, h=None, style=''):
        """Drawn states swapped HARD on frame numbers. srcs = {name: file}; schedule = [(frame, name or None)];
        shift(f) -> (dx, dy) whole-layer shift (breath, slide)."""
        for n, s in srcs.items(): self.img('%s-%s' % (prefix, n), s, x, y, w, h, style)
        for f in range(self.frames):
            n = pick(schedule, f)
            if n is None: continue
            dx, dy = shift(f) if shift else (0, 0)
            self.set(f, '%s-%s' % (prefix, n), 1, dx, dy)
    def steam(self, prefix, x, y, w, h, phase=0.0, op=0.62, start=0, end=None, fade=12):
        """4 drawn steam shapes looped on fours, each melting into the next (kit of the S1-06 pilot). x,y = foot centre."""
        for k in range(4):
            if not os.path.exists(os.path.join(self.here, 'assets', 'steam-%d.png' % k)):
                shutil.copy(os.path.join(LIB, '..', 's1-06', 'assets', 'steam-%d.png' % k), os.path.join(self.here, 'assets'))
            self.img('%s-%d' % (prefix, k), 'steam-%d.png' % k, x - w / 2, y - h, w, h, 'filter:blur(1.2px);')
        end = self.frames if end is None else end
        for f in range(start, end):
            env = clamp((f - start) / fade) if start > 0 else 1.0
            ph = (f + round(phase * 4)) / 4; a = int(ph) % 4; b = (a + 1) % 4; p = ph - int(ph)
            self.set(f, '%s-%d' % (prefix, a), op * env * (1 - p)); self.set(f, '%s-%d' % (prefix, b), op * env * p) if p > 0 else None
    def glow(self, nid, x, y, r, base=0.10, period=6.4, ph=1.1):
        self.div(nid, x - r, y - r, 2 * r, 2 * r, 'glow')
        for f in range(self.frames): self.set(f, nid, base * (1 + 0.25 * math.sin(2 * math.pi * (f / FPS) / period + ph)))
    def dust(self, prefix, box, n, size=7, op=0.45, t0=0.0):
        x0, y0, x1, y1 = box
        for i in range(n): self.div('%s-%d' % (prefix, i), 0, 0, size, size, 'dust')
        for f in range(self.frames):
            t = f / FPS + t0
            for i in range(n):
                Ti = 5 + (i * 1.37) % 3; tau = t + i * 1.9 + 0.7; cyc = math.floor(tau / Ti); v = tau / Ti - cyc
                px = x0 + hash3(i, cyc, 0.7) * (x1 - x0) + (v - 0.5) * Ti * 7
                py = y0 + hash3(i + 31, cyc, 0.7) * (y1 - y0) - (v - 0.5) * Ti * 5 + 9 * math.sin(2 * math.pi * v * 1.3 + i)
                self.set(f, '%s-%d' % (prefix, i), op * math.sin(math.pi * v) ** 2, px, py)
    def fade_black(self, f0, f1):
        self.screen_div('fade', 'background:#000;')
        for f in range(f0, self.frames): self.set(f, 'fade', clamp((f - f0 + 1) / (f1 - f0)))
    # ---- write
    def write(self, extra_css=''):
        for f, r in enumerate(self.rows): assert 'cam' in r, 'no camera at frame %d' % f
        dur = self.frames / FPS; sid = self.cid.lower().replace('-', '')
        data = {'fps': FPS, 'frames': self.frames, 'rows': self.rows}
        t = open(os.path.join(LIB, 'comp.tpl.html')).read()
        for k, v in (('__SID__', sid), ('__NODES__', '\n'.join(self.nodes)), ('__SCREEN__', '\n'.join(self.screen)), ('__DATA__', json.dumps(data, separators=(',', ':'))),
                     ('__DUR__', '%.5f' % dur), ('__IW__', str(self.iw)), ('__IH__', str(self.ih)), ('__CSS__', extra_css)): t = t.replace(k, v)
        open(os.path.join(self.here, 'compositions', sid + '.html'), 'w').write(t)
        t = open(os.path.join(LIB, 'index.tpl.html')).read().replace('__SID__', sid).replace('__DUR__', '%.5f' % dur).replace('__CUT__', self.cid)
        open(os.path.join(self.here, 'index.html'), 'w').write(t)
        for n in ('hyperframes.json', 'package.json'): shutil.copy(os.path.join(LIB, '..', 's1-06', n), os.path.join(self.here, n))
        print('built %s: %d frames, %.3f s, %d nodes' % (self.cid, self.frames, dur, len(self.nodes) + len(self.screen)))
