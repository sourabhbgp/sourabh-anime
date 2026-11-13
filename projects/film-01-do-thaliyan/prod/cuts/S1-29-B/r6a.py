"""S1-29-B round 6 (GIF approach), step 2a: refs and the 13 in-place edit jobs.
Guide = sheetR6-guide.png (Codex sprite sheet, 4x4) cut to /tmp/s1lib/s29b/r6/g/G01..G16.png.
Per job: image 1 = OUR sharp doorway (refR4-open: film base in the open room, plate px DR) at 1024x1536,
image 2 = the guide frame at 1024x1536, image 3 = our shut door (wood), image 4 = AMMA colour sheet.
Run: prod/lib/py prod/cuts/S1-29-B/r6a.py"""
import json
from PIL import Image
D = 'prod/cuts/S1-29-B/'; T = '/tmp/s1lib/s29b/r6/'; S = (1024, 1536)
Image.open(D + 'refR4-open.png').convert('RGB').resize(S, Image.LANCZOS).save(T + 'img1-open.png')
Image.open(D + 'refD-closed.png').convert('RGB').resize(S, Image.LANCZOS).save(T + 'img3-closed.png')
OPEN = {2: 3, 3: 8, 4: 14, 5: 22, 6: 30, 7: 38, 8: 46, 9: 60, 10: 70, 11: 80, 12: 88, 13: 94, 14: 100}
POSE = {
 2: "Only her fingertips of her RIGHT hand (picture-left) show on the inner free edge of the leaf in the thin dark gap; nothing else of her.",
 3: "In the gap: part of her face peeking and her RIGHT hand (picture-left arm) gripping the leaf's free edge at chest height, forearm joined to her own shoulder inside the gap.",
 4: "In the gap: her face, picture-left shoulder and her RIGHT arm bent up, the hand gripping the leaf's free edge at chest height; the rest of her behind the wood.",
 5: "Her RIGHT arm (picture-left) bent, elbow down, hand gripping the free edge at chest height, drawing it back; head, shoulder and saree down to the hem in the gap; she leans back a little with the weight.",
 6: "Her RIGHT arm (picture-left) bent, hand gripping the free edge, pulling with a small effort, shoulders a little hunched; half of her in the gap.",
 7: "Her RIGHT forearm across the front of her chest, the hand gripping the leaf's free edge, the arm one piece from her right shoulder; most of her seen, feet on the sill.",
 8: "Her RIGHT forearm across her chest, hand gripping the free edge, pulling it toward her right side; her left arm hangs at her side; feet together on the sill.",
 9: "Her RIGHT forearm straight across her body at waist-chest height, hand on the free edge, pushing it the last way; her left hand hangs at her side.",
 10: "Her RIGHT arm reaching across her body, hand on the free edge, the arm nearly straight; left hand at her side.",
 11: "Hand change: her RIGHT hand has let go and comes back to rest at her waist; her LEFT arm (picture-right) reaches out to her side, hand on the leaf's free edge.",
 12: "Her LEFT arm (picture-right) reaches out to her side, the hand holding the brass ring on the nearly edge-on leaf; right arm hanging at her side.",
 13: "Her LEFT hand just letting go of the ring, fingers opening, arm still out to her side; right arm at her side.",
 14: "Her LEFT arm coming down, the open hand a little away from her thigh; right arm at her side.",
}
jobs = []
for k in range(2, 15):
    Image.open(T + 'g/G%02d.png' % k).convert('RGB').resize(S, Image.LANCZOS).save(T + 'img2-G%02d.png' % k)
    p = ("Edit image 1 in place. Keep image 1's camera, framing, size, line quality and colours exactly: the blue-grey wooden door "
         "frame, the sill, the warm dark room. Change ONLY the door leaf angle and her arm and body pose, exactly as image 2 (a rough "
         "motion guide: copy its pose, door angle and where she stands; never its drawing quality). THE DOOR: the same wooden leaf as "
         "image 3 (planks, crossbar, round brass ring on the free edge), hinged on the PICTURE-RIGHT jamb, swinging INWARD into the "
         "room, away from the camera; here it is about %d percent open, so the free edge with the ring is that far from the left "
         "jamb toward the right and the leaf looks that much narrower; its bottom stays on the sill line; it never covers the frame "
         "or comes toward us. HER: the same old woman as image 1 and the colour sheet (image 4), about 70, same face, grey bun, red "
         "bindi, maroon blouse, cream saree with the SAME maroon flower print and border as image 1, green bangles, barefoot, same "
         "height and size as image 1. Pose: %s Every arm one piece joined to her own shoulder; exactly one head, two arms, two hands; "
         "no hand on the door frame; slow, careful, a small effort of an old woman. Flat anime cel style, sharp lines as image 1. "
         "Same image size and framing as image 1, the doorway in the same place." % (OPEN[k], POSE[k]))
    jobs.append({'id': 'r6-G%02d' % k, 'prompt': p, 'out': D + 'r6/G%02d-edit.png' % k,
                 'refs': [T + 'img1-open.png', T + 'img2-G%02d.png' % k, T + 'img3-closed.png', 'prod/look/AMMA-colour-sheet.png']})
for j in jobs:
    j['out'] = 'projects/film-01-do-thaliyan/' + j['out']
    j['refs'] = [r if r.startswith('/') else 'projects/film-01-do-thaliyan/' + r for r in j['refs']]
json.dump({'defaults': {'aspect': '2:3'}, 'jobs': jobs}, open(D + 'jobs-r6-edits.json', 'w'), indent=1)
print(len(jobs), 'jobs')
