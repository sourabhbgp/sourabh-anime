#!/usr/bin/env python3
"""Agent B Codex jobs for Scene 3 shots 04, 05, 07. python jobs.py wave1|wave2 -> ../jobs-<wave>.json"""
import json, sys
P = "projects/reel13-story-copy/"; WB = P + "s3anim/work-b/"; B = P + "board/frames/"
FULL = ("IN-PLACE EDIT of image 1, a frame from our anime film. Return the SAME picture: same framing and size, same "
        "camera, same line art, colours, light, texture, style and every object exactly where it is. Everything else "
        "stays pixel-identical. Do not crop, zoom, shift, recolour or restyle anything. No text. Change ONLY this: ")
FACE = ("IN-PLACE EDIT of image 1, a close crop of a face from our anime film. Return the SAME picture: same framing, "
        "same head position, size and tilt, same hair (every strand), face shape, ears, nose, skin colour, line art, "
        "light and style. Everything else stays pixel-identical. Do not crop, zoom, shift or restyle anything. No text. "
        "Change ONLY this: ")
J = []
def job(i, prompt, refs, out, aspect="9:16", full=True, **kw):
    J.append(dict({"id": i, "prompt": (FULL if full else FACE) + prompt, "refs": refs, "out": WB + out,
                   "aspect": aspect}, **kw))

KEEPWET = (" Keep the wet shine and the welled tears in his eyes exactly as they are. His hair, nose and face outline "
           "do not change.")
DRY = " His eyes stay dry: no tears, no wet streaks, no shine on the cheeks."
w = sys.argv[1]
if w == "wave1":
    a, b, c5, c7 = WB + "in/c04a-wet.png", WB + "in/c04b.png", WB + "in/c05.png", WB + "in/c07.png"
    # ---- 04a (sad, looking up, wet) ----
    job("04a-brow", "the INNER ends of both his eyebrows are lifted up a little (worried, holding back tears), the "
        "outer ends stay. His eyes, eyelids, mouth do not change." + KEEPWET, [a], "out04/a-brow.png", "1:1", False)
    job("04a-press", "he swallows: his lips are pressed tightly together, the mouth line a little shorter and flatter, "
        "the chin pushed up slightly with a small soft crease under the lower lip. No smile. His eyes and eyebrows do "
        "not change." + KEEPWET, [a], "out04/a-press.png", "1:1", False)
    job("04a-press2", "he swallows: his lips are pressed together a little harder than normal, the mouth line slightly "
        "shorter. No smile. His eyes and eyebrows do not change." + KEEPWET, [a], "out04/a-press2.png", "1:1", False)
    job("04a-half", "his eyes are HALF closed (upper eyelids come down to the middle of the irises, slowly closing), the "
        "lashes wet, the welled tears still on the lower lids. Eyebrows and mouth do not change. His hair, nose and "
        "face outline do not change.", [a], "out04/a-half.png", "1:1", False)
    job("04a-closed", "his eyes are gently CLOSED (soft curved closed lids with lashes, wet lashes, a thin wet line "
        "along each closed lid). Eyebrows and mouth do not change. His hair, nose and face outline do not change.",
        [a], "out04/a-closed.png", "1:1", False)
    job("04a-closed-smile", "his eyes are gently CLOSED (soft curved closed lids with lashes, wet lashes, a thin wet "
        "line along each closed lid) and his mouth starts a very small soft closed smile (both corners a little up, "
        "lips together). Eyebrows do not change. His hair, nose and face outline do not change.",
        [a], "out04/a-closed-smile.png", "1:1", False)
    # ---- 04b (smiling over wet eyes) ----
    KB = " The smile stays: both mouth corners up. No teeth showing, no tongue." + KEEPWET
    job("04b-closed", "his eyes are CLOSED in a gentle smile (soft curved closed lids, wet lashes, a thin wet line along "
        "each closed lid). His eyebrows and his closed smiling mouth do not change. His hair, nose and face outline do "
        "not change.", [b], "out04/b-closed.png", "1:1", False)
    job("04b-half", "his eyes are HALF closed in a smiling squint (lower lids pushed up a little by the smile, upper "
        "lids down to the middle of the irises), still wet. His eyebrows and closed smiling mouth do not change." +
        " His hair, nose and face outline do not change.", [b], "out04/b-half.png", "1:1", False)
    job("04b-slight", "his mouth is SLIGHTLY open while talking, inside a smile: a small dark gap between the lips, "
        "corners still up. Eyes and eyebrows do not change." + KB, [b], "out04/b-slight.png", "1:1", False)
    job("04b-aa", "his mouth is OPEN as saying 'aa', inside a smile: corners still up, the lower lip dropped, dark "
        "inside, small and child-sized (not wide). Eyes and eyebrows do not change." + KB, [b], "out04/b-aa.png", "1:1", False)
    job("04b-ee", "his mouth is NARROW as saying 'ee', inside a smile: a thin wide dark gap, the jaw almost closed, "
        "corners up. Eyes and eyebrows do not change." + KB, [b], "out04/b-ee.png", "1:1", False)
    job("04b-o", "his mouth is a SMALL round 'o' as saying 'oi', lips softly rounded, dark inside, smaller than a coin. "
        "Eyes and eyebrows do not change." + KB, [b], "out04/b-o.png", "1:1", False)
    # ---- 05 face (dry, calm, looking at her) ----
    K5 = " No teeth showing, no tongue. Eyes and eyebrows do not change." + DRY + " His hair, nose and face outline do not change."
    job("05-slight", "his mouth is SLIGHTLY open (a small dark gap between the lips, soft, calm)." + K5, [c5], "out05/m-slight.png", "1:1", False)
    job("05-aa", "his mouth is OPEN as saying 'aa': the lower lip dropped, dark inside, small and child-sized, calm."
        + K5, [c5], "out05/m-aa.png", "1:1", False)
    job("05-ee", "his mouth is NARROW as saying 'ee': a thin dark gap, the jaw almost closed, calm." + K5, [c5],
        "out05/m-ee.png", "1:1", False)
    job("05-o", "his mouth is a SMALL round 'oo' as saying 'you', lips softly rounded, dark inside, small." + K5, [c5],
        "out05/m-o.png", "1:1", False)
    job("05-half", "his eyes are HALF closed in a blink (upper eyelids down to the middle of the irises). His mouth and "
        "eyebrows do not change." + DRY + " His hair, nose and face outline do not change.", [c5], "out05/e-half.png", "1:1", False)
    job("05-closed", "his eyes are CLOSED in a blink (soft curved closed lids with lashes). His mouth and eyebrows do "
        "not change." + DRY + " His hair, nose and face outline do not change.", [c5], "out05/e-closed.png", "1:1", False)
    # ---- 05 hands: start pose (before he takes the bundle) ----
    job("05-start", "the boy has NOT taken the bundle yet: his two hands are lower and open, palms up and slightly "
        "cupped, about a hand's height BELOW the bundle's two sides, not touching it, reaching forward to take it (his "
        "right hand at the left of the bundle, his left hand at the right of the bundle, under the bundle's lower "
        "edge). Child hands, five fingers each, bare forearms, short shirt sleeves as now. The red checked bundle stays "
        "EXACTLY where it is, same size and shape, resting on the mother's open palms; her hands, glass bangles and "
        "arm do not change. Where his hands were, show the bundle's checked cloth continuing. His head, face, eyes, "
        "hair, shirt, backpack and body do not change. Eyes dry, no tears.", [B + "S3-05a.png"], "out05/start.png")
    # ---- 07 ----
    job("07-half", "her eyes are HALF closed in a slow blink (upper eyelids down to the middle of her cloudy white "
        "eyes). Her soft smile, eyebrows, bindi and hair do not change.", [c7], "out07/e-half.png", "1:1", False)
    job("07-closed", "her eyes are CLOSED in a slow blink (soft curved closed lids with lashes). Her soft smile, "
        "eyebrows, bindi and hair do not change.", [c7], "out07/e-closed.png", "1:1", False)
    job("07-door1", "the old wooden door at the LEFT edge, in the foreground, is swung a little more closed toward the "
        "camera side: its inner vertical edge (now at about 16% of the width) is at about 20% of the width, the door "
        "face a little wider, same wood, same iron ring handle (moved with the door), same darkness. Everything right of "
        "the door (the room, the woman, the doorway frame) does not change.", [B + "S3-07a.png"], "out07/door1.png")
    job("07-door2", "the old wooden door at the LEFT edge, in the foreground, is swung more closed toward the camera "
        "side: its inner vertical edge (now at about 16% of the width) is at about 24% of the width, the door face "
        "wider, same wood, same iron ring handle (moved with the door), same darkness. Everything right of the door "
        "(the room, the woman, the doorway frame) does not change.", [B + "S3-07a.png"], "out07/door2.png")
    job("07-sil", "Draw the 11-year-old boy from image 1 (same spiky black hair, cream school shirt, navy blue "
        "backpack straps) seen from BEHIND and a little from his right side: only his head, neck, shoulders and upper "
        "back with the navy backpack, as if very close to the camera, walking away from us to the right. His face is "
        "NOT visible (only the back of the head and the edge of one ear). He is backlit by a warm dim bulb ahead of him: "
        "almost a dark silhouette, deep shadow on everything, only a thin warm orange rim light on the hair edges and "
        "the shoulder line. Our flat anime style, matte, poor worn clothes. Transparent background, the figure cut off "
        "at the bottom edge at mid back. No text.", [B + "S0-boy.png"], "out07/sil.png", "1:1", False, transparent=True)
    J[-1]["prompt"] = J[-1]["prompt"].replace(FACE, "")
elif w == "wave2":
    st = WB + "out05/start.png"
    for k, frac in (("mid1", "one third of the way"), ("mid2", "two thirds of the way")):
        job("05-" + k, f"the boy's two hands are {frac} from their position in image 1 to their position in image 2: "
            "rising toward the bundle's two sides, open, fingers starting to curve to grip, not touching it yet "
            "(mid2: almost touching). Child hands, five fingers each, bare forearms, short sleeves. The red checked "
            "bundle, the mother's hands and bangles, his head, face, shirt, backpack and body stay EXACTLY as image 1. "
            "Eyes dry, no tears.", [st, B + "S3-05a.png"], f"out05/{k}.png")
if w == "wave3":
    J.clear()
    job("05-start2", "the mother's two open palms (bottom of the picture, with her green and red glass bangles) are "
        "raised a little, so that both palms touch and support the bottom of the red checked bundle from below: she "
        "is holding it out to him on her palms. Her fingers curve slightly up against the cloth. Her arm, sleeve and "
        "bangles move up with her hands, same size. The bundle stays EXACTLY where it is, same size and shape. The boy "
        "(his low open hands, his arms, body, head, face, backpack) does not change.",
        [WB + "out05/start.png"], "out05/start2.png")
    job("05-midA", "the boy's two hands are HALF WAY up toward the bundle's sides: open, palms facing the bundle, "
        "fingers relaxed, about a palm's width below and outside the bundle's sides, not touching it. Child hands, five "
        "fingers each, bare forearms, short sleeves. The bundle, the mother's hands and bangles, his head, face, shirt, "
        "backpack and body do not change.", [WB + "out05/start.png"], "out05/midA.png")
if w == "wave4":
    J.clear()
    s2 = WB + "out05/start2.png"
    KEEP = (" The red checked bundle and the mother's raised open palms (still touching and supporting the bundle's "
            "bottom), her bangles and arms stay EXACTLY as image 1. His head, face, shirt, backpack and body do not "
            "change. Child hands, five fingers each, bare forearms, short sleeves. Eyes dry, no tears.")
    job("05-midA2", "the boy's two hands are HALF WAY up from his waist toward the bundle's two sides, open, palms "
        "facing the bundle, fingers relaxed, not touching it yet; pose like image 2." + KEEP,
        [s2, WB + "out05/midA.png"], "out05/midA2.png")
    job("05-mid12", "the boy's two open hands just TOUCH the bundle's two sides, fingers open, not gripping yet; pose "
        "like image 2." + KEEP, [s2, WB + "out05/mid1.png"], "out05/mid12.png")
    job("05-grip2", "the boy's two hands GRIP the bundle's two sides exactly like image 2 (same hand positions, "
        "fingers curled over the cloth)." + KEEP, [s2, B + "S3-05a.png"], "out05/grip2.png")
if w == "wave6":
    J.clear()
    a = WB + "in/c04a-wet.png"
    KA = (" Sad, holding back tears: no smile, the mouth corners stay slightly down, small child mouth, no teeth, no "
          "tongue. His eyes, eyelids and eyebrows do not change." + KEEPWET)
    job("04a-slight", "his mouth is SLIGHTLY open while talking: a small dark gap between the lips." + KA, [a], "out04/a-slight.png", "1:1", False)
    job("04a-aa", "his mouth is OPEN as saying 'aa': the lower lip dropped, dark inside, small (not wide)." + KA, [a], "out04/a-aa.png", "1:1", False)
    job("04a-ee", "his mouth is NARROW as saying 'ee': a thin dark gap, the jaw almost closed." + KA, [a], "out04/a-ee.png", "1:1", False)
    job("04a-o", "his mouth is a SMALL round 'o' as saying 'koi', lips softly rounded, dark inside, small." + KA, [a], "out04/a-o.png", "1:1", False)
if True:
    pass
json.dump({"jobs": J}, open(WB + f"jobs-{w}.json".replace(WB, "") if False else f"{sys.argv[2] if len(sys.argv) > 2 else 'jobs-' + w + '.json'}", "w"), indent=1)
print(len(J), "jobs")
