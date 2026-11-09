"""N4-PEAK, N4-PEAK-dry: the one face (film 80.50 of D3): C-E + tremble (+ tear). Run with lab/draw-test/.venv/bin/python."""
import os, sys, json
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import s4_night as n
D = os.path.join(n.PRJ, 'video-lip/mouths/N4-11-C-E'); X, Y, W = json.load(open(os.path.join(D, 'box.json')))['box']
def on(p, s):
    a = cv2.imread(os.path.join(n.UP, p + '.png')).astype(np.float32); m = cv2.imread(os.path.join(D, s + '.png'), cv2.IMREAD_UNCHANGED).astype(np.float32); k = m[..., 3:4] / 255
    a[Y:Y + W, X:X + W] = a[Y:Y + W, X:X + W] * (1 - k) + m[..., :3] * k; return a
if __name__ == '__main__':
    n.save('N4-PEAK', on('N4-11-C-E', 'tremble')); n.save('N4-PEAK-dry', on('N4-11-C-E-dry', 'tremble'))
    # patches on PEAK, above the jaw only: lips ellipse; jaw, chin and cheeks stay PEAK pixels. tremble = the plate itself
    O = os.path.join(n.PRJ, 'video-lip/mouths/N4-PEAK'); os.makedirs(O, exist_ok=True); P = cv2.imread(os.path.join(n.UP, 'N4-PEAK.png')).astype(np.float32); Dr = cv2.imread(os.path.join(n.UP, 'N4-PEAK-dry.png')).astype(np.float32)
    lips = np.zeros((W, W), np.float32); cv2.ellipse(lips, (690 - X, 1222 - Y), (112, 60), -10, 0, 360, 1, -1, cv2.LINE_AA); lips = cv2.GaussianBlur(lips, (0, 0), 5); lips[1292 - Y:] = 0
    strip = []
    for s in ('closed', 'press', 'aa', 'ee'):
        m = cv2.imread(os.path.join(D, s + '.png'), cv2.IMREAD_UNCHANGED).astype(np.float32); a = np.minimum(m[..., 3] / 255, lips); a[a < .004] = 0
        cv2.imwrite(os.path.join(O, s + '.png'), np.dstack([m[..., :3], a * 255]).astype(np.uint8)); strip.append(P[Y:Y + W, X:X + W] * (1 - a[..., None]) + m[..., :3] * a[..., None])
    m = cv2.imread(os.path.join(D, 'blink.png'), cv2.IMREAD_UNCHANGED).astype(np.float32); cv2.imwrite(os.path.join(O, 'blink.png'), m.astype(np.uint8))
    tear = np.clip(np.abs(P - Dr)[Y:Y + W, X:X + W].sum(2) / 18, 0, 1); a = m[..., 3] / 255 * (1 - cv2.GaussianBlur(tear, (0, 0), 1)); cv2.imwrite(os.path.join(O, 'blink-wet.png'), np.dstack([m[..., :3], a * 255]).astype(np.uint8))
    strip.append(P[Y:Y + W, X:X + W] * (1 - a[..., None]) + m[..., :3] * a[..., None])
    json.dump({'panel': 'N4-PEAK.png', 'dry_panel': 'N4-PEAK-dry.png', 'box': [X, Y, W], 'states': ['tremble (plate)', 'closed', 'press', 'aa', 'ee', 'blink', 'blink-wet', 'smile']}, open(os.path.join(O, 'box.json'), 'w'), indent=1)
    cv2.imwrite(os.path.join(O, 'check.png'), np.hstack([P[Y:Y + W, X:X + W]] + strip).astype(np.uint8))
    for k_, im in zip(('closed', 'press', 'aa', 'ee'), strip): print(k_, 'jaw zone max diff', float(np.abs(im - P[Y:Y + W, X:X + W])[1292 - Y:].max()))
