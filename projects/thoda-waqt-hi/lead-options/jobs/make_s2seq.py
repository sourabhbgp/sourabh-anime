# Writes the Scene 2 sequence jobs (A = director's plan, B = alternative take), one file per section.
import json, sys
P = 'projects/thoda-waqt-hi'
B = f'{P}/lead-options'
R = {
 'room': f'{P}/board/frames/S0-bedroom.png',
 'view': f'{P}/board/frames/S0-bedroom-view.png',
 'him': f'{P}/board/frames/S0-lead-morning.png',
 'her': f'{P}/board/frames/S0-mother.png',
 'face': 'brand/characters/lead/master-face.png',
 'match': f'{P}/board/frames/S1-08c.png',
 'q1a': f'{B}/frames/S2SEQ-Q1A.png',
}
def refs_text(keys):
    words = {
     'room': "the approved MASTER of his bedroom (the map: bed, window, door, every object stays where it is)",
     'view': "the approved scene view of the same room from the foot of the bed (camera A)",
     'him': "his approved character sheet for this morning (damp clothes, hair, bare feet, build)",
     'her': "his mother's approved character sheet (copy her face, build, braid and saree exactly)",
     'face': "THE face of the young man (phase 2 master; his eyes are never shown in this scene)",
     'match': "the LAST frame of the previous scene: his bowed head in the rain at night (the match: same head size, angle and position, now in his room in the morning)",
     'q1a': "the approved-style close of him from earlier in this scene (panel 1 of that image is the close on his bowed head: same head, same framing)",
    }
    return ' '.join(f"Image {i+1} is {words[k]}." for i, k in enumerate(keys))

COMMON = (
 "STYLE: rich illustrated anime like the approved sheets and room: fine black ink outlines, flat cel colour with soft painted shading, natural colours, characters drawn exactly like their sheets and lit by the scene light; nothing photo-real; no text, no numbers, no panel labels anywhere. "
 "PLACE AND LIGHT: his tidy middle-class bedroom exactly as the master: about 6 in the morning, light rain outside, cool soft grey-blue daylight from the window on picture LEFT, no lamp or tube light on; the only warm light is the faint kitchen glow down the corridor through the open door. The door is hinged on its RIGHT jamb, opens INTO the room and stands open at the same angle in every panel. The bed is NOT slept in: sheet tucked, pillow and folded quilt at the far end; a slightly darker damp patch on the sheet where he sits. No rain drawn in the room or on people. "
 "SIDES never change: he is on the LEFT of every panel, she on the RIGHT; she looks toward picture LEFT at him; he never looks at her. "
 "HIM: the young man of the sheet, about 20, adult, average build, never childlike: the navy oversized ringer tee is DAMP, not soaked: darker wet patches on both shoulders, the upper back and the sleeves, mustard collar and cuffs a shade dark, cloth creased; damp black shorts; bare feet; skin DRY (no drips, no beads, no shine); hair half dried and dishevelled, the fringe hanging over BOTH eyes: his eyes are NEVER visible in any panel. He is strong: he never jolts, never turns to her for help, never wails; he holds it in with his jaw. "
 "HER: his mother exactly as her sheet: about 40 to 45, a clear warm adult, round soft face, realistic eye size, dusty rose cotton saree with a thin maroon border, maroon blouse, pallu over her LEFT shoulder, one loose braid, small red bindi and sindoor, bare feet. She is shorter than him (157 cm against 173 cm). Worry and pain for him: inner ends of the brows up and together, never a frown, never stern, never a smile. Body turns with the head: no twisted necks. "
 "STILLNESS: nobody is startled; movements are small and slow. Tears ONLY where a panel says so; every other face: eyes dry, no tears, no wet streaks or shine on the cheeks. ")

def seq(n, section):
    return (f"A STORYBOARD SEQUENCE for one short section of a film scene: {n} tall portrait (9:16) panels side by side in ONE row, read left to right, thin white gutters, each panel a finished colour frame. THE SECTION: {section} ")

S = {}
# ---------------- Q1 ----------------
Q1_SEC = "Scene 2, 0:00 to 0:10. The morning after the rain: he has sat on the foot of his bed all night. His mother comes to his door and asks softly \"Raat bhar soya nahi?\" (didn't you sleep all night?). He does not answer. She understands and does not ask again."
S['Q1A'] = dict(refs=['room','view','him','her','match'], note="A: the director's plan (match close, wide build plate, wide with her in the door, her waist-up from his seat height, she understands)",
 panels=5, text=Q1_SEC + " "
 "PANEL 1 (the match close, camera from his front right, slightly above, looking down about 10 degrees): his bowed head and shoulders big, head bowed about 50 degrees and turned about 25 degrees toward picture RIGHT, the head centre a little left of centre and a third down, the same size and angle as the head in the last image; crown and the hanging fringe, no eyes, nose tip, closed slack lips with corners a little down and the chin visible under the fringe; both shoulders, lower on the right; arms going down out of frame. Behind him, soft: the flat unslept bed and the pale wall; at the far right edge the dark edge of the open door frame. The cool window light rims the top of his hair and his shoulder on picture LEFT. "
 "PANEL 2 (camera A wide, the same line further back, lens about 1.25 m up, looking down about 10 degrees, as in the scene view image): he sits on the FOOT EDGE of the bed on the window side, small, left of centre and low (head about a third across, two fifths down), leaning forward, forearms on thighs, fingers interlaced tight between his knees, head bowed; an EMPTY place on the bed edge to his right side of the picture, wide enough for a person; behind him the flat bed running away; upper right in depth the OPEN DOOR, EMPTY, the dim corridor with a faint warm glow. "
 "PANEL 3: EXACTLY panel 2 (same camera, he unchanged) with ONLY his mother added, standing just inside the door frame, small and far (seen from about the knees up above the bed's far corner), body and head turned toward him (picture left and down), her right hand resting on the door frame, her left hand holding the pallu edge at her waist; she has just stopped. "
 "PANEL 4 (camera B, low near his seat, about 1 m up, tilted up a little, slightly long lens): his mother WAIST UP in the door frame, filling the upper right two thirds, her face about a third of the panel width, body and head turned toward picture LEFT and down at him; her right hand on the door jamb, her left hand on the pallu at her waist; behind her the dim corridor and the warm glow edging her hair and shoulder; the door leaf at the right edge. BOTTOM LEFT corner, out of focus and dark, at most a fifth of the panel: the top of his bowed damp head and his shoulder. Her face: inner brow ends lifted and drawn together, eyes open looking down-left at him, lips parted on a small soft word. "
 "PANEL 5: EXACTLY panel 4, ONLY her eyes, brows and mouth change: her eyes have lowered to his locked hands (iris still fully visible), inner brows still up, lips CLOSED and softly pressed, one held breath; eyes glassy, no tear. She understands and will not ask again.")
S['Q1B'] = dict(refs=['room','view','him','her','match'], note="B: low straight-on wide with the door centred behind him (not from his front right); her face closer (head and shoulders over his shoulder) for the line; the held beat is her hand letting go of the door frame instead of a feature change",
 panels=5, text=Q1_SEC + " "
 "PANEL 1 (the match close, camera from his front right, slightly above, looking down about 10 degrees): his bowed head and shoulders big, head bowed about 50 degrees and turned about 25 degrees toward picture RIGHT, the same size and angle as the head in the last image; crown and the hanging fringe, no eyes, nose tip, closed slack lips, chin; behind him, soft, the flat unslept bed and the pale wall. Cool window light rims his hair on picture LEFT. "
 "PANEL 2 (a LOW, quiet wide from straight in front of the bed's foot, lens at about knee height, level, a little further back than a normal medium): he sits on the foot edge, a little LEFT of centre, whole figure from head to bare feet, leaning forward, fingers interlaced between his knees, head bowed; the empty place on the bed edge beside him on the right; the flat unslept bed runs straight back behind him; the OPEN DOOR is in the far wall just RIGHT of his head, EMPTY, the dim corridor with its faint warm glow framed behind him. Lots of quiet floor in front. "
 "PANEL 3: EXACTLY panel 2, ONLY his mother added, standing in the doorway behind him to the right, full figure small in the door frame, still, her right hand on the jamb, her left hand at her pallu, body and head turned toward him. Two people stacked in depth: he near and low, she far and high. "
 "PANEL 4 (closer on her, from behind his right shoulder at his seat height, looking up a little): her HEAD AND SHOULDERS in the doorway on the right, face about two fifths of the panel width, turned toward picture LEFT and down to him; on the LEFT third, big, dark and soft: the back of his bowed damp head and his shoulder with its wet patch. Her face: inner brow ends lifted and together, eyes on him, lips parted on a small soft word. "
 "PANEL 5 (insert, the door jamb at her shoulder height, same light): her right hand on the wooden door frame, two thin bangles at the wrist; the fingers have just loosened and the hand is sliding down off the frame; a soft sliver of her dusty rose sleeve and pallu at the edge. She has decided not to ask again.")
# ---------------- Q2 ----------------
Q2_SEC = "Scene 2, 0:10 to 0:15. She comes and sits beside him on the bed's foot, a hand's width away. Silence. Her hand leaves her lap toward his shoulder. For the first time his locked fingers let go of each other."
HANDS = "His two hands: fingers interlaced TIGHT (ten fingers, four of each hand alternating, thumbs pressed one on the other), knuckles pale, bare forearms (half sleeves). Her wrists: two thin gold bangles on each wrist."
S['Q2A'] = dict(refs=['room','him','her'], note="A: the director's plan (insert from his front right looking down into his lap; she fills the empty place on the right; her hand leaves the frame upward; his fingers let go)",
 panels=4, text=Q2_SEC + " " + HANDS + " "
 "ALL FOUR PANELS are ONE camera (insert from his front right, about 1 m up, looking DOWN about 40 degrees into his lap); the bed, the floor and his legs do not change. "
 "PANEL 1: his lap close: the crumpled hem of the damp tee at the top, his bare forearms coming down, his two hands big (about a third of the panel width) left of centre, hanging locked between his knees, damp black shorts, bare knees, pale floor tiles at the bottom. The RIGHT THIRD is the EMPTY place on the bed's foot edge: sheet edge, mattress side, the damp patch at his hip. "
 "PANEL 2: the same; his hands unchanged; his mother now SITS in the empty place: the right third is her lap and knees in the dusty rose saree with the thin maroon border, a hand's width of sheet between her knee and his, the sheet dipping under her; her two hands in her lap, the right hand holding the end of her pallu, the LEFT hand lying over it; fingers closed on the cloth. "
 "PANEL 3: the same; only her LEFT hand has gone: it has left her lap and gone up out of the top right of the panel (toward his shoulder; not in this picture); her right hand on the pallu end, a little tighter. His hands still locked. "
 "PANEL 4: the same; only HIS hands change: the lock gives way: the fingers slacken and slide half apart, the knuckles get their colour back, the thumbs come off each other, the hands sag a little lower between his knees, loose, fingertips still touching.")
S['Q2B'] = dict(refs=['room','him','her'], note="B: a level frontal two-lap shot at seat height (chests down, no faces) so we SEE her hand travel up and land on his shoulder before his fingers let go",
 panels=4, text=Q2_SEC + " " + HANDS + " "
 "ALL FOUR PANELS are ONE camera: LEVEL, straight in front of the bed's foot at their seat height, a little closer than a medium, framed from his CHIN down to the knees (no faces: the top edge cuts just under his chin and under her chin), so his torso, arms and hands are on the LEFT half and the place beside him on the RIGHT half; the bed's foot edge and the sheet behind; floor at the bottom. "
 "PANEL 1: he sits leaning forward, forearms on his thighs, hands locked tight between his knees; the RIGHT half is the EMPTY place on the bed edge beside him, the damp patch on the sheet at his hip. "
 "PANEL 2: the same; his mother now sits in the empty place on the right, a hand's width from him, her body turned a little toward him: her saree, her lap, both hands in her lap holding the end of her pallu, fingers closed on the cloth. His hands unchanged. "
 "PANEL 3: the same; her LEFT hand has left her lap and come to rest on the top of his near shoulder at the top-left of her side (palm down, fingers over the shoulder toward his neck, bangles at the wrist, her forearm across the gap between them). His hands still locked. "
 "PANEL 4: the same, her hand still on his shoulder; only HIS hands change: the fingers slacken and slide half apart, the thumbs come off each other, the hands sag a little lower between his knees, loose, fingertips still touching.")
# ---------------- Q3 ----------------
Q3_SEC = "Scene 2, 0:15 to 0:18. Her hand rests on his shoulder. He fights it with his jaw; it slips: one tear."
S['Q3A'] = dict(refs=['q1a','him','her','face','match'], note="A: the director's plan (the match close again, her hand on his shoulder; lips pressed, then lips apart and one tear)",
 panels=2, text=Q3_SEC + " "
 "BOTH PANELS are the same camera as panel 1 of image 1 (the match close: from his front right, slightly above, his bowed head and shoulders big, head bowed about 50 degrees, turned about 25 degrees toward picture right, fringe over both eyes, nose tip, mouth and chin visible; the unslept bed and pale wall soft behind; cool window light from picture LEFT); same head size and place. "
 "ADDED in both: his mother's LEFT hand resting on the top of his near shoulder (on picture RIGHT of his head), on the darker damp patch: palm down, four fingers over the top of the shoulder toward his neck, thumb on the front of the shoulder (camera side), back of the hand toward us, two thin gold bangles at the wrist; her forearm comes in from the right edge with a soft sliver of her dusty rose shoulder and pallu at the right edge. Only ONE hand of hers. "
 "PANEL 1: his lips pressed hard together, chin pushed up, the jaw muscle tight: he holds it in. Skin dry, no tears. "
 "PANEL 2: EXACTLY panel 1, only his mouth, chin and one tear change: lips a little apart, the lower lip unsteady, the chin crumpled; ONE thin wet line runs from under the fringe down beside his nose (one clear tear line with a small shine, nothing else wet). Mouth small, no teeth, no open cry. His jaw still tight: he is losing the fight, not giving it up.")
S['Q3B'] = dict(refs=['q1a','him','her','face'], note="B: much tighter: the lower half of his face (nose tip, mouth, chin, jaw) with her fingertips on his shoulder at the edge, so the fight in the jaw and the one tear fill the frame",
 panels=2, text=Q3_SEC + " "
 "BOTH PANELS: an EXTREME CLOSE from his front right, slightly above, on the LOWER half of his bowed face: the tips of the hanging damp fringe across the top edge (no eyes: the eyes are above the frame and hidden by hair), his nose tip, his mouth, chin and jaw line, the mustard collar at the bottom, his neck; at the lower RIGHT edge her LEFT hand resting on the top of his near shoulder, fingers over the shoulder toward his neck, two thin gold bangles at the wrist half in frame. Cool soft window light from picture LEFT, soft blurred room behind on the right. Same face as image 4 (his lower face), adult. "
 "PANEL 1: lips pressed hard together, chin pushed up and dimpled, the jaw muscle tight and visible under the skin: he holds it in. Skin dry, no tears. "
 "PANEL 2: EXACTLY panel 1, only his mouth, chin and one tear change: lips come a little apart, the lower lip unsteady, the chin crumpled; ONE thin tear line comes down from under the fringe beside his nose toward the corner of his mouth, with a small shine. No teeth, no open cry; the jaw still tight.")
# ---------------- Q4 ----------------
Q4_SEC = "Scene 2, 0:18 to 0:24. He stops fighting: slowly his head comes down onto her shoulder. She takes him in: one hand round his back, one on his hair; his hand holds her arm lightly. They stay like that. Her eyes, wet, look over his head; then they close and one tear runs. He is not better. He is held. No words, no smiles."
CONTACTS = ("Contacts at the end: her LEFT hand on the back of his head, fingers in his damp hair near the crown; her RIGHT arm round his back with the fingers spread on his FAR shoulder (visible on picture LEFT of him), bangles showing; his RIGHT hand holding her LEFT upper arm LIGHTLY on the maroon blouse sleeve, fingers closed on the cloth, not clutching. He folds DOWN so his head rests on her shoulder; she never stretches up; her head ends above his.")
Q4_PANELS = (
 "PANEL 1 (start): both seated upright on the bed's foot edge, a hand's width apart, he leaning forward with his head bowed, fringe over his eyes, hands loose between his knees, lips a little apart and the thin tear line beside his nose; she beside him, knees and body turned about 40 degrees toward him, her head a little higher than his bowed head, her LEFT hand on the top of his near shoulder, her right hand in her lap on the pallu, looking at his face: inner brows up and together, lips pressed, eyes glassy, no tear. "
 "PANEL 2 (breakdown): he gives way: shoulders fold in, his head tips toward her about a third of the way down, back rounding, his hands apart in his lap; she turns further to him: her LEFT hand slides up toward the back of his head, her RIGHT hand leaves her lap and goes round behind his back; her eyes on him. "
 "PANEL 3 (breakdown): his temple and forehead reach her right shoulder, his long back bent, face turned into her shoulder so we see hair, ear, cheek and jaw only; her LEFT hand arriving on the back of his head; the fingers of her RIGHT hand show over his far shoulder; his RIGHT hand lifting toward her left upper arm; her chin just above his hair, her eyes open over his head. "
 "PANEL 4 (settled, held): his head rests on her shoulder, face hidden in it; all three contacts in place; she sits straight and takes his weight, her CHEEK resting on his hair; her face toward the camera side: inner brows up and together, eyes OPEN looking past his head into the room, the lower lids wet and full with a glossy line, NO tear fallen; lips pressed, chin firm: strong for him. "
 "PANEL 5: EXACTLY panel 4, ONLY her eyes and one tear change: her eyes have closed gently (curved lash line, not squeezed) and ONE tear runs from the outer corner of the eye nearer the camera; mouth closed, corners a little down. ")
S['Q4A'] = dict(refs=['room','him','her','face','q1a'], note="A: the director's plan (level frontal two-shot from straight in front of the bed's foot at chest height, mid-thigh up, one take for the lean)",
 panels=5, text=Q4_SEC + " " + CONTACTS + " "
 "ALL FIVE PANELS are ONE camera, ONE take: a MEDIUM TWO-SHOT from STRAIGHT IN FRONT of the bed's foot, LEVEL at their chest height, normal lens, both from mid-thigh up: he on the LEFT, she on the RIGHT, the unslept bed running straight back between and behind them to the pillow and folded quilt at the far wall; at the LEFT edge further back the window wall with rain drops on the glass and grey light (on his side); at the RIGHT edge a sliver of the open door with the faint warm corridor glow (on her side). The room and the framing do not move between panels; only the two bodies. " + Q4_PANELS)
S['Q4B'] = dict(refs=['room','him','her','face','q1a'], note="B: three-quarter from his front right at chest height, he nearer camera, she just behind on the right so her face is almost frontal over his head; the hold reads bigger (her face about a third of the frame at the end)",
 panels=5, text=Q4_SEC + " " + CONTACTS + " "
 "ALL FIVE PANELS are ONE camera, ONE take: a CLOSER two-shot from his FRONT RIGHT (three-quarter), LEVEL at their chest height, both from the waist up: he nearer the camera on the LEFT, she seated just beside and a little behind him on the RIGHT, turned toward him, so her face is seen almost FRONTAL over his shoulder and, at the end, over his head (her face about a third of the panel width in panels 4 and 5). Behind them, soft: the unslept bed and the pale wall, the open door with its faint warm glow far right behind her; the cool window light from picture LEFT on both. The room and the framing do not move between panels; only the two bodies. " + Q4_PANELS)

def job(key):
    s = S[key]
    prompt = (refs_text(s['refs']) + " " + seq(s['panels'], s['text']) + " " + COMMON)
    return {"id": f"S2SEQ-{key}", "prompt": prompt, "out": f"{B}/frames/S2SEQ-{key}.png", "note": s['note'],
            "refs": [R[k] for k in s['refs']]}

for q in sys.argv[1:]:
    d = {"defaults": {"aspect": "16:9", "board": B}, "jobs": [job(q + 'A'), job(q + 'B')]}
    json.dump(d, open(f"{B}/jobs/jobs-s2seq-{q}.json", "w"), indent=1, ensure_ascii=False)
    print('wrote', q, [len(j['prompt']) for j in d['jobs']])
