"""Split each scooter cut-out into layers so the wheels can spin (bottom to top):
  scooter-<t>-body.png    the sprite with the two spoke rings cleared (tyre, rim ring, hub drum stay: circles look the same turning)
  wheel-<t>-rear.png / wheel-<t>-front.png   the spoke ring, rebuilt rotationally symmetric from one clean
                          spoke period (so nothing wobbles when turned); square, the axle at the exact centre
  scooter-<t>-over.png    the static parts in front of the rims (rear muffler + shock, front fork + axle nut)
  scooter-<t>.png         the plain sprite (no spin needed): body + wheels + over at angle 0 = the drawing
Positions in sprites.json (pixel coords of the 1672x941 sprite canvas)."""
import json, sys
sys.path.insert(0, 'anim/S3/sprites')
from wheels_geom import *

H = 'anim/S3/sprites'
# The tyre, the rim ring and the hub drum are circles: they stay in the body layer (turning them changes nothing).
# Only the SPOKE ring (hub < r <= rin, rin = just past the rim's inner outline) spins. It is rebuilt rotationally
# symmetric from one clean spoke period (start = a gap centre, clear of the muffler/fork), so nothing wobbles.
WHEELS = {'rear':  dict(c=(480.1, 806.1), hub=33, rin=74, n=6, start=87),
          'front': dict(c=(1206.8, 805.4), hub=31, rin=72, n=5, start=87)}

def bilinear(img, X, Y):
    return np.stack([ndi.map_coordinates(img[..., k], [Y, X], order=1, mode='nearest') for k in range(4)], -1)

def build(t):
    S = np.asarray(Image.open(f'{H}/scooter-{t}.png')).astype(float) / 255
    pm = S.copy(); pm[..., :3] *= pm[..., 3:4]          # premultiplied
    h, w = S.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w].astype(float)
    body = S.copy(); over = np.zeros_like(S); meta = {}
    for nm, g in WHEELS.items():
        R = g['rin']; per = 360 / g['n']; size = 2 * R + 6; half = (size - 1) / 2
        px, py = round(g['c'][0] - half), round(g['c'][1] - half)   # integer paste; axle snapped to the wheel centre
        cx, cy = px + half, py + half
        occ = occ_mask(nm, (h, w))
        rr = np.hypot(xx - cx, yy - cy)
        ring = np.clip(R + 0.5 - rr, 0, 1) * np.clip(rr - g['hub'] + 0.5, 0, 1)   # 1 inside the spoke ring, 1 px soft edges
        over_m = occ & (ring > 0)
        over[over_m] = S[over_m]
        body[..., 3] *= np.where(occ, 1.0, 1 - ring)
        v, u = np.mgrid[0:size, 0:size].astype(float)
        dx, dy = u - half, v - half
        r = np.hypot(dx, dy); th = np.degrees(np.arctan2(dy, dx)) % 360
        ths = g['start'] + ((th - g['start']) % per)
        X = cx + r * np.cos(np.radians(ths)); Y = cy + r * np.sin(np.radians(ths))
        W = bilinear(pm, X, Y) * (np.clip(R + 0.5 - r, 0, 1) * np.clip(r - g['hub'] + 0.5, 0, 1))[..., None]
        a = W[..., 3:4]; out = np.where(a > 1e-4, W[..., :3] / np.maximum(a, 1e-4), 0)
        Image.fromarray((np.dstack([out, a]).clip(0, 1) * 255).round().astype(np.uint8), 'RGBA').save(f'{H}/wheel-{t}-{nm}.png')
        meta[nm] = {'file': f'wheel-{t}-{nm}.png', 'axle_xy': [round(cx, 1), round(cy, 1)], 'size': size,
                    'paste_xy': [px, py], 'spokes': g['n'],
                    'note': 'the spoke ring only; rotate about the image centre, paste at paste_xy between body and over; clockwise = rolling LEFT to RIGHT; one turn per 2*pi*131 = 823 px of travel at sprite scale (tyre radius 131 px)'}
    save = lambda A, p: Image.fromarray((A.clip(0, 1) * 255).round().astype(np.uint8), 'RGBA').save(f'{H}/{p}')
    save(body, f'scooter-{t}-body.png'); save(over, f'scooter-{t}-over.png')
    return meta

if __name__ == '__main__':
    J = {'canvas': [1672, 941], 'order': 'body, wheels, over (bottom to top)',
         'direction': 'moves LEFT to RIGHT', 'tyre_radius_px': 131}
    for t in ['day', 'dusk']:
        J[t] = {'plain': f'scooter-{t}.png', 'body': f'scooter-{t}-body.png', 'over': f'scooter-{t}-over.png', 'wheels': build(t)}
    json.dump(J, open(f'{H}/sprites.json', 'w'), indent=2)
    print(json.dumps(J['day'], indent=1))
