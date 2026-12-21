"""film.py: all stills of scene 5 in film order -> film/<slot>.png (1x, 941x1672). Names, times and words: STILLS (read by sheet.py and put_frames.py)."""
import os, sys, contextlib, io, numpy as np, cv2; sys.path.insert(0, '../work-s2v5'); import comp as C
STILLS = [  # slot, start, name, words or what happens
 ('S5-1a-1', 0.00, 'She comes to the door', 'Before and between her words: small closed smile, ball up.'),
 ('S5-1a-2', 0.10, '"Bhaiya, ek over?"', 'Open sounds of 0.10 to 1.48.'),
 ('S5-1a-3', 0.81, 'Her "o"', 'The o of "over".'),
 ('S5-1a-4', 1.50, 'He snaps: "Dikhta nahi?"', 'Shoulders up, head stays down. Open sounds of 1.50 to 2.13.'),
 ('S5-1a-5', 1.62, 'The snap, half open', 'Half mouth of the same line.'),
 ('S5-1a-6', 2.17, '"Padh raha hoon!"', 'Shoulders already down again. Open sounds of 2.17 to 3.18.'),
 ('S5-1a-7', 2.30, 'The same, half open', 'Half mouth of the same line.'),
 ('S5-1a-8', 2.95, 'Her smile is gone', 'Only her face changes.'),
 ('S5-1a-8o', 2.95, 'The same, his words go on', 'His open mouth of 2.95 to 3.18 with her flat face.'),
 ('S5-1a-8h', 3.02, 'The same, half open', 'Half mouth of the same words.'),
 ('S5-1a-9', 3.10, 'He stops', 'He draws back from the book. Cut at 3.20.'),
 ('S5-1b-1', 3.20, 'He hears himself', 'The breath caught, 3.27 to 3.65.'),
 ('S5-1b-2', 3.50, 'Eyes up, to nobody', 'Only his eyes. He does not look at her.'),
 ('S5-1b-3', 3.70, 'Her arm sinks', '3.70 to 4.20.'),
 ('S5-1b-4', 4.45, 'His lips shut, she turns', 'Lips 4.45, she turns 4.50.'),
 ('S5-1b-4b', 4.60, 'She passes', 'Between 4 and 5: feet together, weight on the front foot, which stands where it stood in 4.'),
 ('S5-1b-5', 4.75, 'She is going', 'Half behind the door frame.'),
 ('S5-1b-6', 5.00, 'The empty door', 'Held. Nobody there any more.'),
 ('S5-1b-7', 5.45, 'The breath goes out', 'One small sinking, soft dissolve on the breath, then held.'),
 ('S5-1b-9', 6.10, 'Lids down', 'Same body. They stay down to the cut at 6.70.'),
 ('S5-2-1', 6.70, 'What he sees', 'She plays alone, nothing in her hands. Held for the whole shot.'),
 ('S5-2-2', 7.80, 'The bat lifted', '7.80 to 8.00 only (sleeves), then picture 1 again to 9.60.'),
 ('S5-3-01', 9.60, 'The bat between them', 'He is already on his knees, eyes down. Also between her words.'),
 ('S5-3-02', 9.84, '"Aapne bola tha, kisi ko nahi."', 'Her mouth, 9.84 to 11.09 and 11.41 to 12.29.'),
 ('S5-3-03', 11.45, 'It lands', 'Only his brows. The pause 12.29 to 12.95 is this picture.'),
 ('S5-3-03m', 11.45, '"kisi ko nahi"', 'Her open mouth with his raised brows, to 12.29.'),
 ('S5-3-04', 12.95, '"Tum \'kisi\' thodi ho."', 'The handle leans to her. His mouth, 12.95 to 14.38.'),
 ('S5-3-04s', 12.95, 'The same, mouth shut', 'Between his words.'),
 ('S5-3-04b', 13.55, 'Her left hand on the way', 'Half way up, his mouth open.'),
 ('S5-3-04bs', 13.55, 'The same, mouth shut', 'Between his words.'),
 ('S5-3-05', 13.75, 'Her left hand', 'Top of the handle, his mouth open.'),
 ('S5-3-05s', 13.75, 'The same, mouth shut', 'Between his words.'),
 ('S5-3-05b', 14.25, 'Her right hand on the way', 'Half way up under the left arm, open. His mouth shut.'),
 ('S5-3-06', 14.45, 'Her right hand', 'Under it. Palms sound 14.45. Grip A.'),
 ('S5-3-07', 14.75, 'She is happy', 'Closed smile, eyes on the bat.'),
 ('S5-3-08', 15.15, 'His fingers open', ''),
 ('S5-3-09', 15.45, 'His hand is clear', ''),
 ('S5-3-09b', 15.62, 'His hand half way down', ''),
 ('S5-3-10', 15.80, 'His hand sinks', 'It stays there to the end.'),
 ('S5-3-11', 16.10, 'One blink', '16.10 to 16.30, then picture 10 again to 16.90. Cut on his face.')]
HR = [(530+x/620*150, 835+y/620*150) for x, y in [(140, 84), (262, 84), (330, 140), (366, 240), (372, 300), (340, 372), (292, 408), (210, 402), (112, 398), (92, 330), (86, 250), (90, 165), (136, 160)]]     # her right hand in S5-3-05b (crop hand-r.png)
NEED = ['f-1a-open', 'f-1a-half', 'f-1a-hershut', 'f-1a-hero', 'f-1b-look', 'f-1b-lips', 'f-1b-lids', 'f-53-brows', 'f-53-talk', 'f-53-blink', 'f-53-hersmile', 'f-53-hertalk', 's53-left', 's53-open', 's53-clear', 's53-low']
if __name__ == '__main__':
    miss = [n for n in NEED if not os.path.exists(n+'-1.png')]; only = sys.argv[1:] or ['1a', '1b', '2', '3']; print('missing', miss)
    import s53, s51b, bat53, faces5 as F5; ell = lambda x, y, rx, ry: [(x+rx*np.cos(t), y+ry*np.sin(t)) for t in np.linspace(0, 6.283, 24)]; W, H = 941, 1672; sv = lambda p, n: C.save(F5.nail(p, n[:5] == 'S5-1a') if n[:4] == 'S5-1' else p, f'film/{n}.png')
    if '1a' in only:
        L = lambda n: C.load(f'out/s51a-{n}.png'); M, S, B, SM = L('master'), L('shoulders'), L('back'), L('smile'); hm = lambda p, n, dy=0: s53.face(p, n, (240, 385+dy), 200, ell(344, 527+dy, 21, 12), 1.5); her = lambda p, n: s53.face(p, n, (610, 500), 180, ell(712, 615, 21, 13), 1.5)
        sv(her(M, '1a-hershut'), 'S5-1a-1'); sv(M, 'S5-1a-2'); sv(her(M, '1a-hero'), 'S5-1a-3'); S = her(S, '1a-hershut'); S = F5.snap(S); sv(hm(S, '1a-open'), 'S5-1a-4'); sv(hm(S, '1a-half'), 'S5-1a-5')
        T = her(M, '1a-hershut'); sv(hm(T, '1a-open', -9), 'S5-1a-6'); sv(hm(T, '1a-half', -9), 'S5-1a-7'); 
        FP = [(677, 556), (690, 549), (712, 546), (735, 549), (748, 556), (745, 592), (735, 608), (725, 620), (712, 623), (694, 617), (676, 594)]; m = np.zeros((H, W), np.float32); cv2.fillPoly(m, [np.int32(FP)], 1); m = cv2.GaussianBlur(m, (0, 0), 1.2)
        up = cv2.warpAffine(SM, np.float32([[1, 0, .3], [0, 1, -4.3]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); SM = C.paste(T, up, m); sv(SM, 'S5-1a-8'); sv(hm(SM, '1a-open', -9), 'S5-1a-8o'); sv(hm(SM, '1a-half', -9), 'S5-1a-8h')       # her features back on the locked head
        B[500:665, 610:790] = SM[500:665, 610:790]; sv(B, 'S5-1a-9')
    if '1b' in only:
        F = [(160+.6*x, 400+.6*y) for x, y in [(80, 58), (210, 56), (352, 58), (372, 110), (372, 170), (335, 225), (275, 300), (235, 325), (195, 300), (145, 240), (102, 198), (78, 142)]]; f = lambda p, n: s53.face(p, n, (160, 400), 240, F); m = s51b.mix
        A8 = C.load('film/S5-1a-8.png'); n1 = F5.sis_flat(m('empty', 'stand'), A8); sv(n1, 'S5-1b-1'); sv(f(n1, '1b-look'), 'S5-1b-2'); sv(f(F5.sis_down(m('empty', 'arm')), '1b-look'), 'S5-1b-3'); sv(f(m('empty', 'turn'), '1b-lips'), 'S5-1b-4'); z = np.load('layers/s51b-pass.npz'); sv(f(C.paste(m('empty'), z['e'], z['m']), '1b-lips'), 'S5-1b-4b'); sv(f(m('empty', 'out'), '1b-lips'), 'S5-1b-5')
        sv(f(m('empty'), '1b-lips'), 'S5-1b-6'); s1 = m('empty', 'sink1'); sv(f(s1, '1b-lips'), 'S5-1b-7'); sv(f(s1, '1b-lids'), 'S5-1b-9')
    if '2' in only:
        for i, n in enumerate(('ready', 'swing1', 'swing2')): sv(C.load(f'out/s52-{n}.png'), f'S5-2-{i+1}')
    if '3' in only:
        x0, y0, x1, y1 = s53.CROP; HER = [(624, 474), (660, 473), (700, 473), (742, 473), (744, 500), (737, 542), (702, 577), (672, 592), (645, 587), (632, 562), (624, 520)]
        me = lambda p, n: s53.face(p, n, (170, 490), 240, s53.HIM); sh = lambda p, n: s53.face(p, n, (600, 420), 200, HER); yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        lo = np.clip((yy/H-.30)/.60, 0, 1); lo = lo*lo*(3-2*lo); up = np.clip(1-yy/H/.22, 0, 1); G53 = ((1-.20*lo-.10*up)[..., None]*(1-lo[..., None]*np.float32([0, .015, -.03])))*np.float32([.955, .955, .965])      # same evening light as S5-2: falls off downward
        def cr(p, n, happy=False):
            f = (cv2.resize(s53.sock(p)[y0:y1, x0:x1], (W, H), interpolation=cv2.INTER_LANCZOS4)*G53).clip(0, 255); z = f[1545:1585, 15:50]; z[z.max(2) > 62] = np.median(f[1500:1540, 8:24].reshape(-1, 3), 0)       # pale speck behind his knee
            f = F5.patches(f); f = F5.fist(f) if '-05' in n else F5.sleeve(f) if '-04b' in n else f; sv(F5.smile(f) if happy else f, n)
        ST = lambda n: bat53.put(C.load(f'out/s53s-{n}.png'), bat53.UP if n == 'master' else bat53.LEAN, bat53.OLD.get(n, (-.0589, 530.7))); half = C.load('out/s53s-half0.png'); half = s53.face(half, '../h-half', (560, 830), 200, [(560+x/3.5, 830+y/3.5) for x, y in [(243, 262), (240, 205), (268, 194), (330, 198), (452, 268), (470, 300), (440, 326), (250, 322)]], 1.0); half = bat53.put(half, bat53.LEAN, bat53.OLD['lean'])
        M, LN, LF, BO = ST('master'), ST('lean'), ST('left'), ST('both'); cr(M, 'S5-3-01'); cr(sh(M, '53-hertalk'), 'S5-3-02'); m3 = me(M, '53-brows'); cr(m3, 'S5-3-03'); cr(sh(m3, '53-hertalk'), 'S5-3-03m')
        for p, n in ((LN, '04'), (half, '04b'), (LF, '05')): cr(me(p, '53-talk'), 'S5-3-'+n); cr(me(p, '53-brows'), f'S5-3-{n}s')
        lb = C.load('out/s53s-left-b.png'); lb = s53.face(lb, '../h-r', (530, 835), 150, HR, 1.0) if HR else lb; cr(me(bat53.put(lb, bat53.LEAN, tight=(535, 850, 585, 942)), '53-brows'), 'S5-3-05b'); cr(me(BO, '53-brows'), 'S5-3-06'); G = lambda p: sh(me(p, '53-brows'), '53-hersmile'); lo = ST('low')
        for p, n in ((BO, '07'), (ST('open'), '08'), (ST('clear'), '09'), (ST('sink'), '09b'), (lo, '10')): cr(G(p), 'S5-3-'+n, True)
        cr(sh(me(lo, '53-blink'), '53-hersmile'), 'S5-3-11', True)
