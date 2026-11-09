"""checks on render/fix-walk/film-FINAL5-walk.mp4 (writes render/fix-walk/checks.json and the PNGs):
1 bob measured back from the OUTPUT frames (ECC crop fit against the still), frame of fastest settle vs each footfall
2 flicker scan: luma per frame, frame to frame change, flash frames (a frame off both neighbours the same way)
3 joins: every cut/edge of the replaced stretches, old vs new; untouched-but-re-encoded frames vs FINAL5
4 contact sheet: 8 frames around every footfall, with a full res detail and a fixed red line so the few px read"""
import sys, json; sys.path.insert(0, __import__('os').path.dirname(__file__))
from walklib import *
import warnings; warnings.filterwarnings('ignore')
NEW = os.path.join(P, 'render/fix-walk/film-FINAL5-walk.mp4'); RD = os.path.join(P, 'render/fix-walk')
W = json.load(open(os.path.join(HERE, 'walk-frames.json'))); FR = {int(k): v for k, v in W['frames'].items()}; FF = W['footfalls']
A0, A1 = 2580, 2935
new = read_frames(A0, A1 - A0 + 1, NEW); old = read_frames(A0, A1 - A0 + 1)
N = lambda n: new[n - A0]; O = lambda n: old[n - A0]
rep = {}
# ---- 1 bob measured back
X4 = None
def fitcrop(img, p, U, x, y, w):
    global X4
    if p == 'N5-02-x4':
        if X4 is None: X4 = cv2.cvtColor(s5_grade(cv2.imread(os.path.join(HERE, 'up4/N5-02-x4.png'))), cv2.COLOR_BGR2GRAY).astype(np.float32) / 255
        g2 = X4
    else: g2 = cv2.cvtColor(plate(p).astype(np.uint8), cv2.COLOR_BGR2GRAY).astype(np.float32) / 255
    g1 = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255
    k = U * w / 1080; M = np.float32([[k, 0, U * x], [0, k, U * y]])
    try: cc, M = cv2.findTransformECC(g1, g2, M, cv2.MOTION_AFFINE, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 100, 1e-7), None, 5)
    except cv2.error: return None
    k = (M[0, 0] + M[1, 1]) / 2; return (M[1, 2] - 0.5 * k + 0.5) / U, k * 1080 / U, cc, abs(M[0, 1]) + abs(M[1, 0]), abs(M[0, 0] - M[1, 1])
meas = {}
for n, d in sorted(FR.items()):
    p, x, y, w, a = max(d['crops'], key=lambda c: c[4]); U = 4.0 if p == 'N5-02-x4' else 2.0
    if d['dip'] < 0.5: continue                                   # deep in the dip to black: nothing to fit
    r = fitcrop(N(n), p, U, x, y - d['dy'] * w / 1080, w)
    if r is None: print('no fit', n); continue
    ym, wm, cc, shear, aniso = r
    meas[n] = dict(dy_meas=round((y - ym) * 1080 / wm, 2), dy_plan=d['dy'], w_meas=round(wm, 2), w_plan=w, cc=round(float(cc), 4), shear=round(float(shear), 5), aniso=round(float(aniso), 5), shot=d['shot'])
rep['bob'] = meas
def settle_frame(c, lo, hi):
    """frame time of fastest downward image motion between lo..hi (measured dy, central difference at half frames)"""
    ns = [n for n in range(lo, hi) if n in meas and n + 1 in meas and meas[n]['shot'] == meas[n + 1]['shot']]
    v = {n + 0.5: meas[n + 1]['dy_meas'] - meas[n]['dy_meas'] for n in ns}
    k = max(v, key=v.get); return k, v[k]
table = []
for name, c in FF.items():
    fc = c * 30
    k, v = settle_frame(c, int(fc) - 5, int(fc) + 5)
    table.append(dict(footfall=name, t=c, frame_of_sound=round(fc, 2), fastest_settle_at_frame=k, px_per_frame=round(float(v), 2), off_frames=round(float(k - fc), 2), shot=meas[int(round(fc))]['shot'] if int(round(fc)) in meas else None))
rep['alignment'] = table
for r in table: print(r)
print('max |measured - planned| dy px', max(abs(m['dy_meas'] - m['dy_plan']) for m in meas.values()), 'min cc', min(m['cc'] for m in meas.values()),
      'max shear', max(m['shear'] for m in meas.values()), 'max aniso', max(m['aniso'] for m in meas.values()))
# ---- 2 flicker scan
lum = lambda im: float(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).mean())
L = {n: lum(N(n)) for n in range(A0, A1 + 1)}; Lo = {n: lum(O(n)) for n in range(A0, A1 + 1)}
D = {n: float(np.abs(N(n).astype(np.int16) - N(n - 1).astype(np.int16)).mean()) for n in range(A0 + 1, A1 + 1)}
flash = [n for n in range(A0 + 1, A1) if (L[n] - L[n - 1]) * (L[n] - L[n + 1]) > 0 and min(abs(L[n] - L[n - 1]), abs(L[n] - L[n + 1])) > 1.0]
CUTS = {2627: 'N5-01 -> FEET', 2643: 'FEET -> N5-02', 2686: 'N5-02 -> N5-03', 2737: 'N5-03 -> impact black'}
Do = {n: float(np.abs(O(n).astype(np.int16) - O(n - 1).astype(np.int16)).mean()) for n in range(A0 + 1, A1 + 1)}
spikes = [n for n in D if D[n] > Do[n] + 3 and n not in CUTS]
rep['flicker'] = dict(flash_frames=flash, unexplained_diff_spikes=spikes, luma=[[n, round(L[n], 2), round(Lo[n], 2), round(D.get(n, 0), 2)] for n in range(A0, A1 + 1)])
print('flash frames', flash, 'unexplained spikes', spikes)
# ---- 3 joins and re-encode
jo = {}
for n in (2627, 2643, 2686, 2737, 2883, 2884, 2885, 2922):
    jo[n] = dict(what=CUTS.get(n, {2883: 'first changed frame of B (dissolve end)', 2884: 'dissolve done', 2885: 'B', 2922: 'dip -> black'}.get(n)), diff_new=round(D[n], 2),
                 diff_old=round(float(np.abs(O(n).astype(np.int16) - O(n - 1).astype(np.int16)).mean()), 2), luma_before=round(L[n - 1], 2), luma_after=round(L[n], 2))
jo['2884_new_vs_old_psnr'] = round(float(psnr(N(2884), O(2884))), 2)
jo['2921_new_vs_old_luma'] = [round(L[2921], 2), round(Lo[2921], 2)]
unt = [n for n in range(2588, 2927) if n not in FR]
ps = [psnr(N(n), O(n)) if A0 <= n <= A1 else 99 for n in unt]
jo['reencoded_untouched_frames'] = dict(n=len(unt), min_psnr=round(float(min(ps)), 2), mean_psnr=round(float(np.mean([min(p, 99) for p in ps])), 2))
rep['joins'] = jo
for k, v in jo.items(): print(k, v)
# ---- dy graph
Wd, Hd = 1400, 420; g = np.full((Hd, Wd, 3), 255, np.uint8)
segs = [(2620, 2740), (2878, 2926)]; tot = sum(b - a for a, b in segs) + 20; sx = (Wd - 60) / tot
def X(n):
    o = 30
    for a, b in segs:
        if a <= n <= b: return int(o + (n - a) * sx)
        o += (b - a + 20) * sx
Y = lambda v: int(Hd / 2 + v * 18)
for a, b in segs:
    cv2.line(g, (X(a), Y(0)), (X(b), Y(0)), (200, 200, 200), 1)
    for n in range(a, b + 1, 10): cv2.putText(g, str(n), (X(n) - 14, Hd - 8), cv2.FONT_HERSHEY_SIMPLEX, 0.35, (90, 90, 90), 1)
for name, c in FF.items():
    n = c * 30
    if any(a <= n <= b for a, b in segs): xx = X(int(n)) + int((n - int(n)) * sx); cv2.line(g, (xx, 20), (xx, Hd - 30), (0, 0, 255), 1); cv2.putText(g, f'{name} {c:.3f}', (xx + 3, 32), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 0, 255), 1)
for n in sorted(meas):
    if n + 1 in meas and meas[n + 1]['shot'] == meas[n]['shot']:
        cv2.line(g, (X(n), Y(meas[n]['dy_plan'])), (X(n + 1), Y(meas[n + 1]['dy_plan'])), (200, 160, 0), 1)
    cv2.circle(g, (X(n), Y(meas[n]['dy_meas'])), 2, (0, 0, 0), -1)
for n, s in CUTS.items(): cv2.line(g, (X(n), Hd - 40), (X(n), Hd - 30), (0, 150, 0), 2)
cv2.putText(g, 'bob: measured from output frames (dots), planned (line); down = settle; red = footfall on the soundtrack; green ticks = cuts', (30, 14), cv2.FONT_HERSHEY_SIMPLEX, 0.42, (0, 0, 0), 1)
cv2.imwrite(os.path.join(RD, 'check-bob-graph.png'), g)
# ---- 4 contact sheet: per footfall 8 frames (c-3 .. c+4): thumb + full res detail with a fixed red line
DET = {'N5-01': (440, 500), 'FEET': (520, 1150), 'N5-02': (697, 700), 'N5-03': (360, 1000), 'N5-08': (735, 700)}   # output px centre of the detail box
rows = []
for name, c in FF.items():
    fc = int(round(c * 30)); row = []
    for n in range(fc - 3, fc + 5):
        im = N(n); sh = FR[n]['shot'] if n in FR else ('N5-01' if n < 2627 else 'N5-03')
        th = cv2.resize(im, (180, 320), interpolation=cv2.INTER_AREA)
        cx, cy = DET.get(sh, (540, 960)); d = im[cy - 160:cy + 160, cx - 90:cx + 90].copy(); cv2.line(d, (0, 160), (179, 160), (0, 0, 255), 1)
        tile = np.vstack([th, d]); col = (0, 0, 255) if n == fc else (255, 255, 255)
        cv2.rectangle(tile, (0, 0), (179, 639), col, 2 if n == fc else 1)
        cv2.putText(tile, f'{n} {n / 30:.3f}', (4, 14), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
        cv2.putText(tile, f'{sh} dy {FR[n]["dy"]:+.1f}' if n in FR else f'{sh} (unchanged)', (4, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.38, (255, 255, 255), 1)
        row.append(tile)
    lab = np.zeros((640, 120, 3), np.uint8); cv2.putText(lab, name, (6, 300), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1); cv2.putText(lab, f'{c:.3f}s', (6, 330), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
    rows.append(np.hstack([lab] + row))
cv2.imwrite(os.path.join(RD, 'check-footfalls-sheet.png'), np.vstack(rows))
# joins sheet: 3 frames each side of every edge, old row and new row
js = []
for n in (2627, 2643, 2686, 2737, 2884, 2922):
    for src, tag in ((O, 'FINAL5'), (N, 'walk')):
        r = [cv2.resize(src(k), (135, 240), interpolation=cv2.INTER_AREA) for k in range(n - 3, n + 3)]
        lab = np.zeros((240, 110, 3), np.uint8); cv2.putText(lab, f'{tag}', (4, 110), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (255, 255, 255), 1); cv2.putText(lab, f'{n - 3}..{n + 2}', (4, 135), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
        js.append(np.hstack([lab] + r))
cv2.imwrite(os.path.join(RD, 'check-joins-sheet.png'), np.vstack(js))
json.dump(rep, open(os.path.join(RD, 'checks.json'), 'w'), indent=1, default=float)
