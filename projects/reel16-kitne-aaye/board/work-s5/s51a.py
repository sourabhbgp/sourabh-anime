"""s51a.py: the S5-1a drawings on ONE master (s51a-2 with the thumb). -> out/s51a-{master,smile,shoulders,back}.png (941x1672)"""
import sys, numpy as np, cv2; sys.path.insert(0, '../work-s2v5'); import comp as C
m = C.load('s51a-2.png')
def ed(base, name, boxes, mode='diff', fe=4, thr=24, out=None):
    e = C.load(name); e, w = C.align(base, e, boxes); k = C.diff_mask(base, e, boxes, thr=thr, grow=3, feather=fe) if mode == 'diff' else C.box_mask(base.shape, boxes, fe)
    r = C.paste(base, e, k); print(name, 'scale %.3f shift %.1f %.1f' % (w[0, 0], w[0, 2], w[1, 2]), 'outside', C.outside_diff(r, base, k)); return r, e
import thumb; base = thumb.draw(m, m, True)
him = [(.17, .115, .605, .452), (238/941, .44, 332/941, 770/1672), (425/941, .44, 575/941, 808/1672), (170/941, .44, 236/941, 745/1672)]
C.save(base, 'out/s51a-master.png')
r, _ = ed(base, 's51a-smile-1.png', [(618/941, 520/1672, 780/941, 650/1672)], fe=3, thr=18); C.save(r, 'out/s51a-smile.png'); girl = r
sh, e = ed(base, 's51a-shoulders-1.png', him); 
# the calm, tired face of the master on the tense body: features only, head registered
fb = (288, 440, 412, 540); g = lambda a: cv2.cvtColor(a.clip(0, 255).astype(np.uint8), cv2.COLOR_RGB2GRAY); t = g(base)[260:420, 230:470]; R = cv2.matchTemplate(g(sh)[230:460, 200:500], t, cv2.TM_CCOEFF_NORMED); _, sc, _, loc = cv2.minMaxLoc(R); dx, dy = loc[0]+200-230, loc[1]+230-260
print('head moved', dx, dy, 'score %.3f' % sc); mv = cv2.warpAffine(base, np.float32([[1, 0, dx], [0, 1, dy]]), (941, 1672), borderMode=cv2.BORDER_REPLICATE)
fm = np.zeros((1672, 941), np.float32); cv2.fillPoly(fm, [np.int32([(284, 446), (292, 420), (330, 408), (398, 408), (412, 440), (408, 470), (400, 488), (360, 492), (300, 488), (290, 470)])+np.int32([dx, dy])], 1); fm = cv2.GaussianBlur(fm, (0, 0), 2)
sh = C.paste(sh, mv, fm); C.save(sh, 'out/s51a-shoulders.png')
bk, _ = ed(girl, 's51a-back-1.png', him); C.save(bk, 'out/s51a-back.png')
