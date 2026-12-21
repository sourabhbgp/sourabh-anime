"""sink53.py: his forearm half way down (s53-sink-1) on the locked plate, shirt and jeans in the plate's tone, his other hand kept. -> out/s53s-sink.png"""
import numpy as np, cv2, s53, bat53, comp as C
b = s53.BS['both']; k = s53.patch(b, 's53-sink-1.png', s53.DOWN); z = np.zeros(k.shape[:2], np.float32); cv2.fillPoly(z, [np.int32(s53.DOWN)], 1)
dark = lambda p: ((p.max(2) < 120) & (p.max(2) > 34)).astype(np.float32); both = dark(k)*dark(b)*z; G = lambda q, s: cv2.GaussianBlur(q, (0, 0), s)
t = G((b-k).clip(-30, 30)*both[..., None], 22)/(G(both, 22)[..., None]+1e-3); k = k+t*G(dark(k)*z, .7)[..., None]                       # slow tone difference of the cloth
q = np.zeros(k.shape[:2], np.float32); R = [(792, 300), (830, 345), (846, 420), (855, 490), (868, 512), (890, 514), (902, 482), (915, 515), (935, 538), (955, 534), (966, 507), (975, 526), (993, 538), (1013, 526), (1021, 495), (1035, 488), (1050, 491), (1064, 470), (1156, 470), (1156, 960), (609, 960), (609, 300)]      # around the fingers
P = np.float32([(260+(x-641)*.311, 1160+y*.311) for x, y in R]); z4 = np.zeros((280*4, 260*4), np.uint8); cv2.fillPoly(z4, [np.int32((P-[230, 1200])*4)], 255); q[1200:1480, 230:490] = cv2.resize(z4, (260, 280), interpolation=cv2.INTER_AREA)/255.
r = C.paste(k, b, q); import thumb as T
g = lambda R: np.float32([(260+x*.311, 1160+y*.311) for x, y in R]); x0, y0, v = 350, 1210, 8; c = cv2.resize(r[y0:y0+100, x0:x0+70], None, fx=v, fy=v, interpolation=cv2.INTER_CUBIC); h = lambda R: np.int32(np.round((np.float32(R)-[x0, y0])*v)); sk = np.median(r[1232:1244, 335:347].reshape(-1, 3), 0); ink = (20, 14, 16)
out = T.spline(g([(364, 214), (398, 240), (430, 284), (449, 330), (452, 362), (443, 380), (430, 372), (424, 350)])); ix = T.spline(g([(364, 214), (392, 275), (419, 334), (423, 372), (422, 404)]))
cv2.fillPoly(c, [h(np.vstack([out, ix[::-1]]))], sk.tolist(), cv2.LINE_AA); cv2.polylines(c, [h(out)], False, ink, 14, cv2.LINE_AA); cv2.polylines(c, [h(ix)], False, ink, 14, cv2.LINE_AA); r[y0:y0+100, x0:x0+70] = cv2.resize(c, (70, 100), interpolation=cv2.INTER_AREA)
C.save(r, 'out/s53s-sink.png')
