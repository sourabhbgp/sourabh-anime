#!/usr/bin/env python3
"""Agent A Codex jobs for Scene 2 shots 01, 03, 05, 06. python jobs.py wave1|wave2 -> jobs-<wave>.json"""
import json, sys
P = "projects/reel13-story-copy/"; WA = P + "s2anim/work-a/"; B = P + "board/frames/"
FULL = ("IN-PLACE EDIT of image 1, a frame from our anime film. Return the SAME picture: same framing and size, same "
        "camera, same line art, colours, light, texture, style and every object exactly where it is. Everything else "
        "stays pixel-identical. Do not crop, zoom, shift, recolour or restyle anything. No text. Change ONLY this: ")
FACE = ("IN-PLACE EDIT of image 1, a close crop of a face from our anime film. Return the SAME picture: same framing, "
        "same head position, size and tilt, same hair (every strand), face shape, ears, nose, skin colour, line art, "
        "light and style. Everything else stays pixel-identical. Do not crop, zoom, shift or restyle anything. No text. "
        "Change ONLY this: ")
J = []
def job(i, prompt, refs, out, aspect="9:16", full=True):
    J.append({"id": i, "prompt": (FULL if full else FACE) + prompt, "refs": refs, "out": WA + out, "aspect": aspect})

w = sys.argv[1]
if w == "wave1":
    # ---- 01 ----
    job("01-K0", "the boy's two forearms that come in from the top edge are BARE child forearms (warm brown skin, thin "
        "11-year-old arms, no sleeves at all, the short shirt sleeves are above the frame), so remove the grey long "
        "sleeves and frayed cuffs and draw bare skin arms in exactly the same place and direction, ending in the SAME "
        "two hands unchanged. The lid, the tin, the food, the cloth, the desk do not change.", [B + "S2-01a.png"], "out01/K0.png")
    job("01-open", "the tin is OPEN: remove the lid and both hands and arms completely. The steel tin stays exactly where "
        "it is, same size and shape; now its whole top rim and its inside are visible, filled with the same burnt black "
        "cracked rotis as in image 2 (all black, charred, poor), flat inside the tin. Where the hands and arms were, show "
        "the red checked cloth and the dark wooden desk continuing naturally. The two side clips of the tin hang open "
        "(unlatched, swung outward). The rest of the cloth, the desk and the tin body do not change.",
        [B + "S2-01a.png", B + "S2-01b.png"], "out01/open.png")
    job("01-clipshalf", "the two small side clips of the steel tin (the vertical latch bars at the far left and far right "
        "sides of the tin, middle height) are HALF open: each is swung outward a little, about 25 degrees, unlatched. "
        "Nothing else changes: the lid, the hands, the arms, the food, the cloth.", [B + "S2-01a.png"], "out01/clipshalf.png")
    job("01-clipsopen", "the two small side clips of the steel tin (the vertical latch bars at the far left and far right "
        "sides of the tin, middle height) are fully OPEN: each is unlatched and swung outward and hangs down open. "
        "Nothing else changes: the lid, the hands, the arms, the food, the cloth.", [B + "S2-01a.png"], "out01/clipsopen.png")
    # ---- 03 ----
    job("03-clean", "remove the curly-haired boy with glasses who stands and points (centre right) completely, with his "
        "whole body and arm: show what is behind him, the empty wooden bench and desk row, the green lower wall, the "
        "chalkboard and the door frame, continuing naturally. The two kids behind (the boy at left looking back and the "
        "girl with a plait at right), the boy in the foreground with his tin, the desks and the room do not change.",
        [B + "S2-03b.png"], "out03/clean.png")
    job("03-rise", "the curly-haired boy with glasses (centre right) has risen a little higher from his bench: his whole "
        "body is about 40 pixels higher and a little more upright, both hands still pressing on the desk in front of "
        "him, his arms a bit straighter. His head, face, glasses, buck teeth and open shouting mouth stay the same size "
        "and drawing. Same body size. Everything else (the other kids, the boy in front, the room) does not change.",
        [B + "S2-03a.png"], "out03/rise.png")
    job("03-armA", "the curly-haired boy with glasses who points: his pointing arm (his right arm, on the picture left) is "
        "LOWER, in the middle of swinging up from the desk: his hand is at about his belly height near the desk edge, "
        "elbow bent, the index finger starting to point toward the picture left. Same body, head, face, open mouth, "
        "glasses, shirt; his other arm stays. Child-sized hand, five fingers. Everything else does not change.",
        [B + "S2-03b.png"], "out03/armA.png")
    job("03-armB", "the curly-haired boy with glasses who points: his pointing arm (his right arm, on the picture left) is "
        "a little LOWER and less extended than now, at about chest height, elbow slightly bent, index finger pointing "
        "toward the picture left, almost at the full point. Same body, head, face, open mouth, glasses, shirt; his other "
        "arm stays. Child-sized hand, five fingers. Everything else does not change.", [B + "S2-03b.png"], "out03/armB.png")
    for s, d in [("closed", "his mouth is CLOSED in a wide gleeful mocking grin, lips together, corners up, his two big "
                  "front buck teeth resting on the lower lip"),
                 ("slight", "his mouth is only SLIGHTLY open in a mocking grin, a small dark gap, his two big front buck "
                  "teeth showing, the lower lip only a little down"),
                 ("o", "his mouth is a small round O shape (as saying 'o'), lips rounded, dark inside, buck teeth just "
                  "visible at the top, smaller than now"),
                 ("ee", "his mouth is wide and NARROW as saying 'ee', a thin dark gap, buck teeth showing, the jaw "
                  "almost closed, mocking grin")]:
        job("03-m-" + s, d + ". No tongue. His eyes, glasses, eyebrows, nose, hair and face outline do not change.",
            [WA + "in/f03b.png"], f"out03/m-{s}.png", "1:1", False)
    job("03-eclosed", "his eyes behind the glasses are CLOSED in a blink (curved closed lids, lashes down). The glasses "
        "frames, mouth, eyebrows and everything else do not change.", [WA + "in/f03b.png"], "out03/e-closed.png", "1:1", False)
    job("03-ehalf", "his eyes behind the glasses are HALF closed in a blink (upper lids halfway down over the pupils). "
        "The glasses frames, mouth, eyebrows and everything else do not change.", [WA + "in/f03b.png"], "out03/e-half.png", "1:1", False)
    job("03a-m-closed", "his mouth is CLOSED in a wide gleeful mocking grin, lips together, corners up, his two big front "
        "buck teeth resting on the lower lip. No tongue. His eyes, glasses, eyebrows, nose, hair and face outline do not "
        "change.", [WA + "in/f03a.png"], "out03/a-m-closed.png", "1:1", False)
    # ---- 05 ----
    job("05-end", "he has put the lid back on his tin and presses it shut: the empty lid that lay open on the left is gone "
        "from the left (just the red checked cloth there now), and the closed lid sits ON the tin on the right, exactly "
        "the tin's own place and size, like the closed tin in image 2. Both his hands lie flat on top of the closed lid "
        "pressing it, like image 2 (bare forearms, five fingers each, child hands); the burnt piece is no longer in his "
        "hand. His eyes are calm, heavy, half open looking down (keep his face, eyes and hair exactly as image 1). "
        "His shirt stays.", [B + "S2-05a.png", B + "S2-05b.png"], "out05/end.png")
    job("05-low", "his right hand holding the burnt piece is LOWER: it is just above the open tin, at the height of the tin "
        "rim, starting to lift the piece toward his mouth; the piece is whole (no bite missing), same burnt black piece. "
        "Same hand drawing, five fingers, child hand, bare forearm. His face, eyes, mouth (closed), hair, the tin and food, "
        "the lid on the left do not change.", [B + "S2-05a.png"], "out05/low.png")
    job("05-mid", "his right hand holding the burnt piece is a little LOWER than now: at his chest, about halfway between "
        "the tin and his mouth, coming up; the piece is whole (no bite missing). Same hand drawing, five fingers, child "
        "hand, bare forearm. His face, eyes, mouth (closed), hair, the tin and food, the lid on the left do not change.",
        [B + "S2-05a.png"], "out05/mid.png")
    job("05-chew", "his closed mouth is CHEWING: lips pressed together and pushed a little to one side, the cheek on that "
        "side very slightly fuller. Small, subtle. No open mouth. His eyes, eyebrows, nose, hair, the hand and the burnt "
        "piece do not change.", [WA + "in/f05a.png"], "out05/m-chew.png", "1:1", False)
    job("05-guide", "Make a 2x2 sheet of four frames of image 1's boy (same camera and framing, same art style) showing ONE "
        "continuous move, image 2 is the end: 1) his right hand has just set the burnt piece in the tin and both hands "
        "reach to the empty lid lying open flat on the cloth on the left, fingers on its two edges; 2) both hands lift the "
        "lid a little and carry it over toward the tin, the lid tilted slightly; 3) the lid is just above the tin, both "
        "hands holding its edges; 4) the lid is seated on the tin and both hands lie flat pressing it shut. The tin never "
        "moves (it stays on the right where it is in image 1). Child hands, five fingers, bare forearms. His head and face "
        "never change: half-open heavy eyes looking down.", [B + "S2-05a.png", B + "S2-05b.png"], "out05/guide.png", "9:16", True)
    # ---- 06 ----
    F6 = WA + "in/f06a.png"
    job("06-down", "his eye looks DOWN: the upper eyelid lowered to about half, the pupil and iris low in the eye, looking "
        "down at the floor. His eye is DRY: no tear, no wet bead, no wet line on the lower lid. Same gold iris colour. "
        "The eyebrow, nose, lips, ear, hair do not change.", [F6], "out06/down.png", "1:1", False)
    job("06-mid", "his eye looks a little DOWN: the upper eyelid lowered slightly (about a quarter), the pupil a little "
        "lower than now, between looking down and looking ahead. His eye is DRY: no tear, no wet bead, no wet line on the "
        "lower lid. Same gold iris colour. The eyebrow, nose, lips, ear, hair do not change.", [F6], "out06/mid.png", "1:1", False)
    job("06-dry", "his eye is DRY: remove the tear bead and the wet line on the lower lid, a plain lower lid and normal "
        "catch light; the eye still looks straight ahead out of the window. Same gold iris. Everything else does not change.",
        [F6], "out06/dry.png", "1:1", False)
    job("06-closed", "his eye is CLOSED in a slow blink: the upper lid down, a curved closed lid line with lashes. DRY, no "
        "tear. The eyebrow, nose, lips, ear, hair do not change.", [F6], "out06/closed.png", "1:1", False)
    job("06-wet1", "his eye is just starting to well up: a thin wet shine line along the lower eyelid, a slightly brighter "
        "catch light, no tear bead, no tear falling; his eyebrow's inner end lifts a tiny bit. He looks straight ahead. "
        "Same gold iris. Everything else does not change.", [F6], "out06/wet1.png", "1:1", False)
    job("06-wet2closed", "his eye is CLOSED in a slow blink, with a small wet shine along the closed lid's lashes, his "
        "eyebrow's inner end lifted a little (holding back tears). No tear falling. The nose, lips, ear, hair do not change.",
        [F6], "out06/wet2closed.png", "1:1", False)
    job("06-wet2", "his eyebrow's inner end lifts a little more (holding back tears, sad), the eye welled as now with the "
        "tear bead on the lower lid and a bright catch light; no tear falls. Everything else does not change.",
        [F6], "out06/wet2.png", "1:1", False)

if w == "wave1b":
    job("05-dn1", "his right hand holding the SAME bitten burnt piece (keep its bite notch and shape) has moved DOWN from his "
        "mouth to his chest, about halfway to the tin, lowering it. Same hand drawing, five fingers, child hand, bare "
        "forearm. His face, eyes, closed mouth, hair, the tin and food, the lid on the left do not change.",
        [B + "S2-05a.png"], "out05/dn1.png")
    job("05-dn2", "his right hand holding the SAME bitten burnt piece (keep its bite notch and shape) has moved DOWN to just "
        "above the open tin, about to set the piece back in it at the left end of the food. Same hand drawing, five "
        "fingers, child hand, bare forearm. His face, eyes, closed mouth, hair, the tin and food, the lid on the left do "
        "not change.", [B + "S2-05a.png"], "out05/dn2.png")
    job("05-e1", "his eyes are MORE closed: the upper lids lowered further so only a third of the eye shows, still looking "
        "down, heavy and sad. Same eye colours (his right eye on the picture left is gold). The eyebrows, nose, mouth, hair, "
        "hand and piece do not change.", [WA + "in/f05a.png"], "out05/e1.png", "1:1", False)
    job("05-e2", "his eyes are ALMOST closed: the upper lids down to a thin slit, lashes down, sad and heavy. The eyebrows, "
        "nose, mouth, hair, hand and piece do not change.", [WA + "in/f05a.png"], "out05/e2.png", "1:1", False)
if w == "wave2":
    G5 = WA + "out05/guide.png"; K = " The open steel tin with the black food on the right does NOT move at all: same place, same size. His head, face, eyes (heavy, half open, looking down), mouth and hair do not change. Child hands, five fingers each, bare forearms, same short sleeves."
    job("05-reach", "his right hand has set the bitten burnt piece back in the tin (it lies on the food at the left end) and "
        "BOTH his hands now hold the empty steel lid that lies open on the red cloth on the left: fingers on its far and "
        "near edges, about to lift it, like panel 1 of image 2." + K, [B + "S2-05a.png", G5], "out05/reach.png")
    job("05-carry", "the bitten burnt piece lies back in the tin on the food at the left end. BOTH his hands have lifted "
        "the empty steel lid from the cloth on the left and carry it toward the tin: the lid is in the air a little above "
        "the cloth, halfway between its old place and the tin, held by its two short ends, tilted slightly, like panel 2 "
        "of image 2; the cloth on the left is now bare." + K, [B + "S2-05a.png", G5], "out05/carry.png")
    job("05-over", "the bitten burnt piece lies back in the tin on the food. BOTH his hands hold the steel lid by its two "
        "short ends just ABOVE the tin, lined up with it, about to set it on, like panel 3 of image 2; the cloth on the "
        "left where the lid lay is now bare red checked cloth." + K, [B + "S2-05a.png", G5], "out05/over.png")
    job("05-seat", "the steel lid is now CLOSED on the tin, sitting exactly on its rim (same place and size as the tin, the "
        "food hidden), and his two hands rest on top of the closed lid with fingers lightly curled at its two ends, like "
        "image 2 but with fingers still curved; the cloth on the left where the lid lay is now bare red checked cloth."
        + K, [B + "S2-05a.png", B + "S2-05b.png"], "out05/seat.png")
    job("05-press", "the steel lid is now CLOSED on the tin, sitting exactly on its rim (same place and size as the tin, the "
        "food hidden), and both his hands lie FLAT on top of the closed lid pressing it shut, fingers straight and flat, "
        "like image 2; the cloth on the left where the lid lay is now bare red checked cloth." + K,
        [B + "S2-05a.png", B + "S2-05b.png"], "out05/press.png")
if w == "wave3":
    OV = WA + "out05/over.png"; K = " The tin does NOT move or change size at all: same place, same outline, same side clips; the lid is exactly the tin's size. His head, face, eyes, mouth, hair and shirt do not change. Child hands, five fingers each, bare forearms."
    job("05-seat2", "the lid is lowered straight down and now sits CLOSED on the tin's rim, covering the food, and his two "
        "hands still hold its two short ends, fingers lightly curved over its edges." + K, [OV], "out05/seat2.png")
    job("05-press2", "the lid is lowered straight down and now sits CLOSED on the tin's rim, covering the food, and both "
        "his hands lie FLAT on top of the closed lid pressing it shut, palms down, fingers straight and flat, like image 2."
        + K, [OV, B + "S2-05b.png"], "out05/press2.png")

json.dump({"jobs": J}, open(f"jobs-{w}.json", "w"), indent=1)
print(len(J), "jobs")
