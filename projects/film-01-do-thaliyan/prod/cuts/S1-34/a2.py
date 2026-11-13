"""a2: pose diagrams (stick legs, IK) for cycle drawings 2 to 8 + the Codex jobs. D px = d1-raw.png pixels."""
import json, math, numpy as np
from PIL import Image, ImageDraw
C = 'prod/cuts/S1-34/'; R = 'projects/film-01-do-thaliyan/prod/cuts/S1-34/'
HIP = {'N': (805, 540), 'F': (795, 538)}; TH, SH = 185, 150
A, B = np.array([653., 908.]), np.array([945., 893.])
S = [A + t * (B - A) for t in (0, .25, .5, .75)]
POLY = [(540, 941), (540, 760), (660, 660), (690, 600), (700, 562), (708, 558), (848, 588), (868, 590), (872, 488), (888, 488),
        (886, 590), (940, 572), (1075, 600), (1075, 941)]
def flat(sc): sc = np.array(sc); return dict(ankle=sc + (62, -58), heel=sc + (68, 6), toe=sc + (-68, -2))
SW = {  # swinging foot: ankle, heel, toe
 'lift':  dict(ankle=(1000, 800), heel=(1032, 792), toe=(957, 874)),
 'pass':  dict(ankle=(860, 800), heel=(892, 818), toe=(798, 852)),
 'reach': dict(ankle=(742, 828), heel=(752, 872), toe=(622, 850)),
 'back':  dict(ankle=(970, 835), heel=(1002, 862), toe=(885, 895)),      # rear foot of a contact pose, heel up
 'front': dict(ankle=(715, 850), heel=(722, 913), toe=(586, 897))}       # front foot of a contact pose, heel down
POSES = {  # drawing: (near leg, far leg)
 2: (flat(S[1]), SW['lift']), 3: (flat(S[2]), SW['pass']), 4: (flat(S[3]), SW['reach']),
 5: (SW['back'], SW['front']), 6: (SW['lift'], flat(S[1])), 7: (SW['pass'], flat(S[2])), 8: (SW['reach'], flat(S[3]))}
def knee(h, a):
    h, a = np.array(h, float), np.array(a, float); d = np.linalg.norm(a - h); d = min(d, TH + SH - 1)
    x = (TH * TH - SH * SH + d * d) / (2 * d); y = math.sqrt(max(TH * TH - x * x, 0)); u = (a - h) / np.linalg.norm(a - h); n = np.array([u[1], -u[0]])
    k1, k2 = h + u * x + n * y, h + u * x - n * y
    return k1 if k1[0] < k2[0] else k2            # the knee bends forward = toward picture left
d1 = Image.open(C + 'd1-raw.png').convert('RGBA'); W, H = d1.size
def diagram(n):
    im = Image.new('RGB', (W, H), 'white'); im.paste(d1, mask=d1.split()[3]); d = ImageDraw.Draw(im)
    d.polygon(POLY, fill='white'); d.line([(540, 918), (1075, 890)], fill='black', width=3)
    near, far = POSES[n]
    for leg, hip, col in ((far, HIP['F'], (40, 90, 255)), (near, HIP['N'], (230, 30, 30))):
        k = knee(hip, leg['ankle']); pts = [tuple(hip), tuple(k), tuple(leg['ankle'])]
        d.line(pts, fill=col, width=16, joint='curve'); d.polygon([tuple(leg['ankle']), tuple(leg['heel']), tuple(leg['toe'])], fill=col)
        for p in pts[1:]: d.ellipse([p[0] - 11, p[1] - 11, p[0] + 11, p[1] + 11], fill=col)
    im.save(C + 'pose-%d.png' % n)
WORDS = {
 2: "his NEAR (left) leg carries the weight: its foot is flat on the ground a little in front of his hips, the knee soft; his FAR (right) leg is behind him, the foot has just left the ground: heel up, toes pointing down, knee starting to bend",
 3: "his NEAR (left) leg stands straight under his hips with the foot flat on the ground (the passing pose); his FAR (right) leg is bent at the knee and swings forward past it: its foot is lifted a little off the ground beside the near shin, mostly hidden behind the near leg",
 4: "his NEAR (left) leg is now behind his hips, the foot still flat on the ground, the leg slanting back; his FAR (right) leg reaches forward toward picture left, knee almost straight, the foot just above the ground with the toes up, about to put the heel down",
 5: "the opposite contact pose: his FAR (right) leg is forward toward picture left with the heel just touching the ground, toes up; his NEAR (left) leg is back toward picture right with the toes on the ground and the heel lifted. The near leg is in front of the far leg where they cross",
 6: "his FAR (right) leg carries the weight: its foot is flat on the ground a little in front of his hips; his NEAR (left) leg is behind him, the foot has just left the ground: heel up, toes pointing down, knee starting to bend",
 7: "his FAR (right) leg stands straight under his hips with the foot flat on the ground (the passing pose); his NEAR (left) leg is bent at the knee and swings forward in front of it: its foot is lifted a little off the ground beside the far shin",
 8: "his FAR (right) leg is now behind his hips, the foot still flat on the ground, the leg slanting back; his NEAR (left) leg reaches forward toward picture left, knee almost straight, the foot just above the ground with the toes up, about to put the heel down"}
if __name__ == '__main__':
    jobs = []
    for n in range(2, 9):
        diagram(n)
        jobs.append({"id": "s34-d%d" % n, "aspect": "16:9", "transparent": True, "out": R + "d%d-raw.png" % n,
          "refs": [R + "d1-raw.png", R + "pose-%d.png" % n, "projects/film-01-do-thaliyan/prod/look/MILKMAN-colour-sheet.png"],
          "prompt": "Landscape 16:9, fully TRANSPARENT background. This is one drawing of a walk cycle for a 2D anime film. Image 1 is the key drawing (cut-out of the milkman pushing his bicycle, three-quarter view, walking toward picture left). Redraw image 1 and change ONLY HIS TWO LEGS: the cream dhoti folds below the kurta, the knees, shins, feet and dark chappals. EVERYTHING ELSE stays exactly the drawing of image 1, in exactly the same place and at exactly the same size in the frame (do not move, re-centre or resize anything): his head, face, hair, torso, grey-blue kurta, both arms and hands, the gamchha, both milk cans, and the whole bicycle (handlebar, frame, both wheels with NO spokes, mudguards, carrier). Image 2 is a POSE DIAGRAM in the same framing: the RED stick is his NEAR (left) leg with its foot, the BLUE stick is his FAR (right) leg with its foot, the thin black line is the ground. Put each leg's knee, ankle, heel and toes exactly where the diagram shows them, drawn as real legs in the style of image 1 (never draw the coloured sticks or the black line themselves; the bicycle parts that the diagram's white area hides stay as in image 1). THE POSE: " + WORDS[n] + ". A natural, slow, tired human walk: exactly two legs and two feet, each leg joined to his hips under the dhoti, the dhoti falls to the knees and its folds follow the thighs, bare brown shins, a dark chappal on each foot. A foot that is on the ground stands exactly on the ground line of the diagram, flat, never sunk below it. His legs are IN FRONT of the bicycle frame and the rear wheel. Same flat anime cel colours, same ink line, same soft shade, legs in soft even shade with no rim light. He is the milkman of image 3 (character sheet). Transparent everywhere else, also inside the wheels and between the frame tubes; no ground, no shadow, no text."})
    json.dump({"jobs": jobs}, open(C + 'jobs-4-cycle.json', 'w'), indent=1)
    S2 = Image.new('RGB', (4 * 400, 2 * 300), 'white')
    for i, n in enumerate(range(2, 9)): S2.paste(Image.open(C + 'pose-%d.png' % n).crop((500, 480, 1100, 930)).resize((400, 300)), ((i % 4) * 400, (i // 4) * 300))
    S2.save(C + 'chk/poses.jpg', quality=88)
