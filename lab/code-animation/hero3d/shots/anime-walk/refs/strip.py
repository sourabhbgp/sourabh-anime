import json, sys, math
from PIL import Image, ImageDraw
data = json.load(open(sys.argv[1])); out = sys.argv[2]
keys = sys.argv[3:] or list(data.keys())
C, H = 150, 250
im = Image.new('RGB', (C * 12 + 10, (H * 2 + 24) * len(keys)), (245, 242, 235)); d = ImageDraw.Draw(im)
def proj(p, yaw):
    c, s = math.cos(yaw), math.sin(yaw)
    return (p[0] * c + p[2] * s, p[1], -p[0] * s + p[2] * c)
for r, k in enumerate(keys):
    v = data[k]; y0 = r * (H * 2 + 24)
    d.text((6, y0 + 4), f"{k}  cycle {v['cycle_s']}s stride {v['stride_legs']} bob {v['hip_bob_pct']}% knee@strike {v['knee_bend_at_strike_deg']} lean {v['chest_lean_deg']}", fill=(20, 20, 20))
    for row, yaw in enumerate((0, math.radians(55))):  # side (walking right), then 3/4 toward camera
        gy = y0 + 22 + row * H + H - 14
        d.line([(0, gy), (im.width, gy)], fill=(190, 185, 175))
        for x, p in enumerate(v['poses']):
            q = [proj(j, yaw) for j in p]; s = 105
            P = lambda i: (x * C + C / 2 + q[i][0] * s, gy - q[i][1] * s)
            near_is_R = True
            def limb(ids, col, w):
                d.line([P(i) for i in ids], fill=col, width=w, joint='curve')
            far, near = (90, 150, 220), (200, 60, 50)
            # left = blue (far side when walking right), right = red
            limb([4, 5, 6, 7], far, 4); limb([12, 13, 14], far, 3)
            limb([0, 1, 2, 3], (30, 30, 30), 5)
            limb([12, 15], (30, 30, 30), 3); limb([4, 8], (30, 30, 30), 3)
            hx, hy = P(3); d.ellipse([hx - 9, hy - 16, hx + 9, hy + 2], outline=(30, 30, 30), width=3)
            limb([8, 9, 10, 11], near, 4); limb([15, 16, 17], near, 3)
im.save(out); print(out, im.size)
