"""s1comp: one cut from a JSON spec -> HyperFrames project -> MP4 (1920x1080, 24 fps, exact frame count).
Merged from the wave 1 toolkits: the row-per-frame player of g3lib/engine.py (everything is a pure function of the
frame, computed here in Python; the page only looks the row up), the camera and kit maths of _g1/g1comp.py, the render
lock of render.sh. Nothing is warped: the whole picture is scaled / turned by the camera, a layer only ever moves,
scales or turns as a WHOLE.

Spec (JSON; pixels are plate pixels, frames are 0-based):
 cut, frames, iw, ih, [fps 24], [safe 1.012], [zlog false]
 cam: [{f, z, cx, cy, [rot], [ease]}]   z = zoom over cover-fit, cx, cy = window centre as picture fractions.
      ease ('lin'|'smooth'|'in'|'out') is of the segment ENDING at the key. For a move over the whole cut put the
      last key at f = frames. zlog: zoom interpolated in log (even speed on a long pull).
 layers (bottom to top): [{id, src | states{name: src | [src, dx, dy]}, sched [[f, name|null]], [box [x,y,w,h]],
      [op [[f,v,ease?]]] (a dissolve is an opacity ramp), [slide [[f,dx,dy,ease?]]], [scale [[f,s,ease?]]],
      [rot [[f,deg,ease?]]], [origin [x,y]] (plate px, for scale / rot / par; default box centre),
      [par p] (parallax: the layer answers the camera p times; only for a real separate foreground or far layer),
      [breath {from, period, amp}] (seconds, px), [blend 'multiply'] (shadow maps), [figure true] (cutcheck: its alpha is a figure matte),
      [rigid true] (cutcheck: straight edges allowed: door leaf, post)}]
      box defaults to the whole picture; without box w,h the image keeps its own size at box x,y.
 kit: {dust [x0,y0,x1,y1,n,op], glow [x,y,r,op], steam [{x,y,w,h,ph,op [[f,v]]}], fade_black [f0,f1]}
Use: build(spec, proj, assets_from) ; render(proj, out_mp4) ; or  python s1comp.py <spec.json> <proj> <out.mp4> [assets dir]"""
import json, math, os, shutil, subprocess, sys, time
W, H, HF = 1920, 1080, 'hyperframes@0.9.20'
LOCK = '/tmp/s1-render.lock'
LIB = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.normpath(os.path.join(LIB, '../../video/s1-prod/s1-06/assets'))   # steam-0..3.png (pilot kit, read only)
EASE = {'lin': lambda u: u, 'smooth': lambda u: u * u * (3 - 2 * u), 'in': lambda u: u * u, 'out': lambda u: 1 - (1 - u) ** 2}

def key(keys, f, n=1):
    """piecewise value through [[f, v1..vn, ease?]] keys (held before the first and after the last)."""
    if f <= keys[0][0]: v = keys[0][1:1 + n]
    elif f >= keys[-1][0]: v = keys[-1][1:1 + n]
    else:
        for a, b in zip(keys, keys[1:]):
            if f <= b[0]:
                u = EASE[b[1 + n] if len(b) > 1 + n else 'lin']((f - a[0]) / (b[0] - a[0]))
                v = [a[1 + i] + (b[1 + i] - a[1 + i]) * u for i in range(n)]; break
    return v[0] if n == 1 else v
def pick(sched, f):
    v = None
    for a, b in sched:
        if f >= a: v = b
    return v
def cam_at(S, f):
    """camera at frame f: (scale, centre x, centre y in plate px, turn in degrees). screen = turn(scale * (p - centre)) + (960, 540)."""
    ks = [[k['f'], math.log(k['z']) if S.get('zlog') else k['z'], k['cx'], k['cy'], k.get('rot', 0.0), k.get('ease', 'lin')] for k in S['cam']]
    z, cx, cy, rot = key(ks, f, 4)
    if S.get('zlog'): z = math.exp(z)
    return max(W / S['iw'], H / S['ih']) * z * S.get('safe', 1.012), cx * S['iw'], cy * S['ih'], rot
def layer_box(S, L):
    b = L.get('box') or [0, 0, S['iw'], S['ih']]
    return b if len(b) == 4 else [b[0], b[1], None, None]
def states(L):
    """{name: (src, dx, dy)} of a layer; a single-image layer has the one state ''."""
    if 'src' in L: return {'': (L['src'], 0, 0)}
    return {n: ((v, 0, 0) if isinstance(v, str) else tuple(v)) for n, v in L['states'].items()}
def _hash(a, b, c):
    v = math.sin(a * 127.1 + b * 311.7 + c * 74.7) * 43758.5453; return v - math.floor(v)

def layer_tf(S, L, f):
    """one layer's own move at frame f: (dx, dy in plate px, turn in degrees, scale), about its origin. Used by rows and by cutcheck."""
    dx, dy = key(L['slide'], f, 2) if L.get('slide') else (0.0, 0.0)
    sc = key(L['scale'], f) if L.get('scale') else 1.0; r = key(L['rot'], f) if L.get('rot') else 0.0
    if L.get('par'):     # the whole layer seen by its own camera: zoom (s/s0)^p, centre c0 + p (c - c0). Needs a 4-number box.
        s, cx, cy, _ = cam_at(S, f); s00, cx0, cy0, _ = cam_at(S, 0)
        p = L['par']; x, y, w, h = layer_box(S, L); ox, oy = L.get('origin') or [x + w / 2, y + h / 2]; k = (s / s00) ** (p - 1)
        sc *= k; dx += cx - ox + k * (ox - cx0 - p * (cx - cx0)); dy += cy - oy + k * (oy - cy0 - p * (cy - cy0))
    t = f / S.get('fps', 24)
    if L.get('breath') and t > L['breath']['from']:
        b = L['breath']; dy -= b['amp'] * (1 - math.cos(2 * math.pi * (t - b['from']) / b['period']))
    return dx, dy, r, sc

def rows(S):
    """per frame: {'g': camera transform, 'n': {node id: [opacity, transform or 0]}}."""
    fps, N = S.get('fps', 24), S['frames']; out = []; s00, cx0, cy0, _ = cam_at(S, 0)
    for f in range(N):
        t = f / fps; s, cx, cy, rot = cam_at(S, f); n = {}
        g = 'translate(960px,540px) rotate(%.5fdeg) scale(%.6f) translate(%.3fpx,%.3fpx)' % (rot, s, -cx, -cy)
        for L in S['layers']:
            st = '' if 'src' in L else pick(L['sched'], f)
            op = key(L['op'], f) if L.get('op') else 1.0
            if st is None or op <= 0: continue
            dx, dy, r, sc = layer_tf(S, L, f)
            tf = 0 if not (dx or dy or r or sc != 1) else 'translate(%.3fpx,%.3fpx) rotate(%.4fdeg) scale(%.6f)' % (dx, dy, r, sc)
            n[L['id'] + (':' + st if st else '')] = [round(op, 4), tf]
        K = S.get('kit') or {}
        if K.get('dust'):
            d = K['dust']
            for i in range(d[4]):
                Ti = 5 + (i * 1.37) % 3; tau = t + i * 1.9 + 0.7; cyc = math.floor(tau / Ti); v = tau / Ti - cyc
                px = d[0] + _hash(i, cyc, 0.7) * (d[2] - d[0]) + (v - 0.5) * Ti * 7
                py = d[1] + _hash(i + 31, cyc, 0.7) * (d[3] - d[1]) - (v - 0.5) * Ti * 5 + 9 * math.sin(2 * math.pi * v * 1.3 + i)
                n['dust%d' % i] = [round(d[5] * math.sin(math.pi * v) ** 2, 4), 'translate(%.2fpx,%.2fpx)' % (px, py)]
        if K.get('glow'): n['glow'] = [round(K['glow'][3] * (1 + 0.25 * math.sin(2 * math.pi * t / 6.4 + 1.1)), 4), 0]
        for i, m in enumerate(K.get('steam') or []):          # 4 drawn shapes looped on fours, each melting into the next
            o = key(m['op'], f); ph = (f + round(m.get('ph', 0) * 4)) / 4; a = int(ph) % 4; p = ph - int(ph)
            if o > 0:
                n['steam%d-%d' % (i, a)] = [round(o * (1 - p), 4), 0]
                if p > 0: n['steam%d-%d' % (i, (a + 1) % 4)] = [round(o * p, 4), 0]
        if K.get('fade_black') and f >= K['fade_black'][0]:
            f0, f1 = K['fade_black']; n['fade'] = [round(min(1.0, (f - f0 + 1) / (f1 - f0)), 4), 0]
        out.append({'g': g, 'n': n})
    return out

def build(S, proj, assets_from=None):
    """write the HyperFrames project (index.html, compositions/, assets/, spec.json) into proj. Layer files are copied
    from assets_from (default: already in proj/assets)."""
    S = json.load(open(S)) if isinstance(S, str) else S
    A = os.path.join(proj, 'assets'); os.makedirs(A, exist_ok=True); os.makedirs(os.path.join(proj, 'compositions'), exist_ok=True)
    sid = S['cut'].lower().replace('-', ''); fps = S.get('fps', 24); dur = '%.5f' % (S['frames'] / fps); nodes = []
    def img(nid, src, x, y, w, h, style=''):
        if assets_from and os.path.abspath(assets_from) != os.path.abspath(A): shutil.copy(os.path.join(assets_from, src), A)
        assert os.path.exists(os.path.join(A, src)), 'missing asset ' + src
        size = ('width:%gpx;height:%gpx;' % (w, h)) if w else ''
        nodes.append('<img data-n="%s" src="assets/%s" decoding="sync" alt="" style="left:%gpx;top:%gpx;%s%s"/>' % (nid, src, x, y, size, style))
    for L in S['layers']:
        x, y, w, h = layer_box(S, L); style = 'mix-blend-mode:multiply;' if L.get('blend') == 'multiply' else ''
        if L.get('origin'): style += 'transform-origin:%gpx %gpx;' % (L['origin'][0] - x, L['origin'][1] - y)
        for n, (src, dx, dy) in states(L).items(): img(L['id'] + (':' + n if n else ''), src, x + dx, y + dy, w, h, style)
    K = S.get('kit') or {}
    for i, m in enumerate(K.get('steam') or []):
        for k in range(4):
            shutil.copy(os.path.join(KIT, 'steam-%d.png' % k), A)
            img('steam%d-%d' % (i, k), 'steam-%d.png' % k, m['x'] - m['w'] / 2, m['y'] - m['h'], m['w'], m['h'], 'filter:blur(1.2px);')
    if K.get('glow'):
        gx, gy, gr = K['glow'][:3]; nodes.append('<div data-n="glow" class="glow" style="left:%gpx;top:%gpx;width:%gpx;height:%gpx"></div>' % (gx - gr, gy - gr, 2 * gr, 2 * gr))
    if K.get('dust'): nodes += ['<i data-n="dust%d" class="dust"></i>' % i for i in range(K['dust'][4])]
    screen = '<div data-n="fade" style="position:absolute;inset:0;background:#000;opacity:0"></div>' if K.get('fade_black') else ''
    data = json.dumps({'fps': fps, 'frames': S['frames'], 'rows': rows(S)}, separators=(',', ':'))
    for name, dst in (('comp.tpl.html', 'compositions/%s.html' % sid), ('index.tpl.html', 'index.html')):
        t = open(os.path.join(LIB, name)).read()
        for k, v in (('__SID__', sid), ('__NODES__', '\n'.join(nodes)), ('__SCREEN__', screen), ('__DATA__', data), ('__DUR__', dur),
                     ('__IW__', str(S['iw'])), ('__IH__', str(S['ih'])), ('__CUT__', S['cut'])): t = t.replace(k, v)
        open(os.path.join(proj, dst), 'w').write(t)
    json.dump({'paths': {'blocks': 'compositions', 'components': 'compositions/components', 'assets': 'assets'}, 'media': {'autoProxy': True}}, open(os.path.join(proj, 'hyperframes.json'), 'w'), indent=1)
    json.dump({'name': 'video', 'private': True, 'type': 'module'}, open(os.path.join(proj, 'package.json'), 'w'), indent=1)
    json.dump(S, open(os.path.join(proj, 'spec.json'), 'w'), indent=1)
    print('built %s: %d frames, %s s, %d nodes -> %s' % (S['cut'], S['frames'], dur, len(nodes), proj)); return proj

def probe(mp4):
    r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-count_frames', '-show_entries', 'stream=width,height,r_frame_rate,nb_read_frames', '-of', 'json', mp4], capture_output=True, text=True, check=True)
    s = json.loads(r.stdout)['streams'][0]; a, b = s['r_frame_rate'].split('/')
    return {'w': s['width'], 'h': s['height'], 'fps': int(a) / int(b), 'frames': int(s['nb_read_frames'])}
def render(proj, out):
    """one render at a time across all builders (shared lock dir), one worker; raises unless the MP4 is 1920x1080, 24 fps
    and has exactly the spec's frame count."""
    S = json.load(open(os.path.join(proj, 'spec.json'))); out = os.path.abspath(out); os.makedirs(os.path.dirname(out), exist_ok=True)
    while True:
        try: os.mkdir(LOCK); break
        except FileExistsError: time.sleep(5)
    try:
        with open(os.path.join(proj, 'render.log'), 'w') as log:
            rc = subprocess.run(['npx', '--yes', HF, 'render', '--fps', str(S.get('fps', 24)), '--quality', 'high', '--workers', '1', '--output', out, '.'], cwd=proj, stdout=log, stderr=subprocess.STDOUT).returncode
    finally: os.rmdir(LOCK)
    if rc: raise RuntimeError('render failed, see %s/render.log' % proj)
    p = probe(out); want = {'w': W, 'h': H, 'fps': float(S.get('fps', 24)), 'frames': S['frames']}
    if p != want: raise RuntimeError('render is %s, spec wants %s' % (p, want))
    print('rendered %s: %dx%d, %g fps, %d frames' % (out, p['w'], p['h'], p['fps'], p['frames'])); return out

if __name__ == '__main__':
    a = sys.argv[1:]
    if len(a) < 3: sys.exit(__doc__)
    render(build(a[0], a[1], a[3] if len(a) > 3 else None), a[2])
