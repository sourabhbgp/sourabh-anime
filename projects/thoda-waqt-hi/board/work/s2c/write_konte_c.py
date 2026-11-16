# Replace plan-A Scene 2 cuts in board/konte.json with variation C (approved sequences S2SEQ-Q1C..Q4C).
import json
K='projects/thoda-waqt-hi/board/konte.json'
k=json.load(open(K))
HIM=("HIM as on S0-lead-morning + the phase 2 face (master-face.png): about 20, adult, about 8 heads tall, average build, head the right size for the body; navy oversized ringer tee DAMP (darker wet patches on the shoulders and sleeves, mustard collar and cuffs), damp black shorts, bare feet, skin dry; damp half-dried hair lying flat-ish in clumps, strands over the forehead and eyes. Gold eye = his RIGHT eye = picture LEFT; brown on picture right; never mirrored. Holds it in: mouth closed, restrained (Q1C's face is the upper limit). His eyes may be filled with tears, but NO tear on his cheek anywhere.")
HER=("MOTHER as on S0-mother (film 02 Mummy at 40 to 45): round soft face, realistic eye size, dusty rose cotton saree with a thin maroon border, maroon blouse, pallu over her LEFT shoulder, one loose braid, small red bindi and sindoor, two thin gold bangles on each wrist, bare feet. She never cries: no tears, no wet eyes; soft, sad, calm, strong for him.")
POS=("Positions (S2-SECTIONS, 'Positions in C'): he sits on the bed's LONG side nearest the door, near the pillow end, facing the door, and never moves from that spot; she sits right beside him on that edge on HIS LEFT (screen RIGHT in the front camera), a hand's width away.")
ROOM=("Room: S0-bedroom (the map), about 6 am, light rain, cool soft grey-blue daylight from the window, no lamp on; warm kitchen glow only through the open door. Style: Scene 1's frames (rich illustrated anime, ink outline, natural colours). No text.")
cuts=[
 {"id":"S2-11","scene":"Scene 2","secs":4.4,"shot":"Q1C panels 1-3, camera behind him: the shut door, the door half open with Mother, his head lifts",
  "camera":"From the open floor behind and to the side of him, a little above: he three-quarter from behind on the LEFT, on the bed's door-side edge, the door in the RIGHT half in front of him. Slow pull back.",
  "action":"He sits facing his shut door. It opens half way; Mother peeks in, in front of him: \"Raat bhar soya nahi?\" No answer. He lifts his head a little (no neck turn).",
  "dialogue":["MOTHER (softly, from the door): Raat bhar soya nahi?"],"sound":"Rain; bare steps and bangles stop outside; the latch, the hinge; her line; silence.",
  "panels":[
   {"img":"frames/S2-11a.png","note":"PLATE (b and c are edits). Cell: lead-options S2SEQ-Q1C panel 1. The wide: he on the LEFT in three-quarter back view, leaning forward, forearms on his thighs, fingers interlaced between his knees, head bowed; the DOOR in the right half SHUT (panelled leaf flat, steel lever on its LEFT side, hinges on the RIGHT jamb); no warm light anywhere. Unslept bed behind him on the left with the window wall; hooks with the dark bag, two framed prints; study table edge in the foreground. "+HIM+" "+POS+" "+ROOM},
   {"img":"frames/S2-11b.png","note":"EDIT of S2-11a: only the door and Mother. The door HALF open (about 45 degrees, swung into the room on its RIGHT jamb), the warm corridor wedge in the gap; Mother on the threshold peeking round the door's edge, IN FRONT of him, body and head toward him, right hand on the left jamb, left hand on the door's edge. She has not come in. "+HER},
   {"img":"frames/S2-11c.png","note":"EDIT of S2-11b: only his head: lifted a little toward her (no neck turn, shoulders unchanged), damp hair still over his face."},
  ]},
 {"id":"S2-12","scene":"Scene 2","secs":4.6,"shot":"Q1C panels 4-5: extreme close-up on his eyes, then a slow zoom out to his face",
  "camera":"Camera E: in front of him, beside the door, at his eye height; the window wall soft behind him. Starts on the eye close-up (a sharp crop), slow zoom out to the face.",
  "action":"Through his damp hair, his eyes: full of tears that do not fall. He holds it in.",
  "dialogue":[],"sound":"Rain; one held breath.",
  "panels":[
   {"img":"frames/S2-12a.png","note":"The zoom-out's START: a sharp redrawn crop of S2-12b framed like Scene 1's eye close-up (lead-options SEQ1-P3, middle panels): both eyes across the frame width, the damp fringe falling across from the top, framed from the hair to about mid-nose; no mouth, no chin. Eyes full, a glistening line of water on the lower lids, rims a little red, no tear on the skin. Cool morning light. Cell: S2SEQ-Q1C panel 4. "+HIM},
   {"img":"frames/S2-12b.png","note":"PLATE (12a is its crop). Cell: S2SEQ-Q1C panel 5. Medium close of his head and shoulders, face almost frontal, turned a little toward picture RIGHT (the door, his mother), head lifted a little and level; damp strands over his face, both eyes clear through them; the window with grille and rain drops and the pale leaf-print curtain soft behind him. Face: inner brows slightly up, eyes glassy and full, rims a little red, mouth closed and gently pressed, chin relaxed, no puffy cheeks, no red nose, no tear on the cheek. "+HIM},
  ]},
 {"id":"S2-13","scene":"Scene 2","secs":3.1,"shot":"Q2C panels 1-2: Mother at the half-open door, then the door fully open",
  "camera":"Camera B: from where he sits, at his eye height, slightly long lens; a clean single of her. Slow push.",
  "action":"She meets his eyes. She does not ask again. She pushes the door fully open.",
  "dialogue":[],"sound":"Rain; the hinge; one bangle click; her first bare step.",
  "panels":[
   {"img":"frames/S2-13a.png","note":"PLATE (b is an edit). Cell: S2SEQ-Q2C panel 1. Mother WAIST UP on the threshold in the gap of the half-open door: left jamb on the left with her RIGHT hand flat on it, the door leaf on the RIGHT (hinged on the right jamb, about 45 degrees open, steel lever on its free edge) with her LEFT hand holding its edge; body and head toward picture LEFT and a little down, at him; the faint warm corridor light behind her. Face: inner brows a little up and together, eyes open and DRY, steady on him, lips softly closed. "+HER+" "+ROOM},
   {"img":"frames/S2-13b.png","note":"EDIT of S2-13a: only the door and her left arm: the door FULLY open (a narrow strip at the far right edge), the whole doorway open behind her, more warm light along her hair; her left arm coming down, hand relaxed. Her face, head, braid, right hand and saree unchanged."},
  ]},
 {"id":"S2-14","scene":"Scene 2","secs":5.2,"shot":"Q2C panels 3-5: the front two-shot: she sits beside him; her hand goes to his shoulder; his fingers let go",
  "camera":"Front two-shot: in front of them on the open floor, level at chest height, both from the knees up; the window wall and the bed behind them, the open door at the right edge. Slow push.",
  "action":"She has sat right beside him. Silence. Her right hand rises to his left shoulder; his locked fingers let go.",
  "dialogue":[],"sound":"Rain; the bed creaks as she sits; two seconds of nothing; one bangle.",
  "panels":[
   {"img":"frames/S2-14a.png","note":"PLATE (b and c are edits). Cell: S2SEQ-Q2C panel 3. Both seated on the bed's door-side edge: HE on the LEFT (leaning forward a little, forearms on his thighs, fingers interlaced tight between his knees, head lifted a little, damp hair over his face, eyes full through it), SHE on the RIGHT right beside him, a hand's width away, body turned toward him, both hands in her lap on the end of her pallu, looking at him. Behind them the flat unslept bed and the window wall (grille window, leaf-print curtain), the framed prints, the hooks with the dark bag; the open door with the faint warm glow at the right edge. "+HIM+" "+HER+" "+POS+" "+ROOM},
   {"img":"frames/S2-14b.png","note":"EDIT of S2-14a: only her RIGHT hand: it has left her lap and is rising toward his left shoulder, in the air between them."},
   {"img":"frames/S2-14c.png","note":"EDIT of S2-14b: her RIGHT hand resting on the top of his LEFT shoulder (palm down, fingers toward his neck, bangles at the wrist); and his hands let go: loose and apart on his thighs, a gap between them, making no shape."},
  ]},
 {"id":"S2-15","scene":"Scene 2","secs":2.8,"shot":"Q3C: closer two-shot: her hand on his shoulder; he fights it",
  "camera":"In front of them, closer: both from the waist up, he LEFT, she RIGHT; the window wall behind. Slow push.",
  "action":"Her hand rests on his shoulder. He fights it with his jaw. Nothing falls.",
  "dialogue":[],"sound":"Rain; his breath held, one swallow.",
  "panels":[
   {"img":"frames/S2-15a.png","note":"PLATE (b is an edit). Cell: S2SEQ-Q3C panel 1. Waist-up two-shot: HE on the LEFT, sitting upright-ish, head lifted a little, damp hair over his forehead and eyes, eyes glassy and full; mouth closed and pressed, jaw set; his hands loose apart on his thighs. SHE on the RIGHT, her RIGHT hand on his LEFT shoulder, her left hand in her lap, looking at him, dry-eyed, soft and calm. His head the same size as hers or slightly larger, narrower than his shoulders. Behind: the flat bed, the window with grille and rain drops, the leaf-print curtain, the framed prints, the bag on the hooks, the open door with warm glow on the right. "+HIM+" "+HER+" "+POS+" "+ROOM},
   {"img":"frames/S2-15b.png","note":"EDIT of S2-15a: only his eyes, brows, mouth and jaw: the water in his eyes fuller (a brighter standing line on the lower lids, nothing falls), inner brows a touch higher, lips pressed harder, the jaw muscle showing, one swallow: he is losing the fight, not giving it up. No tear on the cheek."},
  ]},
 {"id":"S2-16","scene":"Scene 2","secs":6.0,"shot":"Q4C: the front two-shot, one take: he folds onto her shoulder, she holds him",
  "camera":"Front two-shot as S2-14, a little closer (both from mid-thigh up), level at chest height. One slow push. One take, no cut.",
  "action":"He stops fighting: his head comes down onto her shoulder. She takes him in. They stay. He is not better. He is held.",
  "dialogue":[],"sound":"Rain; cloth as he folds; her breath; nothing else.",
  "panels":[
   {"img":"frames/S2-16a.png","note":"START KEY (b to e are edits of it, same camera and room). Cell: S2SEQ-Q4C panel 1. Both upright on the bed's door-side edge, he LEFT leaning forward a little, head lifted a little, damp hair over his face, eyes full, hands loose on his thighs; she RIGHT beside him, her RIGHT hand on his left shoulder, her left hand in her lap, looking at him, dry-eyed. "+HIM+" "+HER+" "+POS+" "+ROOM},
   {"img":"frames/S2-16b.png","note":"BREAKDOWN. Cell: S2SEQ-Q4C panel 2. He gives way: shoulders fold in, his head tips toward her about a third of the way; her RIGHT hand slides round behind his back to his far shoulder; her LEFT hand rises toward his head."},
   {"img":"frames/S2-16c.png","note":"BREAKDOWN. Cell: S2SEQ-Q4C panel 3. His temple reaches her RIGHT shoulder, face turning into it (hair, ear, cheek, jaw only); her LEFT hand on the back of his head; her right hand's fingers on his far shoulder; his LEFT hand lies lightly on the end of her pallu in her lap (no hug, no arm round her)."},
   {"img":"frames/S2-16d.png","note":"END KEY, settled. Cell: S2SEQ-Q4C panel 4. His head rests on her shoulder, face hidden in it; her right arm round his back, fingers on his far shoulder; her left hand on his damp hair; his left hand lightly on her pallu in her lap. She sits straight, her cheek lightly on his hair, eyes OPEN, clear and dry, looking past his head; lips softly closed: strong for him."},
   {"img":"frames/S2-16e.png","note":"EDIT of S2-16d: only her eyes: closed gently (soft curved lash line). No tear. Nothing else changes."},
  ]},
]
old={'S2-01','S2-01w','S2-02','S2-03','S2-04','S2-05'}
idx=[i for i,c in enumerate(k['cuts']) if c['id'] in old]
first=idx[0]
k['cuts']=[c for c in k['cuts'] if c['id'] not in old]
k['cuts'][first:first]=cuts
json.dump(k,open(K,'w'),indent=1,ensure_ascii=False)
print('replaced',sorted(old),'with',[c['id'] for c in cuts],'at',first)
