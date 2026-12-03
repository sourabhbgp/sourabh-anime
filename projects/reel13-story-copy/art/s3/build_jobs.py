"""Writes the Scene 3 Codex job files (art/s3/jobs-copy-s3-*.json). Run from anywhere."""
import json, os
H = os.path.dirname(os.path.abspath(__file__))
P = "projects/reel13-story-copy"
R = lambda t: f"{P}/ref/copy/c{t}.png"
F = lambda n: f"{P}/board/frames/{n}.png"

COPY = ("The FIRST image is the REFERENCE FRAME to copy: copy its camera angle, shot size, composition, staging, body poses, "
 "hand positions, expressions, eye-lines and lighting mood as exactly as possible. Redraw it as a VERTICAL 9:16 frame (extend "
 "the scene above and below; keep the subjects in the same arrangement and relative size), in OUR anime style (clean ink "
 "outlines, flat cel colour with one or two shade tones, the same style as the attached character sheets) with OUR characters, "
 "props and place from the other attached images. Ignore any text, subtitle or watermark in the reference. ")
WORLD = ("Indian version, a POOR home. Night: a small poor Indian kitchen lit only by ONE bare warm yellow bulb hanging on a wire, "
 "dark corners, cold blue rainy light at the rusty barred window; rough damp stained plaster walls, a worn cement counter, the old "
 "rusty two-burner steel gas stove with an old iron tawa, dented steel tins on a wooden shelf, a faded floral cloth curtain under "
 "the counter. Poor, matte, worn: nothing shiny, new or polished. ")
MAA = ("Maa (the attached Maa sheet): about 35 to 40, pink cotton saree with a darker maroon border, maroon blouse, one long black "
 "plait with a few loose wavy strands and a few grey strands, red sindoor in the parting, small red bindi, green and red glass "
 "bangles, a small brown burn mark on the inside of her RIGHT wrist. She is going blind: her eyes are CLOUDY, MILKY grey-white "
 "(pale irises, no clear pupils), but fully drawn with lids, lashes and iris shapes, never erased or blank; her eyes never meet the "
 "boy's eyes, she looks a little past him. ")
BOY = ("Our boy (the attached boy sheet): 11, messy spiky black hair that never covers his eyes, his RIGHT eye GOLD (on the picture "
 "LEFT when he faces us), his left eye brown, worn off-white hand-me-down school shirt with a darned patch on the pocket, faded "
 "navy shorts, his worn faded navy school backpack on both shoulders, dry hair and clothes. He holds back tears; no smile. ")
TIFFIN = ("The tiffin: our old dull dented steel dabba wrapped in the faded red-and-white checked gamchha, tied in one knot on top "
 "with two short ears, exactly like the FIRST cell of the tiffins sheet; matte, not shiny. ")
END = "No text, no watermark, no subtitles."

def job(id_, refs, prompt, note):
    return {"id": id_, "prompt": prompt, "refs": refs, "aspect": "9:16", "out": F(id_), "note": note}

batch1 = [
 job("S3-01a", [R("55.0"), F("S0-maa"), F("S0-kitchen-wide"), F("S0-kitchen-stove"), F("S0-kitchen-tools")],
  COPY + WORLD + MAA + "Shot: a dark WIDE of our kitchen (same walls, bulb, window, shelf, stove and counter as the attached kitchen "
  "sheets), seen as in the reference: an old weathered wooden plank door, CLOSED, in the dark wall on the picture LEFT in the "
  "background; the cement counter with the two-burner stove along the picture RIGHT. Maa stands alone at the stove in profile facing "
  "picture RIGHT, a little bent toward it, her right hand on the stove's bare black knob; the gas flame is turned HIGH: a big ring of "
  "blue flame licking up around the iron tawa, a paratha on the tawa going dark, a thin wisp of smoke. Her cloudy eyes are NOT on the "
  "tawa: she looks down and ahead at nothing, face blank and tired. The bulb hangs above her. Dark foreground shapes (a sack, a "
  "basket) soft at the bottom left. Maa is small: her whole body takes at most about a third of the frame height, the room around her. "
  "Eyes dry. " + END,
  "Dark kitchen, one bulb: Maa at the stove, flame high, hand on the knob, eyes not on the pan (ref 0:55)"),
 job("S3-02a", [R("62.0"), F("S0-maa"), F("S0-boy"), F("S0-tiffins"), F("S0-kitchen-counter")],
  COPY + WORLD + MAA + BOY + TIFFIN + "Shot: OVER THE BOY'S SHOULDER. The back of his head (spiky black hair), his right ear and "
  "shoulder with the backpack strap fill the picture LEFT foreground, soft and dark; we do not see his face. Maa on the picture RIGHT, "
  "a step away behind the end of the counter, turned toward him, face lit warm by the bulb that hangs between them above the stove. "
  "With BOTH hands she holds out the tied tiffin toward him at waist height, one hand under it and one at its side, palms up. Her face: a soft "
  "small loving smile, lips slightly parted (talking), brows a little up, her cloudy eyes aimed a little past his face (toward his "
  "shoulder), not meeting his. The stove with the iron tawa behind her, dark kitchen around. Eyes dry. " + END,
  "Over his shoulder: she turns, smiles, holds out the tiffin tied in the red checked gamchha (ref 0:62)"),
 job("S3-03a", [R("64.0"), F("S0-maa"), F("S0-kitchen-wide")],
  COPY + WORLD + MAA + "Shot: CLOSE on Maa alone (no one else, nothing in the foreground), the same size and angle as the "
  "reference: her head and shoulders big in frame, the camera a little below her face looking up; the bare warm bulb glowing on "
  "the picture RIGHT beside her head, the dark kitchen soft behind. Her head tilted a little to her right, her CLOUDY milky eyes "
  "turned up and to the side, unfocused, clearly not looking at anyone; brows pulled UP at the inner ends, a pained sorry face; her "
  "mouth a small open 'o', talking. Her lower lids wet and welling (a thin wet shine), but no tear falls. Both her hands together at "
  "the bottom edge of the frame near her chest, fingers twisting the end of her pink saree pallu. " + END,
  "Close on Maa: cloudy white eyes, she talks: 'Maaf karna beta' (ref 1:04)"),
 job("S3-04a", [R("74.0"), F("S0-boy"), F("S0-maa"), F("S0-kitchen-wide")],
  COPY + WORLD + BOY + "Shot: CLOSE on our boy, the same size and angle as the reference: his head and shoulders big in frame on "
  "the picture LEFT and centre, backpack straps on his shoulders; on the picture RIGHT edge the soft dark out-of-focus side of "
  "Maa's body in her pink saree (just a dark blurred shape, no face). He looks UP to the picture right at her face (his eyes on "
  "her, both irises fully visible, the gold one on the picture LEFT). Quiet face holding it in: brows a little up at the inner "
  "ends, mouth closed small and flat, the swallow before he speaks. His eyes glisten with a wet shine along the lower lids, but "
  "no tear falls. The warm bulb at the top right, the dark kitchen soft behind him. No smile. " + END,
  "Close on the boy looking up at her, swallowing (ref 1:14)"),
 job("S3-07a", [R("94.0"), F("S0-maa"), F("S0-kitchen-wide"), F("S0-kitchen-stove"), F("S0-kitchen-tools")],
  COPY + WORLD + MAA + "Shot: from the DARK DOORWAY looking into the kitchen (the same room and view as the attached kitchen wide "
  "sheet): the dark doorframe and the edge of the open old wooden door frame the picture on the LEFT and a dark wall edge on the "
  "RIGHT, black in the foreground. Inside, small and far: the bulb hanging on its wire, the shelf, the stove with the iron tawa, a "
  "little steam, and Maa standing alone beside the stove on the right, her body turned toward the doorway, her face turned toward "
  "where her son left; a small sad smile, her cloudy eyes looking toward the door but unfocused, not quite at it. Hands loose at her "
  "sides. She is small: her whole body at most about a third of the frame height. Nobody else. Eyes dry. " + END,
  "From the dark doorway: she stands alone at the stove, looking toward him (ref 1:34)"),
]
json.dump({"board": f"{P}/board", "jobs": batch1}, open(os.path.join(H, "jobs-copy-s3.json"), "w"), indent=1)

batch2 = [
 job("S3-05a", [R("84.0"), F("S0-boy"), F("S0-maa"), F("S0-tiffins"), F("S3-02a")],
  COPY + WORLD + MAA + BOY + TIFFIN + "Shot: our boy on the picture LEFT, seen from the front three-quarter, chest-up, the same size "
  "as the reference; Maa on the picture RIGHT in the foreground seen from BEHIND her left shoulder (her plait and the back of her "
  "head, the pink saree on her shoulder; her face turned away from us, bowed toward the tiffin). Between them at chest height the "
  "tied tiffin: he takes it with BOTH hands, his fingers under its sides; her two hands still on the far side of it, letting go. He "
  "looks UP at her face, gold eye on the picture LEFT, a quiet held-in face, brows a little up, mouth closed, no smile, eyes dry. The "
  "dark doorway with cold blue light behind him on the left, the warm bulb light on his face. The same kitchen and light as the "
  "fifth image (our previous shot). " + END,
  "He takes the tiffin with both hands (ref 1:24)"),
 job("S3-06a", [R("89.0"), F("S0-boy"), F("S0-maa"), F("S0-tiffins"), F("S3-02a")],
  COPY + WORLD + MAA + BOY + TIFFIN + "Shot: a two-shot, both seen from the side, the same size as the reference (the boy waist-up, "
  "Maa from the waist up). Our boy on the picture LEFT, in near profile facing picture RIGHT, looking UP at her face (so his near "
  "brown LEFT eye shows; his gold right eye is on the far side, hidden or just a sliver); he holds the tied tiffin against his "
  "chest with both hands; quiet face, mouth closed, no smile, eyes glistening, no tears falling. Maa on the picture RIGHT, a bit "
  "taller, bending her head down toward him, facing picture LEFT. Her RIGHT arm (the near arm, the small burn mark on the inside of "
  "the wrist visible) reaches across and her RIGHT palm rests gently on his LEFT cheek, fingers along his cheek to the ear, thumb "
  "near his cheekbone: she found it by touch. Her face: a soft loving smile, lips slightly parted (talking), brows up, her CLOUDY "
  "eyes half lowered, aimed a little above and past his face, not meeting his eyes. Her left arm down at her side. The bulb glows "
  "between their heads above, the stove and tawa behind them, the same kitchen and light as the fifth image (our previous shot). "
  + END,
  "She reaches out, finds his cheek by touch, holds it (ref 1:29)"),
]
json.dump({"board": f"{P}/board", "jobs": batch2}, open(os.path.join(H, "jobs-copy-s3-b.json"), "w"), indent=1)
print("ok")

KEEP = "No text, no watermark."
batch2 += [
 job("S3-03b", [F("S3-03a"), R("70.0")],
  "EDIT the FIRST image (our frame). Keep EVERYTHING exactly the same: the camera, her head position, size and tilt, hair, "
  "plait, face shape, nose, ears, bindi, sindoor, saree, both hands twisting the pallu, the burn mark, bangles, the bulb, the "
  "room, light and drawing style. Change ONLY her eyes, brows and mouth, to the expression of the SECOND image (the reference): "
  "her CLOUDY milky eyes now lowered DOWN and to the picture LEFT, heavy upper lids half closed over pale grey-white irises "
  "(the eyes still clearly visible, not closed, not blank), looking at nothing; brows pulled up at the inner ends, more sorry; "
  "mouth a little open, lips parted, corners down: ashamed. A thin wet shine on her lower lids, no tear falls. " + KEEP,
  "Eyes down, ashamed: 'Meri aankhein... ab theek se dikhta nahi' (ref 1:10)"),
 job("S3-04b", [F("S3-04a"), R("80.0")],
  "EDIT the FIRST image (our frame). Keep EVERYTHING exactly the same: the camera, his head position, size and angle, hair, "
  "ears, face shape, the GOLD eye on the picture LEFT and the brown eye on the right, shirt, backpack straps, Maa's blurred "
  "shape on the right edge, the bulb, room, light and drawing style. Change ONLY his mouth and brows, to the expression of the "
  "SECOND image (the reference): a small brave FORCED smile for her: lips closed, both mouth corners lifted gently, cheeks "
  "lifted a little; his brows still up at the inner ends (sad); his eyes still looking up at her face, glistening with a wet "
  "shine along the lower lids, no tear falls. A sad, brave smile, not a happy one. " + KEEP,
  "He smiles for her (she cannot see it): 'Koi baat nahi, Mummy. Achha tha.' (ref 1:20)"),
]
json.dump({"board": f"{P}/board", "jobs": batch2}, open(os.path.join(H, "jobs-copy-s3-b.json"), "w"), indent=1)

fix1 = [
 job("S3-01a", [F("S3-01a"), R("55.0")],
  "EDIT the FIRST image (our frame). Keep the same camera, the same Maa (face, hair, plait, saree, pose, her hand on the knob), "
  "the same window, curtains, sink, shelf, bulb, stove, counter, gas cylinder, buckets, foreground sack and basket, light and "
  "drawing style. Change THREE things: (1) the old wooden plank door is no longer in the back wall: the LEFT part of the picture "
  "is now a SIDE wall that turns toward the camera at the corner just left of the window (seen in perspective, receding), and "
  "the same closed wooden door stands in that side wall; (2) the gas flame is turned HIGH: big tall blue flames licking up "
  "around the edge of the iron tawa, and the paratha on the tawa is going dark brown and black at the edges, more grey smoke "
  "curling up; (3) her cloudy eyes are lowered to the dark counter edge in front of her, unfocused, NOT on the tawa. " + KEEP,
  "Dark kitchen, one bulb: Maa at the stove, flame high, hand on the knob, eyes not on the pan (ref 0:55)"),
 job("S3-02a", [F("S3-02a")],
  "EDIT this image. Keep EVERYTHING exactly the same (both people, faces, hands, the tiffin bundle, room, light, style). Change "
  "ONE thing: remove the brown burn mark from the forearm and wrist of the hand UNDER the tiffin (her left arm, with the bangles): "
  "that skin is clean and plain. " + KEEP,
  "Over his shoulder: she turns, smiles, holds out the tiffin tied in the red checked gamchha (ref 0:62)"),
]
json.dump({"board": f"{P}/board", "jobs": fix1}, open(os.path.join(H, "jobs-copy-s3-fix1.json"), "w"), indent=1)
print("ok2")

LOCK = ("Keep EVERYTHING else exactly the same, pixel for pixel: the camera and framing, the head position, size and tilt, hair, "
        "face shape, ears, nose, clothes, hands, the room, the bulb, light and drawing style. ")
fix2 = [
 job("S3-03b", [F("S3-03a")],
  "EDIT this image. " + LOCK + "Change ONLY her eyes, brows and mouth: her CLOUDY milky eyes now look DOWN and to the picture "
  "LEFT, heavy upper lids half closed over pale grey-white irises (the eyes still clearly visible, not closed, not blank), looking "
  "at nothing; brows still pulled up at the inner ends; mouth a little open, lips parted, corners turned down: ashamed. A thin wet "
  "shine on the lower lids, no tear falls. " + KEEP,
  "Eyes down, ashamed: 'Meri aankhein... ab theek se dikhta nahi' (ref 1:10)"),
 job("S3-04b", [F("S3-04a")],
  "EDIT this image. " + LOCK + "The GOLD eye stays on the picture LEFT, the brown eye on the right. Change ONLY his mouth and "
  "cheeks: a small brave FORCED smile for her: lips closed, both mouth corners lifted gently, cheeks lifted a little. His brows "
  "stay up at the inner ends (sad), his eyes still look up at her with the wet shine along the lower lids, no tear falls. A sad, "
  "brave smile, not a happy one. " + KEEP,
  "He smiles for her (she cannot see it): 'Koi baat nahi, Mummy. Achha tha.' (ref 1:20)"),
 job("S3-05a", [F("S3-05a")],
  "EDIT this image. " + LOCK + "Change TWO things only: (1) the boy's eyes now look UP and to the picture RIGHT at Maa's face "
  "(both irises turned up and right; the gold eye stays on the picture LEFT); his head does not move; (2) remove the brown burn mark "
  "from the forearm with the green and red bangles at the bottom right (her left arm): plain clean skin there. " + KEEP,
  "He takes the tiffin with both hands (ref 1:24)"),
 job("S3-06a", [F("S3-06a")],
  "EDIT this image. " + LOCK + "Change ONLY Maa's eyes: her CLOUDY milky eyes now aim PAST the boy, over the top of his head "
  "toward the dark window on the left, unfocused, upper lids a little lowered; they do NOT look at his face or eyes. Keep her "
  "smile, mouth, brows, her hand on his cheek and the burn mark exactly as they are. " + KEEP,
  "She reaches out, finds his cheek by touch, holds it (ref 1:29)"),
 job("S3-01b", [F("S3-01a"), F("S0-boy")],
  "EDIT the FIRST image (our frame). " + LOCK + "Maa stays at the stove exactly as she is (pose, face, her hand on the knob), "
  "the high blue flame and smoke unchanged. Change ONLY the door in the LEFT side wall: it now stands OPEN, its wooden leaf swung "
  "inward toward the camera, and in the doorway stands our boy from the SECOND image (11, messy spiky black hair, worn off-white "
  "school shirt, faded navy shorts, grey socks, worn black shoes, his navy backpack on both shoulders), small, full body, standing "
  "still on the threshold, facing into the kitchen toward Maa, a quiet face; cold blue rainy light from outside behind him, his "
  "figure partly in shadow. Nobody else. " + KEEP,
  "The boy appears in the doorway behind her (ref 0:57)"),
]
json.dump({"board": f"{P}/board", "jobs": fix2}, open(os.path.join(H, "jobs-copy-s3-fix2.json"), "w"), indent=1)
print("ok3")

fix3 = [
 job("S3-01b", [F("S3-01b")],
  "EDIT this image. " + LOCK + "Change ONLY the small boy's face in the doorway on the left: NO smile: mouth closed and flat, "
  "corners a little down, a quiet tired face, eyes on Maa at the stove. Everything else unchanged. " + KEEP,
  "The boy appears in the doorway behind her (ref 0:57)"),
 job("S3-05a", [F("S3-05a")],
  "EDIT this image. " + LOCK + "Change ONLY the hands around the checked tiffin bundle: the boy now holds it with BOTH his hands, "
  "one on each side: his right hand on the LEFT side of the bundle as now, and his LEFT hand on the RIGHT side of the bundle, "
  "coming from his own left arm behind the bundle, fingers curled under it. Maa's two hands are UNDER the bottom of the bundle, "
  "palms up, just letting go: her left hand with the green and red bangles in the middle, her right hand beside it, no burn mark "
  "on the bangle arm. Exactly four hands in total, each joined to its own arm. The bundle, the knot and both faces unchanged. " + KEEP,
  "He takes the tiffin with both hands (ref 1:24)"),
]
json.dump({"board": f"{P}/board", "jobs": fix3}, open(os.path.join(H, "jobs-copy-s3-fix3.json"), "w"), indent=1)
print("ok4")
