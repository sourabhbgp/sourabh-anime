"""S1-29-B round 6 step 2c: redo of the early opening (round 6 edits G02 to G06 drifted in size and skipped the crack).
D1, D2 (5, 12 %): edits of OUR shut door (refD-closed). D3, D4, D5 (22, 32, 42 %): pre-fill = open room + contact
shadow + our base figure moved toward the free edge (dx -140, -120, -100 plate px, full size) + our leaf K2 / K3 / L3 over her.
Guide frames G04, G05, G06 give the pose. Run: prod/lib/py prod/cuts/S1-29-B/r6c.py"""
import sys, json; sys.path.insert(0, 'prod/lib'); sys.path.insert(0, 'prod/cuts/S1-29-B'); import numpy as np
from PIL import Image
from r1a import DR
D = 'prod/cuts/S1-29-B/'; A = D + 'assets/'; T = '/tmp/s1lib/s29b/'; R6 = T + 'r6/'; S = (1024, 1536)
sp = json.load(open(D + 'spec.json')); lay = {l['id']: l for l in sp['layers']}
E = np.asarray(Image.open(T + 'empty-open.png').convert('RGB'), np.float32)
def over(dst, rgba, x, y):
    h, w = rgba.shape[:2]; a = rgba[..., 3:] / 255.0; dst[y:y + h, x:x + w] = dst[y:y + h, x:x + w] * (1 - a) + rgba[..., :3] * a
sh = np.asarray(Image.open(A + 'shadow.png').convert('RGB'), np.float32)
am = np.asarray(Image.open(A + 'amma-base.png'), np.float32)
ax, ay = lay['amma']['box'][:2]; sx, sy = lay['shadow']['box'][:2]
def up(a, p): Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).resize(S, Image.LANCZOS).save(p)
PRE = {2: (-160, 'K1'), 3: (-140, 'K2'), 4: (-120, 'K3'), 5: (-100, 'L3')}
for k, (dx, leaf) in PRE.items():
    F = E.copy(); h, w = sh.shape[:2]; F[sy:sy + h, sx + dx:sx + dx + w] *= sh / 255.0
    over(F, am, ax + dx, ay); over(F, np.asarray(Image.open(A + 'leaf-%s.png' % leaf), np.float32), DR[0], DR[1])
    up(F[DR[1]:DR[3], DR[0]:DR[2]], R6 + 'pre-D%d.png' % k)
OPEN = {1: 5, 2: 16, 3: 22, 4: 32, 5: 42}; GUIDE = {1: 2, 2: 3, 3: 4, 4: 5, 5: 6}
POSE = {
 1: "Only the four fingertips of her RIGHT hand curl round the inner free edge of the leaf at the height of the brass ring; she is hidden behind the door; nothing else of her.",
 2: "Her RIGHT arm (picture-left) bent up in the narrow gap, the hand gripping the leaf's free edge at chest height; her face, shoulder and arm show in the gap at exactly the size and height of image 1, the rest of her behind the wood.",
 3: "Her RIGHT arm (picture-left), elbow bent and down at her side, the hand gripping the leaf's free edge at chest height, drawing it back; she leans back a little with the weight. The arm is one piece from her own right shoulder, all of it inside the gap.",
 4: "Her RIGHT arm (picture-left) bent, hand gripping the free edge at chest height, pulling with a small effort, shoulders a little hunched.",
 5: "Her RIGHT forearm comes across the front of her chest, the hand gripping the leaf's free edge, the arm one piece from her right shoulder; the leaf covers her picture-right side.",
}
jobs = []
for k in ([int(a) for a in sys.argv[1:]] or range(1, 6)):
    g = R6 + 'img2-G%02d.png' % GUIDE[k]
    if k <= 1:
        p = ("Edit image 1 in place: this is our shut wooden door. Keep its camera, framing, frame, sill, wood, planks, crossbar, "
             "brass ring and light exactly. Change ONLY this: the leaf, hinged on the PICTURE-RIGHT jamb, swings INWARD into the "
             "room (away from the camera) and is now about %d percent open, so a narrow dark warm-brown gap shows at the LEFT jamb "
             "and the leaf's free edge with the ring has moved that little to the right; the leaf's bottom stays on the sill. Image 2 "
             "is a rough motion guide for the pose; image 3 shows the same doorway open with the old woman at her true size; image 4 "
             "is her colour sheet. %s No hand on the door frame, nothing else changes. Flat anime cel style, sharp as image 1, same "
             "image size and framing as image 1." % (OPEN[k], POSE[k]))
        refs = [R6 + 'img3-closed.png', g, R6 + 'img1-open.png', 'prod/look/AMMA-colour-sheet.png']
    else:
        p = ("Edit image 1 in place. Keep image 1's camera, framing, door frame, sill, warm dark room, the wooden leaf and its "
             "angle (about %d percent open, hinged on the picture-right jamb, swinging inward), and the old woman EXACTLY: her size, "
             "her head height, face, grey bun, red bindi, maroon blouse, the saree print and border, where she stands, her feet on "
             "the sill. Change ONLY her arms and hands, and lean her upper body a little, as image 2 (a rough motion guide: copy the "
             "pose, never its drawing). Pose: %s Exactly one head, two arms, two hands, every arm joined to her own shoulder; the "
             "other arm (her left) hangs at her side, hidden behind the leaf where the leaf covers it. Her hand holds the leaf's free "
             "edge from the room side; no hand on the door frame. The leaf stays as in image 1. Image 3 is her colour sheet. Flat "
             "anime cel style, sharp as image 1, same image size and framing." % (OPEN[k], POSE[k]))
        refs = [R6 + 'pre-D%d.png' % k, g, 'prod/look/AMMA-colour-sheet.png']
    jobs.append({'id': 'r6-D%d' % k, 'prompt': p, 'out': 'projects/film-01-do-thaliyan/' + D + 'r6/D%d%s-edit.png' % (k, 'b' if len(sys.argv) > 1 else ''),
                 'refs': [r if r.startswith('/') else 'projects/film-01-do-thaliyan/' + r for r in refs]})
json.dump({'defaults': {'aspect': '2:3'}, 'jobs': jobs}, open(D + ('jobs-r6-early.json' if len(sys.argv) < 2 else 'jobs-r6-D2b.json'), 'w'), indent=1)
print(len(jobs), 'jobs')
