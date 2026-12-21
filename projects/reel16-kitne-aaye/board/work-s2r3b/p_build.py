"""P stills: contact = P-master-d. mid / end = the moved-plate composite (p_plate.py) + only his right forearm and hand
from the Codex drawing (end also his eyes). The plate, food, book, shawl and head stay the composite's pixels.
Breath = the end still with his shoulders and shawl lifted ~1 % by code (head, hands, table, plate untouched)."""
from lib import *
def arm(base_name, edit_name, armbox, eyes=None):
    Bs = load(base_name); Ea = align(Bs, load(edit_name), [armbox] + ([eyes] if eyes else []))[0]
    H, W = Bs.shape[:2]
    m = diffmask(Bs, Ea, armbox, thr=30)
    m = solid(m, close=15, grow=3)
    x0, y0, x1, y1 = px(Bs, armbox); k = np.zeros_like(m); k[y0:y1, x0:x1] = 1; m *= k
    mf = feather(m, 2); out = paste(Bs, Ea, mf)
    if eyes:
        e = np.zeros(out.shape[:2], np.uint8)              # two solid ellipses, one per eye (lids, lashes, iris)
        for (cx, cy) in [(604, 433), (703, 435)]:
            cv2.ellipse(e, (cx, cy), (58, 32), 0, 0, 360, 1, -1)
        ef = feather(e, 4); out = paste(out, Ea, ef); mf = np.maximum(mf, ef)
    print(f'  {edit_name}: matte {int((mf>0.5).sum())} px, outside {outside_diff(out, Bs, mf):.1f}')
    return out, mf
save(load('P-master-d.png'), 'out/P-contact.png')
# arm box: from the shawl opening down to just past the plate's far rim (fingertips), never the plate body
mid, mm = arm('P-plate-mid.png', 'P-slide-mid.png', [0.18, 0.40, 0.50, 0.585])
end, me = arm('P-plate-end.png', 'P-slide-end.png', [0.15, 0.40, 0.50, 0.615], eyes=[0.53, 0.20, 0.82, 0.30])
save(mid, 'out/P-slide-mid.png'); save(end, 'out/P-slide-end.png')
cv2.imwrite('masks/P-slide-mid.png', (mm * 255).astype(np.uint8)); cv2.imwrite('masks/P-slide-end.png', (me * 255).astype(np.uint8))
