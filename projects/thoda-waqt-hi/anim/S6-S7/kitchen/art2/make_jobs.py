import json, re, sys
K = 'projects/thoda-waqt-hi/anim/S6-S7/kitchen/'
B = 'projects/thoda-waqt-hi/board/frames/'
pb = open('PHYSICS-BLOCK.md').read()
block = pb[pb.index('## The set'):pb.index('## Self-check')].strip()
STYLE = ("Portrait 9:16 vertical frame, ONE single picture, no text, no panels, no borders. Same anime style as image 1: "
 "clean outlines, flat cel colour, one or two shade tones, warm evening pendant light, dusk-blue window. "
 "CONTINUITY MASTER = image 1 (an approved frame of this scene): copy exactly the same two people (faces, hair, "
 "his denim jacket over navy t-shirt with yellow collar and cuffs, black shorts, bare feet; her sage-green saree with "
 "yellow border, mustard blouse, side braid over her shoulder, small red bindi, gold bangles on both wrists), the same "
 "kitchen, granite counter, wooden cabinets, gas stove, black kadhai of yellow potatoes, steel saucepan, steel ladle, "
 "shelves, window, light. Image 2 is another approved frame of the same scene. Image 3 is her approved character "
 "sheet, image 4 his: use them only for the faces and outfits. Both are adults: she is his mother, about 40, a clear "
 "adult woman; he is about 19. ")
def P(shot):
    return STYLE + shot + "\n\nPHYSICS BLOCK (every rule must be true):\n" + block
p6 = P("SHOT (P6, wide hold): EXACTLY the same camera, lens, framing and room as image 1: eye level, square to the back "
 "wall, the whole kitchen visible, both people small (each about half the frame tall), floor in the bottom quarter. "
 "He sits ON the granite counter top just left of the stove, exactly where he sits in image 1, body turned slightly "
 "toward picture-right, legs hanging down in front of the cabinet doors, bare feet in the air. BOTH his hands rest "
 "relaxed on his own knees, palms down, five fingers each (in this frame this replaces rule 4). He looks down toward "
 "her with a warm soft smile, eyes OPEN. "
 "She has stepped close to him: she stands on the floor in front of the counter right beside his LEFT knee "
 "(picture-right of him), between him and the stove, her body turned 3/4 toward him. Her whole upper body leans a "
 "little toward him so that the side of her head (cheek and temple) rests on his LEFT shoulder, her neck straight in "
 "line with her spine, head not bent sideways. Her RIGHT hand (the one nearer him) lies flat and relaxed on top of "
 "his LEFT forearm, wrist straight, fingers along his arm, five fingers. Her LEFT hand lies flat, palm down, on the "
 "granite counter top beside her, in front of the stove, fully on top of the surface. She smiles happily, eyes OPEN "
 "and bright, looking forward (not closed, not crescents). "
 "The stove stays on the counter beside him as in image 1, the kadhai on the near burner with soft steam, the ladle "
 "lying in the kadhai with its handle resting on the rim (nobody holds it now), the steel saucepan on the far burner. "
 "Calm, warm, tender moment.")
jobs = []
for v in ['a','b']:
    jobs.append({"id": f"P6-t1{v}", "out": K+f"art2/P6-t1{v}.png", "prompt": p6,
                 "refs": [K+'frames/P3.png', K+'frames/P1.png', B+'S0-mother-evening.png', B+'S0-lead-jacket.png']})
json.dump({"defaults": {"aspect": "9:16"}, "jobs": jobs}, open('art2/jobs-p6-t1.json','w'), indent=1)
print(p6[:300]); print(len(p6))
