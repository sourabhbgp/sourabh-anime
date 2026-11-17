import json
K = 'projects/thoda-waqt-hi/anim/S6-S7/kitchen/'
B = 'projects/thoda-waqt-hi/board/frames/'
pb = open('PHYSICS-BLOCK.md').read()
block = pb[pb.index('## The set'):pb.index('## Self-check')].strip()
def head(i2):
    return ("Portrait 9:16 vertical frame, ONE single picture, no text, no panels, no borders. "
 "IMAGE 1 is the exact composition: a closer view (an enlarged crop) of an approved wide frame of this scene. Redraw "
 "image 1 as a crisp, sharp, full-detail frame: KEEP its camera, framing, crop edges, the size of the people and of "
 "every object, and where everything sits; nothing in the set gets smaller and no extra room appears. The kitchen "
 "objects stay at the same big size relative to the people and are cut by the frame edges exactly as in image 1. "
 f"Image 2 is {i2} (continuity master: same faces, hair, clothes, saree drape, bangles, set, light, stove, kadhai, "
 "saucepan, ladle). Image 3 is her approved character sheet, image 4 his: use them for crisp faces and outfits. "
 "Same anime style: clean outlines, flat cel colour, one or two shade tones, warm evening pendant light. Both adults: "
 "she is his mother, about 40, a clear adult woman; he is about 19. ")
TAIL = "\n\nPHYSICS BLOCK (every rule must be true):\n" + block
p5 = head("the approved wide frame this view is cropped from") + (
 "SHOT (P5, closer view of the same moment as the wide): he sits ON the granite counter top, legs hanging down; both "
 "his hands rest relaxed on his own knees, palms down, five fingers each, thumbs on the inner side of each knee (in "
 "this frame this replaces rule 4). He looks down at her with a warm soft smile, eyes OPEN. She stands on the floor "
 "in front of the counter right beside his LEFT knee, her upper body leaning a little toward him; the side of her "
 "head (cheek and temple) rests on his LEFT shoulder, neck straight in line with her spine, no sharp sideways bend. "
 "Her RIGHT hand lies flat and relaxed on top of his LEFT forearm, wrist straight, fingers along his arm, five "
 "fingers, gold bangles. Her LEFT hand lies flat, palm down, on the granite counter top beside her, fully on top of "
 "the surface, gold bangles. She smiles happily, mouth a little open, eyes OPEN and bright (not closed, not "
 "crescents). The kadhai of potatoes on the stove is cut by the right frame edge, as big as in image 1, soft steam; "
 "the ladle lies in the kadhai (nobody holds it now). Faces about 40-50% of the frame width together.") + TAIL
p4 = head("the approved wide frame this view is cropped from (the moment just before)") + (
 "SHOT (P4, closer two-shot, a beat after image 2): both LAUGH openly at each other: mouths wide open, eyes OPEN and "
 "bright with visible irises (not closed, not crescents), heads UPRIGHT (not tilted), faces turned 3/4 toward each "
 "other. He sits ON the granite counter top just left of the stove, legs hanging down; the potato is eaten: his RIGHT "
 "hand now rests relaxed on his right knee, palm down, five fingers; his LEFT hand lies flat on the counter top "
 "beside his thigh. She stands on the floor in front of the counter on the stove's right, exactly where she is in "
 "image 1; she keeps stirring: her RIGHT hand holds the steel ladle by its handle, fingers wrapped round it, the "
 "ladle's bowl IN the kadhai among the potatoes; her LEFT hand lies flat, palm down, on the granite counter top in "
 "front of her, fully on top of the surface (never on the cabinet doors or drawers). One stove with the black kadhai "
 "on the near burner (soft steam) and the steel saucepan on the far burner, the same size as in image 1.") + TAIL
refs_ch = [B+'S0-mother-evening.png', B+'S0-lead-jacket.png']
jobs = []
for v in 'ab':
    jobs.append({"id": f"P5-t1{v}", "out": K+f"art2/P5-t1{v}.png", "prompt": p5,
                 "refs": [K+'art2/P5-crop-ref.png', K+'frames/P6.png'] + refs_ch})
    jobs.append({"id": f"P4-t1{v}", "out": K+f"art2/P4-t1{v}.png", "prompt": p4,
                 "refs": [K+'art2/P4-crop-ref.png', K+'frames/P3.png'] + refs_ch})
json.dump({"defaults": {"aspect": "9:16"}, "jobs": jobs}, open('art2/jobs-p45-t1.json','w'), indent=1)
