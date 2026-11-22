import json
A = "projects/darwaza-hi/anim/S1/"
F = "projects/darwaza-hi/board/frames/"
MUM = ("She stays exactly the same woman: an Indian mother in her forties, black hair with a few grey strands in one long "
       "braid, small red bindi, pink saree with a maroon border and maroon blouse, thin gold bangles.")
SON = ("He stays exactly the same young man of about 22: spiky black hair, blue denim jacket with mustard-yellow turned-up "
       "cuffs, navy t-shirt with a yellow collar, black trousers.")
KEEP = ("Edit image 1 in place. Keep the whole picture identical: the same framing and size, every object and person, the "
        "room, the warm evening light, the anime style and line quality of image 1. Do not move, zoom, crop or mirror "
        "anything. ")
END = " Hands have five fingers, natural size. No motion lines, no text, no numbers, no tears."

def mouths(id_, who, line, mood, extra=""):
    return {"id": f"S1-{id_}-mouths", "aspect": "1:1", "out": A + f"lipsync/{id_}/mouths-grid.png",
            "refs": [A + f"lipsync/{id_}/face-1024.png"],
            "prompt": ("Lip-sync mouth sheet for this exact face. Make ONE image: a 2x2 grid of four copies of this attached "
                       "face crop, same size, same framing, separated by thin pure white gutters. Copy the picture EXACTLY in "
                       "every cell: the same head position and angle, the same eyes, eyebrows, hair strands, nose, ears, skin "
                       "colour, the background, the warm evening light, the same anime cel style, do not simplify, do not "
                       "move or resize anything. ONLY the lips and the jaw change." + extra + f" {who}, {mood}, saying in "
                       f"Hindi: '{line}'. Cell 1 (top left): lips CLOSED in a soft smile, one clean lip line, no teeth. "
                       "Cell 2 (top right): lips slightly parted, a thin dark gap, a hint of upper teeth. Cell 3 (bottom "
                       "left): an open 'aa' sound, mouth clearly open, jaw lowered, upper teeth visible, tongue low, about as "
                       "open as the original. Cell 4 (bottom right): a rounded 'o' sound, lips pushed forward into a round "
                       "opening, narrower than cell 3. Clearly different shapes. No tears. No text, no labels, no numbers.")}

def edit(id_, out, refs, change, who=""):
    return {"id": id_, "aspect": "9:16", "out": A + out, "refs": refs, "prompt": KEEP + "Change ONLY this: " + change + " " + who + END}

jobs = [
 mouths("m02a", "She is a fond, happy mother measuring a sweater on her son", "Wahan ki thand alag hoti hai, beta.", "warm and chatty"),
 mouths("b02b", "He is a cheerful young man laughing at his mother", "(laughs) Mummy, wahan heater hai, jacket hai... itna bhaari sweater kaun pehnega?", "amused, teasing, light"),
 mouths("m04", "She is a proud, loving mother seeing her son off, holding her feelings in", "Jao, beta. Khoob bada banna. Meri chinta mat karna.", "warm, gentle, a soft smile"),
 mouths("b06", "He is a cheerful young man reassuring his mother", "Bas two-three saal, Mummy. Phir wapas aa jaunga.", "bright, easy, confident"),
 mouths("m07a", "She is a laughing mother waving her son off from her doorway", "(laughs) Mudna nahi! Jaate waqt peeche nahi dekhte!", "laughing, joyful",
        " ALSO change the eyes the same way in all four cells: her eyes are OPEN, happy laughing eyes with lifted cheeks, the dark irises and pupils clearly visible, looking down toward picture-right, NOT closed crescents."),
 mouths("m07b", "She is a laughing mother waving her son off from her doorway", "(laughs) Mudna nahi! Jaate waqt peeche nahi dekhte!", "laughing, joyful",
        " ALSO change the eyes the same way in all four cells: her eyes are OPEN, happy laughing eyes with lifted cheeks, the dark irises and pupils clearly visible, looking down toward picture-right, NOT closed crescents."),
 # S1-02a naap pats
 edit("S1-02a-pat1", "hands/p02a-lift1.png", [F + "S1-02a.png"],
      "the mother's right hand (the hand with the gold bangles resting on her son's left shoulder, on the yellow sweater) is lifted "
      "about 4 cm off his shoulder, fingers loosely open, palm down, about to pat the sweater onto his shoulder; her wrist and forearm "
      "follow the hand. The sweater stays where it is. Her face and everything else exactly as image 1.", MUM),
 edit("S1-02a-pat2", "hands/p02a-lift2.png", [F + "S1-02a.png"],
      "the mother's right hand (the hand with the gold bangles resting on her son's left shoulder, on the yellow sweater) is lifted "
      "about 9 cm above his shoulder, fingers loosely open, palm down, at the top of a gentle pat; her wrist and forearm follow the "
      "hand. The sweater stays where it is. Her face and everything else exactly as image 1.", MUM),
 # S1-02b the lift out of the suitcase
 edit("S1-02b-low1", "hands/p02b-low1.png", [F + "S1-02b.png"],
      "the young man's raised right hand and the big yellow cable-knit sweater he holds: his hand is much LOWER, at the height of his "
      "belt, arm bent, gripping the sweater by its shoulder; the sweater hangs down from his hand with its bottom half still resting in "
      "the empty open lid of the suitcase on the floor, just being lifted out. His body, head, face, phone hand and the mother "
      "exactly as image 1. Where the sweater was, continue the wall, door and floor naturally.", SON),
 edit("S1-02b-low2", "hands/p02b-low2.png", [F + "S1-02b.png"],
      "the young man's raised right hand and the big yellow cable-knit sweater he holds: his hand is halfway between his belt and its "
      "position in image 1 (about 12 cm lower than now), arm rising, gripping the sweater by its shoulder; the sweater hangs straight "
      "down from his hand, its hem just clear of the suitcase. His body, head, face, phone hand and the mother exactly as image 1. Where "
      "the sweater was, continue the wall, door and floor naturally.", SON),
 # S1-03 hang on the chair, then the hand leaves
 edit("S1-03a-pre", "hands/p03a-pre.png", [F + "S1-03a.png"],
      "the young man's right hand and the yellow sweater: he is just about to hang it on the chair: his right hand holds the sweater "
      "bunched by its shoulders about 8 cm ABOVE the chair back, the sweater hanging down in front of the chair back, not yet draped "
      "over it. His back, head, left hand with the phone, the chair and the mother exactly as image 1.", SON),
 edit("S1-03-i1", "hands/p03-i1.png", [F + "S1-03a.png", F + "S1-03b.png"],
      "the young man's right hand lifts off the sweater on the chair, about 5 cm above it, starting to move back toward his side, "
      "the sweater stays draped on the chair. The mother's face only: her hurt look softening, the first hint of the small smile of "
      "image 2, eyes still the same. Image 2 is only a reference for where they end. Everything else exactly as image 1.", SON),
 edit("S1-03-i2", "hands/p03-i2.png", [F + "S1-03b.png", F + "S1-03a.png"],
      "add the young man's right hand coming down from the chair: his right arm hangs a little away from his body, the hand at the "
      "right edge of the chair back at waist height, moving down to his side, not touching the sweater. The mother's face only: "
      "almost the small smile of image 1, slightly less. The sweater stays draped on the chair exactly as image 1. Everything else "
      "exactly as image 1.", SON),
 # S1-04 collar fix
 edit("S1-04-e1", "hands/p04-e1.png", [F + "S1-04.png"],
      "the mother's two hands on her son's denim collar (bottom left): both hands a little LOWER and more open, fingertips just "
      "reaching up to touch the collar, not gripping yet. Her wrists, bangles and forearms follow. Her face, hair, saree and the "
      "son's shoulder and head exactly as image 1.", MUM),
 edit("S1-04-em", "hands/p04-em.png", [F + "S1-04.png"],
      "the mother's two hands on her son's denim collar (bottom left): she straightens the collar, both hands sliding DOWN along "
      "the collar edge by about 4 cm, fingers flatter. Her wrists, bangles and forearms follow. Her face, hair, saree and the son's "
      "shoulder and head exactly as image 1.", MUM),
 edit("S1-04-e2", "hands/p04-e2.png", [F + "S1-04.png"],
      "the mother's two hands on her son's denim collar (bottom left): she has finished straightening his collar and her hands "
      "now rest flat on the front of his shoulder and upper chest, about 9 cm lower than in image 1, palms flat, fingers relaxed and "
      "gentle. The collar lies neat. Her wrists, bangles and forearms follow. Her face, hair, saree and the son's head exactly as "
      "image 1.", MUM),
 # S1-05 feet and blessing hand
 edit("S1-05-high", "hands/p05-high.png", [F + "S1-05.png"],
      "the mother's hand on her son's head (top): it is lifted about 10 cm ABOVE his hair, palm down, fingers relaxed and slightly "
      "open, about to bless him; her wrist, bangles and forearm follow. His hair under it is free and spiky. His hands on her feet "
      "and everything else exactly as image 1.", MUM),
 edit("S1-05-mid", "hands/p05-mid.png", [F + "S1-05.png"],
      "the mother's hand on her son's head (top): it is about 3 cm above his hair, palm down, coming down to bless him, fingers "
      "relaxed; her wrist, bangles and forearm follow. His hair under it is free and spiky. His hands on her feet and everything "
      "else exactly as image 1.", MUM),
 edit("S1-05-back", "hands/p05-back.png", [F + "S1-05.png"],
      "the son's two hands on the floor reaching for his mother's bare feet: both hands are about 5 cm short of her feet, fingertips "
      "on the tiles just before her toes, sliding forward to touch them, not touching yet. Her feet, saree, her hand on his head and "
      "everything else exactly as image 1.", SON),
 # S1-06 her hand slips off his head
 edit("S1-06-g1", "hands/p06-g1.png", [F + "S1-06b.png", F + "S1-06a.png"],
      "add the mother's right hand (as in image 2, with its thin gold bangle and the arm coming from the right edge) just lifting "
      "OFF the top of her son's head: palm a few cm above the top-right of his hair, fingertips still trailing over the hair tips, "
      "sliding away toward the right. His face, hair and everything else exactly as image 1.", MUM),
 edit("S1-06-g2", "hands/p06-g2.png", [F + "S1-06b.png", F + "S1-06a.png"],
      "add the mother's right hand (as in image 2, with its thin gold bangle and the arm coming from the right edge) further away "
      "from her son's head: lower and to the right, beside his head near the right edge, half out of the picture, slipping away. "
      "His face, hair and everything else exactly as image 1.", MUM),
 # S1-07 his walk cycle and the arm over the shoulder
 edit("S1-07-W1", "walk/W1.png", [F + "S1-07a.png"],
      "the young man in the front walks toward us: a walking pose mid-stride with his LEFT leg forward and his right leg back, body "
      "slightly lower, his jacket swinging a little, head turned the same way and the same smile; his left hand stays on the backpack "
      "strap and his right hand still pulls the suitcase handle. Same size and same place. The mother, house and lane exactly as image 1.", SON),
 edit("S1-07-W2", "walk/W2.png", [F + "S1-07a.png"],
      "the young man in the front walks toward us: the passing position of a walk, his legs together under him, body slightly "
      "higher and upright, head the same with the same smile; his left hand stays on the backpack strap and his right hand still "
      "pulls the suitcase handle. Same size and same place. The mother, house and lane exactly as image 1.", SON),
 edit("S1-07-W3", "walk/W3.png", [F + "S1-07a.png"],
      "the young man in the front walks toward us: a walking pose mid-stride with his RIGHT leg forward and his left leg back, body "
      "slightly lower, his jacket swinging a little the other way, head the same with the same smile; his left hand stays on the "
      "backpack strap and his right hand still pulls the suitcase handle. Same size and same place. The mother, house and lane "
      "exactly as image 1.", SON),
 edit("S1-07-R1", "walk/R1.png", [F + "S1-07b.png", F + "S1-07a.png"],
      "the young man's raised waving left hand: it is LOWER, just leaving the backpack strap at his chest (as in image 2) and "
      "starting to rise, the hand at the height of his collarbone, fingers loose. His grin, head, body, suitcase hand, the mother, "
      "house and lane exactly as image 1.", SON),
 edit("S1-07-R2", "walk/R2.png", [F + "S1-07b.png"],
      "the young man's raised waving left hand: it is a little lower, rising past his shoulder, the hand at the height of his ear, "
      "palm turning open. His grin, head, body, suitcase hand, the mother, house and lane exactly as image 1.", SON),
 edit("S1-07-R3", "walk/R3.png", [F + "S1-07b.png"],
      "the young man's raised waving left hand: the same height, but the open palm tilted the other way, swinging a little toward "
      "his head, mid-wave. His grin, head, body, suitcase hand, the mother, house and lane exactly as image 1.", SON),
 edit("S1-07-Mab", "walk/Mab.png", [A + "work/m07a-crop.png", A + "work/m07b-crop.png"],
      "the woman in the doorway raises her waving right hand higher: halfway between image 1 and image 2, her forearm more upright, "
      "the hand at the top of her head, palm open. Her face, the other hand on the door frame and everything else exactly as image 1.", MUM),
 edit("S1-07-Mbc", "walk/Mbc.png", [A + "work/m07b-crop.png", A + "work/m07c-crop.png"],
      "the woman in the doorway lowers her waving right hand: halfway between image 1 and image 2, the arm coming down, the hand at "
      "the height of her shoulder, moving toward her chest, palm open; her laughing mouth closing into a smile, her eyes OPEN and "
      "soft. The other hand on the door frame and everything else exactly as image 1.", MUM),
]
json.dump({"jobs": jobs}, open(A.replace("projects/darwaza-hi/anim/S1/", "") + "work/jobs-b1.json" if False else "projects/darwaza-hi/anim/S1/work/jobs-b1.json", "w"), indent=1)
print(len(jobs))
