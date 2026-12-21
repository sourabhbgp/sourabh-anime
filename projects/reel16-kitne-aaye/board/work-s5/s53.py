"""s53.py: S5-3 on ONE locked picture. Bat, his body and her body from out/s53-{master,lean,both}; hand states and faces are independent layers.
Film frame = crop of 1.09 (x 30-893, y 44-1578): no feet, no toe of the bat, eyes on the plan's places. His sock at the left edge is painted into the dark room."""
import sys, os, numpy as np, cv2; sys.path.insert(0, '../work-s2v5'); import comp as C
W, H = 941, 1672; CROP = (30, 44, 893, 1578); 
ARM = [(48, 850), (285, 850), (292, 965), (350, 965), (366, 850), (436, 690), (582, 690), (582, 1672), (422, 1672), (414, 1250), (380, 1080), (300, 1118), (190, 1130), (70, 1062), (48, 1040)]      # his forearm and the bat
HERS = [(434, 645), (838, 645), (838, 980), (852, 1000), (852, 1236), (588, 1236), (588, 1120), (434, 1120)]                                                                                # her arms, both sides of her body, the handle
LOW = [(48, 850), (285, 850), (292, 965), (350, 965), (366, 905), (436, 905), (582, 905), (582, 1330), (426, 1330), (290, 1330), (190, 1200), (70, 1062), (48, 1040)]                                    # his hand states
WALL = (520, 400, 585, 640)                                          # bare wall, for the tint
def patch(base, f, poly, fe=5):
    x0, y0, x1, y1 = cv2.boundingRect(np.int32(poly)); bx = [(x0/W, y0/H, (x0+x1)/W, (y0+y1)/H)]; e, w = C.align(base, C.load(f), bx); a, b, c, d = WALL; e = e+np.median((base-e)[b:d, a:c].reshape(-1, 3), 0)
    m = np.zeros((H, W), np.float32); cv2.fillPoly(m, [np.int32(poly)], 1); m = cv2.GaussianBlur(cv2.erode(m, np.ones((fe, fe))), (0, 0), fe/2); r = C.paste(base, e, m); ring = (m > .05) & (m < .95); print(f, 'shift %.1f %.1f' % (w[0, 2], w[1, 2]), 'step on the mask edge: median %.0f, 95%% %.0f' % tuple(np.percentile(np.abs(base-e).max(2)[ring], [50, 95])), 'outside %.2f' % C.outside_diff(r, base, m)); return r
BS = {'master': C.load('s53-master.png')}; BS['lean'] = patch(BS['master'], 's53-lean-1.png', ARM); BS['both'] = patch(BS['lean'], 's53-both-1.png', HERS)
def sock(p):
    m = np.zeros((H, W), np.float32); cv2.fillPoly(m, [np.int32([(0, 1440), (38, 1452), (58, 1462), (50, 1500), (52, 1560), (70, 1600), (110, 1640), (110, 1672), (0, 1672)])], 1); m = cv2.GaussianBlur(m, (0, 0), 1.0); return C.paste(p, np.repeat(np.repeat(np.median(p[1380:1420, 2:14].reshape(-1, 3), 0)[None, None], H, 0), W, 1), m)
def thumb_low(r):                                                     # the thumb of the hanging right hand, beside the index finger
    import thumb as T
    x0, y0, z = 330, 1290, 8; c = cv2.resize(r[y0:y0+100, x0:x0+60], None, fx=z, fy=z, interpolation=cv2.INTER_CUBIC); g = lambda P: np.int32(np.round((np.float32(P)-[x0, y0])*z)); sk = np.median(r[1300:1312, 318:330].reshape(-1, 3), 0); ink = (20, 14, 16)
    out = T.spline(np.float32([(344.5, 1307), (352, 1316), (359.5, 1330), (364.5, 1346), (366, 1360), (363, 1368.5), (358.5, 1367), (356.6, 1358)])); inn = np.float32([(358, 1350), (353.5, 1333), (347, 1318)])
    cv2.fillPoly(c, [g(np.vstack([out, inn]))], sk.tolist(), cv2.LINE_AA); cv2.polylines(c, [g(out)], False, ink, 16, cv2.LINE_AA); cv2.polylines(c, [g(T.spline(np.float32([(344.2, 1305.5), (350, 1323), (354.2, 1339), (357.4, 1351), (357, 1359)])))], False, ink, 16, cv2.LINE_AA)
    r = r.copy(); r[y0:y0+100, x0:x0+60] = cv2.resize(c, (60, 100), interpolation=cv2.INTER_AREA); return r
LOWER = [(x+60, y+660) for x, y in [(432, 172), (452, 178), (484, 181), (508, 178), (522, 186), (528, 193), (545, 200), (575, 209), (586, 214), (586, 580), (426, 580), (426, 300), (420, 250)]]      # her right fist and forearm, under her left arm
def state(name, base='both'):
    if name == 'left':                                               # her near (left) arm of 'both', everything under it from 'lean': handle, his hand, her far hand hanging
        m = np.zeros((H, W), np.float32); cv2.fillPoly(m, [np.int32(LOWER)], 1); m = cv2.GaussianBlur(m, (0, 0), 1.0); r = C.paste(BS['both'], BS['lean'], m)
        x4 = cv2.resize(r[800:900, 480:680], None, fx=4, fy=4, interpolation=cv2.INTER_CUBIC); f = lambda P: np.int32([[(470+x/6-480)*4, (760+y/6-800)*4] for x, y in P]); ink = (20, 14, 16)
        for L in ([(196, 428), (206, 446), (270, 466), (400, 474), (560, 466), (674, 494)], [(674, 494), (745, 560), (870, 606), (1000, 652), (1090, 688), (1190, 714)]): cv2.polylines(x4, [f(L)], False, ink, 7, cv2.LINE_AA)
        r[800:900, 480:680] = cv2.resize(x4, (200, 100), interpolation=cv2.INTER_AREA); return r
    r = patch(BS[base], f's53-{name}-{VER.get(name, 1)}.png', DOWN if name == 'low' else LOW)
    if name in HAND and os.path.exists(f'h-{name}-1.png'):           # five digits, from an edit of the enlarged hand
        (x0, y0), P = HAND[name]; r = face(r, f'../h-{name}', (x0, y0), 200, P, 2.0)
    return thumb_low(r) if name == 'low' else r
HAND = {'clear': ((330, 900), [(362, 905), (512, 905), (512, 1030), (440, 1045), (380, 1040), (350, 990)])}
VER = {'open': 2}; DOWN = LOW[:7]+[(582, 1330), (426, 1330), (420, 1452), (310, 1452), (240, 1330), (190, 1200), (70, 1062), (48, 1040)]
def face(base, name, org, size, poly, feather=2.0):                  # features only: a crop edit back at its place, registered, inside one polygon
    x0, y0 = org; big = cv2.resize(base[y0:y0+size, x0:x0+size], (1254, 1254), interpolation=cv2.INTER_CUBIC); pz = np.zeros((1254, 1254), np.float32); s = 1254/size; P = (np.float32(poly)-[x0, y0])*s; cv2.fillPoly(pz, [np.int32(P)], 1)
    x, y, w, h = cv2.boundingRect(np.int32(P)); e, wp = C.align(big, C.load(name[3:]+'-1.png' if name.startswith('../') else f'f-{name}-1.png'), [(x/1254, y/1254, (x+w)/1254, (y+h)/1254)]); ring = cv2.dilate(pz, np.ones((41, 41)))-pz; e = e+np.median((big-e)[ring > 0], 0)
    print(name, 'shift %.1f %.1f px of 1254' % (wp[0, 2], wp[1, 2]), 'edge diff %.1f' % np.abs(big-e).max(2)[ring > 0].mean()); m = np.zeros((H, W), np.float32); cv2.fillPoly(m, [np.int32(np.round(poly))], 1); m = cv2.GaussianBlur(m, (0, 0), feather)
    r = base.copy(); r[y0:y0+size, x0:x0+size] = cv2.resize(e, (size, size), interpolation=cv2.INTER_AREA); return C.paste(base, r, m)
HIM = [(226, 556), (262, 560), (300, 562), (330, 560), (374, 566), (372, 600), (358, 640), (340, 676), (300, 690), (262, 668), (232, 628)]
if __name__ == '__main__':
    g = np.hstack([np.clip((BS[n][830:1250, 20:880]-128)*1.2+128, 0, 255) for n in ('lean', 'both')]); C.save(cv2.resize(g, None, fx=1.2, fy=1.2, interpolation=cv2.INTER_CUBIC), '/private/tmp/claude-501/s/148420935558/scratchpad/z.png')
