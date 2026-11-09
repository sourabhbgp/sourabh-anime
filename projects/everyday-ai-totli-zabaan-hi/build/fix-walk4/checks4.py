"""checks on render/fix-walk/film-FINAL5-walk4.mp4 -> render/fix-walk/walk2-checks.json + PNG sheets
1 cuts: frame-to-frame difference spikes, found vs planned (2627, 2648, 2668, 2686, 2737 and the blend frames after them)
2 flash frames: a frame off both neighbours the same way in luma
3 motion: whole-image shift per frame (phase correlation inside each shot), frame of fastest downward settle vs each footfall
4 joins + untouched frames: bit exact outside 2588..2926, PSNR of re-encoded untouched frames, B entry vs FINAL5
5 sheets: 8 frames around each footfall (thumb + full-res detail with a fixed red line), joins old/new"""
import os, sys, json, subprocess
HERE2 = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(HERE2), 'fix-walk'))
from walklib import *
RD = os.path.join(P, 'render/fix-walk'); NEW = os.path.join(RD, 'film-FINAL5-walk4.mp4')
W = json.load(open(os.path.join(HERE2, 'walk4-frames.json'))); FR = {int(k): v for k, v in W['frames'].items()}; FF = W['footfalls']
A0, A1 = 2580, 2935
new = read_frames(A0, A1 - A0 + 1, NEW); old = read_frames(A0, A1 - A0 + 1)
N = lambda n: new[n - A0]; O = lambda n: old[n - A0]
rep = {}
shot = lambda n: FR[n]['shot'] if n in FR else ('N5-01' if n < 2627 else ('impact' if n < 2883 else 'after'))
# 1 cuts
D = {n: float(np.abs(N(n).astype(np.int16) - N(n - 1).astype(np.int16)).mean()) for n in range(A0 + 1, A1 + 1)}
Do = {n: float(np.abs(O(n).astype(np.int16) - O(n - 1).astype(np.int16)).mean()) for n in range(A0 + 1, A1 + 1)}
PLAN = [2627, 2628, 2629, 2648, 2649, 2650, 2668, 2669, 2670, 2686, 2737]
found = [n for n in range(2600, 2760) if D[n] > 6]
rep['cuts'] = dict(planned_incl_blends=PLAN, found_diff_gt6=found, diffs={n: round(D[n], 2) for n in range(2624, 2690)})
print('cut-like diffs (>6):', [(n, round(D[n], 1)) for n in found])
# 2 flash
L = {n: float(cv2.cvtColor(N(n), cv2.COLOR_BGR2GRAY).mean()) for n in range(A0, A1 + 1)}
flash = [n for n in range(A0 + 1, A1) if (L[n] - L[n - 1]) * (L[n] - L[n + 1]) > 0 and min(abs(L[n] - L[n - 1]), abs(L[n] - L[n + 1])) > 1.0]
rep['flash_frames'] = flash; print('flash frames', flash)
rep['luma'] = {n: round(L[n], 2) for n in range(2620, 2740)}
# 3 motion inside shots
def shift(a, b):
    g = lambda im: cv2.resize(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), (540, 960), interpolation=cv2.INTER_AREA).astype(np.float64)
    win = cv2.createHanningWindow((540, 960), cv2.CV_64F); (dx, dy), r = cv2.phaseCorrelate(g(a), g(b), win); return 2 * dx, 2 * dy
mv = {}
for n in list(range(2630, 2737)) + list(range(2885, 2915)):
    if shot(n) == shot(n - 1) and 'blend' not in FR.get(n, {}) and 'blend' not in FR.get(n - 1, {}): mv[n] = shift(N(n - 1), N(n))
rep['motion_px_per_frame'] = {n: [round(v[0], 2), round(v[1], 2)] for n, v in mv.items()}
tab = []
for k in ('c2', 'c3', 'c4', 'c5', 'c6', 'c8', 'c9'):
    fc = FF[k] * 30; cand = {n: mv[n][1] for n in range(int(fc) - 3, int(fc) + 4) if n in mv}
    if not cand: tab.append(dict(footfall=k, t=FF[k], frame=round(fc, 2), note='no same-shot pairs')); continue
    n = max(cand, key=cand.get)
    tab.append(dict(footfall=k, t=FF[k], sound_frame=round(fc, 2), shot=shot(int(round(fc))), fastest_down_between=[n - 1, n], px=round(cand[n], 2), off_frames=round(n - 0.5 - fc, 2)))
rep['settles'] = tab
for r in tab: print(r)
# 4 joins / untouched
rep['bit_exact_outside'] = {n: bool(np.array_equal(N(n), O(n))) for n in (2580, 2587, 2927, 2935)}
unt = [n for n in range(2588, 2927) if n not in FR]
ps = [psnr(N(n), O(n)) for n in unt]
rep['reencoded_untouched'] = dict(n=len(unt), min_psnr=round(float(min(ps)), 2), mean_psnr=round(float(np.mean([min(p, 99) for p in ps])), 2))
rep['B_entry_psnr_vs_FINAL5'] = {n: round(float(psnr(N(n), O(n))), 2) for n in (2882, 2883, 2884, 2886, 2890)}
rep['edges'] = {n: dict(diff_new=round(D[n], 2), diff_old=round(Do[n], 2)) for n in (2627, 2686, 2737, 2883, 2884, 2922)}
print('bit exact outside', rep['bit_exact_outside'], 'reencoded', rep['reencoded_untouched'], 'B entry', rep['B_entry_psnr_vs_FINAL5'])
print('edges', rep['edges'])
W3V = read_frames(A0, A1 - A0 + 1, os.path.join(RD, 'film-FINAL5-walk3.mp4'))
def dmean(F, n): return float(np.abs(F[n - A0].astype(np.int16) - F[n - 1 - A0].astype(np.int16)).mean())
rep['frame_diff_walk3_vs_walk4'] = {n: [round(dmean(W3V, n), 2), round(D[n], 2)] for n in range(2627, 2690)}
rep['dead_frames_2627_2736'] = [n for n in range(2628, 2737) if D[n] < 0.1]
rep['frame_diff_before_cut_walk3_vs_walk4'] = {n: [round(dmean(W3V, n - 1), 2), round(D[n - 1], 2)] for n in (2648, 2668, 2686)}   # pushes are zooms: phase correlation cannot see them
rep['outside_2627_2736_and_2883_2921_identical_to_walk3'] = all(np.array_equal(N(n), W3V[n - A0]) for n in range(A0, A1 + 1) if not (2627 <= n <= 2736 or 2883 <= n <= 2921))
rep['stretch_B_identical_to_walk3'] = all(np.array_equal(N(n), W3V[n - A0]) for n in range(2883, 2922))
md5 = lambda f: subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-map', '0:a', '-c', 'copy', '-f', 'md5', '-'], capture_output=True, text=True).stdout.strip()
rep['audio_md5'] = dict(walk3=md5(os.path.join(RD, 'film-FINAL5-walk3.mp4')), walk4=md5(NEW)); rep['audio_identical'] = rep['audio_md5']['walk3'] == rep['audio_md5']['walk4']
print('dead frames', rep['dead_frames_2627_2736'], 'diff before cuts', rep['frame_diff_before_cut_walk3_vs_walk4'], 'B same', rep['stretch_B_identical_to_walk3'], 'outside same', rep['outside_2627_2736_and_2883_2921_identical_to_walk3'], 'audio', rep['audio_identical'])
json.dump(rep, open(os.path.join(RD, 'walk4-checks.json'), 'w'), indent=1)
# 5 sheets
DET = {'W2': (500, 1500), 'W3': (420, 1100), 'W4': (560, 700), 'W5 N5-03': (360, 1000), 'N5-08': (735, 700)}
rows = []
for k in ('c2', 'c3', 'c4', 'c5', 'c6', 'c8', 'c9'):
    fc = int(round(FF[k] * 30)); row = []
    for n in range(fc - 4, fc + 4):
        im = N(n); sh = shot(n); th = cv2.resize(im, (180, 320), interpolation=cv2.INTER_AREA)
        cx, cy = DET.get(sh, (540, 960)); d = im[cy - 160:cy + 160, cx - 90:cx + 90].copy(); cv2.line(d, (0, 160), (179, 160), (0, 0, 255), 1)
        tile = np.vstack([th, d]); cv2.rectangle(tile, (0, 0), (179, 639), (0, 0, 255) if n == fc else (255, 255, 255), 2 if n == fc else 1)
        cv2.putText(tile, f'{n} {n / 30:.3f}', (4, 14), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
        cv2.putText(tile, f'{sh} dy {FR[n]["dy"]:+.1f}' if n in FR else sh, (4, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.38, (255, 255, 255), 1)
        row.append(tile)
    lab = np.zeros((640, 120, 3), np.uint8); cv2.putText(lab, k, (6, 300), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1); cv2.putText(lab, f'{FF[k]:.3f}s', (6, 330), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
    rows.append(np.hstack([lab] + row))
cv2.imwrite(os.path.join(RD, 'walk4-footfalls-sheet.png'), np.vstack(rows))
js = []
for n in (2627, 2648, 2668, 2686, 2737, 2884):
    for src, tag in ((O, 'FINAL5'), (N, 'walk4')):
        r = [cv2.resize(src(k), (135, 240), interpolation=cv2.INTER_AREA) for k in range(n - 3, n + 4)]
        lab = np.zeros((240, 110, 3), np.uint8); cv2.putText(lab, tag, (4, 110), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (255, 255, 255), 1); cv2.putText(lab, f'{n - 3}..{n + 3}', (4, 135), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
        js.append(np.hstack([lab] + r))
cv2.imwrite(os.path.join(RD, 'walk4-joins-sheet.png'), np.vstack(js))
