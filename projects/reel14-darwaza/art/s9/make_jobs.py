import json, sys
B = "projects/reel14-darwaza/board"
F = B + "/frames/"
STYLE = ("Draw in exactly the 2D Japanese TV-anime style of the references: clean dark ink outlines, flat cel colour, "
         "one or two soft shade tones, simplified background detail; never 3D, never photoreal, never painterly.")
BETA = ("THE MAN = our lead at about 45 (the character sheet attached): the SAME face, spiky black hair with clear "
        "GREY at both temples, fine lines at the outer eye corners, clean-shaven; his RIGHT eye (on PICTURE LEFT when he "
        "faces us) is GOLD/YELLOW, his left eye (picture right) is BROWN, never swapped. Under the eyes only very soft "
        "warm-brown shading, NEVER black lines, NEVER dark patches. Clothes: charcoal grey crew-neck sweater, MUSTARD "
        "YELLOW shirt collar points out over the sweater neck and mustard cuffs at the wrists (the mustard must read at "
        "phone size), dark trousers, plain dark watch on his LEFT wrist. Props: a plain black smartphone held in his LEFT "
        "hand against his LEFT ear (picture RIGHT), the phone's BACK to the camera, fingers around it, screen against his "
        "cheek; a thin closed SILVER laptop (no logo) tucked under his RIGHT arm (picture LEFT) against his side, his right "
        "hand under its bottom edge. Average build, ordinary adult proportions, head about a third of shoulder width.")
OFFICE = ("SETTING = the glass office corridor by day (the place image): standing eye height, looking straight down the "
          "corridor: the tall window wall with softly falling snow and a pale snowy city at PICTURE LEFT, the glass "
          "meeting-room walls with steel frames at PICTURE RIGHT, ceiling light panels and grey carpet tiles converging "
          "to the far end; cold white overcast daylight from the window wall (picture left) lights the left side of "
          "him. Nothing readable, no logos, no text.")
NOTEXT = " No text, no letters, no labels, no logos anywhere."
sheet = F + "S0-beta45.png"; lead = "projects/thoda-waqt-hi/board/frames/S0-lead.png"; s5 = F + "S5-03a.png"
office = F + "S0-office-day.png"; coll = F + "S0-colleague45.png"

def job(i, prompt, refs, note):
    return {"id": i, "out": F + i + ".png", "aspect": "9:16", "refs": refs, "note": note, "prompt": prompt + NOTEXT}

def edit(i, base, change, note, extra=None):
    p = ("Portrait 9:16. EDIT image 1. Keep EVERYTHING in image 1 pixel-identical (the same camera, framing, "
         "background, light, clothes, colours, hair, props, head size and position) and change ONLY: " + change +
         " Same anime style as image 1. Any gold eye stays where it is; "
         "under the eyes only soft warm-brown shading, never black lines.")
    return job(i, p, [F + base + ".png"] + (extra or []), note)

W = {}
W[1] = [
 job("S9-01a", "Portrait 9:16 frame. " + STYLE + " " + OFFICE + " Vertical crop with the corridor's vanishing point "
     "just above the centre; the window wall fills the left fifth, the meeting-room glass the right fifth. " + BETA +
     " SHOT: medium shot. He WALKS toward us down the middle of the corridor, about 2 m from the camera, body square "
     "to the lens, mid-stride with his LEFT leg forward (heel down) and his right leg behind, shoulders counter-turned "
     "a little (right shoulder slightly forward). Framing numbers: the top of his hair about 20% from the top of the "
     "frame, his eyes about 28% from the top, his waist about 72% down, the bottom edge cuts his thighs; his head in "
     "the horizontal centre; about 18% of ceiling above his head. FACE: a busy, easy, half-present look: brows level "
     "and relaxed, eyes open looking ahead down the corridor just past the camera (not into the lens), lips CLOSED "
     "with a faint easy smile, an ordinary busy man taking a quick call between meetings; strong and calm, never cocky.",
     [office, sheet, lead, s5], "01a: walking toward us, LEFT leg forward, phone LEFT ear, laptop RIGHT arm, mouth closed"),
 job("S9-04a", "Portrait 9:16 frame. " + STYLE + " " + BETA + " SHOT: CLOSE-UP of his head and shoulders, standing "
     "eye height, his face turned THREE-QUARTER toward PICTURE LEFT (as in the scene-5 frame attached: gold right eye at "
     "picture left, the phone and his left hand at his left ear at picture RIGHT of his face, the back of the phone to "
     "camera, watch and mustard cuff at the wrist). His face about 45% of the frame WIDTH, his eyes about 33% from the "
     "top of the frame, the top of his hair about 12% from the top, the bottom edge at mid-chest (mustard collar on the "
     "charcoal sweater clearly visible); the face in the horizontal centre. The laptop is out of frame. BACKGROUND: the "
     "glass office corridor of the place image, soft and out of focus (long-lens look): pale white window light and "
     "faint snow at picture left, blurred glass walls and light panels behind him. Cold white daylight from picture "
     "left. FACE (stunned, he has just realised): brows lifted a little, eyes open wide and still, looking at nothing "
     "past the camera to picture left, lips CLOSED, mouth flat, jaw still; no smile; eyes dry, no tears, no shine on "
     "the cheeks, no red. Strong, honest man frozen by a thought, not weak, not cocky.",
     [sheet, lead, s5, office], "04a: close-up, three-quarter to picture left, phone at LEFT ear (picture right), stunned, mouth closed"),
 job("S9-05", "Portrait 9:16 frame. " + STYLE + " SETTING = the same glass office corridor by day (the place image), "
     "standing eye height, the camera now NEAR the first meeting room's glass door: the window wall with falling snow "
     "and the pale city at picture LEFT behind him, the corridor running away behind him, the near meeting room's "
     "tall GLASS DOOR (steel frame, long vertical bar handle) at picture RIGHT, swung OPEN toward the corridor, the lit "
     "meeting room (table, chairs) visible through it. TWO MEN, true scale, both standing on the carpet at about the "
     "same distance from the camera, each full figure about 58% of the frame height (heads about 22% from the top, feet "
     "about 80% down), about 2 m apart. AT PICTURE LEFT OF CENTRE: " + BETA + " He stands STILL in the corridor, feet "
     "together, body three-quarter toward the camera, the phone still at his left ear, the laptop still under his "
     "right arm, his face blank, eyes on nothing in the middle distance, lips closed; no tears. AT PICTURE RIGHT: the "
     "colleague (the second character sheet, the SAME man at about 45: greying side-parted hair, navy blazer, light "
     "blue shirt, blank white lanyard card, silver watch on his left wrist, dark trousers, brown shoes), standing in "
     "the open doorway in PROFILE facing PICTURE LEFT toward our man, one arm out with his hand flat on the open glass "
     "door holding it open, his other hand at his side; a patient, polite look (we're starting). About 18% of floor in "
     "front of their feet. Faces clear of the right edge (the colleague's face at least 15% in from the right edge).",
     [office, sheet, coll, lead], "05: colleague holds the meeting door open (picture right), Beta still at picture left of centre, phone at ear"),
]
W[2] = [
 edit("S9-01b", "S9-01a", "his walk moves on half a step to the PASSING position: his legs come together under his body "
      "(left leg straight, right leg swinging forward past it), his whole body and head about 1% of the frame height "
      "HIGHER than in image 1, shoulders square to the camera. Face, phone at his left ear, laptop under his right arm "
      "and the expression unchanged.", "01b: passing position, body 1% higher"),
 edit("S9-01c", "S9-01a", "his walk moves on one step to the opposite CONTACT: now his RIGHT leg is forward (heel down) "
      "and his left leg behind, shoulders counter-turned the other way (left shoulder slightly forward). Head height the "
      "same as image 1. Face, phone at his left ear, laptop under his right arm and the expression unchanged.",
      "01c: RIGHT leg contact, shoulders counter-turned"),
 edit("S9-01d", "S9-01a", "his walk moves to the PASSING position after a right step: his legs come together under his "
      "body (right leg straight, left leg swinging forward past it), his whole body and head about 1% of the frame "
      "height HIGHER than in image 1, shoulders square. Face, phone at his left ear, laptop under his right arm and the "
      "expression unchanged.", "01d: passing position, body 1% higher"),
 job("S9-03a", "Portrait 9:16. Image 1 is our frame of this corridor and this man. Redraw the SAME shot ONE STEP "
     "CLOSER: the same camera position, height and corridor view as image 1, the same light, snow and colours; he has "
     "walked one step nearer, so he is a little bigger: the top of his hair about 15% from the top of the frame, his "
     "eyes about 24% from the top, his waist about 78% down, the bottom edge cuts his upper thighs, head in the "
     "horizontal centre. " + BETA + " POSE: still walking but SLOWING: a shorter step, his RIGHT leg forward, less "
     "shoulder swing. FACE: listening to the phone, his easy smile FADING: lips closed, the corners nearly level, "
     "brows starting to lift a little at the inner ends, eyes still ahead. Same anime style as image 1.",
     [F + "S9-01a.png", sheet, lead], "03a: a step closer (~62%), slowing step, smile fading"),
 edit("S9-04b", "S9-04a", "his MOUTH only: lips slightly parted in a SMALL open shape, saying a quiet, slow word "
      "(\"...Mummy?\"), teeth barely visible; jaw dropped only a little. Eyes, brows and everything else unchanged.",
      "04b: 04a mouth small open ('...Mummy?')"),
 edit("S9-04c", "S9-04a", "the EYES, BROWS and MOUTH only: inner ends of both brows lifted and drawn together (hurt), "
      "eyes open and GLASSY: a light wet shine along the lower lids, slightly larger catchlights, lightly filled, NO "
      "tear drop, NO tear line on the cheek, no red rims, no red under the eyes; lips slightly parted, corners a touch "
      "down. Head, hair, phone and everything else unchanged.", "04c: brows up together, lips parted, eyes glassy lightly filled"),
]
W[3] = [
 edit("S9-03b", "S9-03a", "his last SLOWING step: legs nearly together, his left leg just landing beside the right, "
      "almost no shoulder swing, body upright. FACE: the smile GONE, lips closed and flat, brows lifted a little more at "
      "the inner ends, eyes starting to drift off to the middle distance (picture left of the lens).",
      "03b: last slowing step, smile gone"),
 edit("S9-04d", "S9-04c", "the EYES and MOUTH only: the eyes a little MORE filled (the wet shine along the lower lids "
      "slightly thicker and brighter, still NO tear drop and NO tear line on the cheek, no red), the lips now CLOSED and "
      "pressed lightly, corners down a touch. Brows as image 1. Head, phone and everything else unchanged.",
      "04d: 04c with eyes a little more filled, mouth closed"),
]
W[4] = [
 edit("S9-03c", "S9-03b", "he has STOPPED: standing still, feet together (legs straight and together under him), "
      "shoulders still. FACE: smile gone, brows up at the inner ends, eyes off the corridor to the middle distance "
      "(looking at nothing, picture left of the lens), lips closed or barely parted. Phone still at his left ear, laptop "
      "still under his right arm.", "03c: stopped, eyes to the middle distance, brows up"),
]

hall = F + "S0-hall-old.png"; mum = F + "S0-mummy68-bump.png"; s506 = F + "S5-06.png"; shoes = F + "S0-shoes-dusty.png"
W[5] = [
 job("S9-02a", "Portrait 9:16 frame. " + STYLE + " SETTING = the same home hall as the wide place image (old era: dull "
     "worn walls, tiled floor), seen as in the scene-5 frame attached (camera on the window-wall side, looking across "
     "the hall toward the FRONT DOOR at picture LEFT), but CLOSER on her: warm low late-afternoon light from the window "
     "behind the camera at picture right, soft warm glow on her face. Behind her at PICTURE LEFT, soft (slightly out "
     "of focus) but readable: the front door SHUT, and on the floor right by the door the TINY black child's school "
     "shoes (the prop sheet) set neatly side by side, dusty and dull, waiting. No other shoes near them. THE WOMAN = "
     "the old mother at about 68 (the character sheet): the SAME face, thin WHITE hair gathered into a loose low BUN "
     "(a few loose strands), age lines, a red swollen BUMP on her LEFT forehead above her left brow; faded rose-pink "
     "cotton saree with a maroon border over her shoulder, maroon blouse; a widow: no sindoor, no bindi. She sits in her "
     "worn plastic chair. POSE: chest-up medium close-up, her body and face turned THREE-QUARTER toward PICTURE LEFT "
     "(toward the door), so her LEFT cheek and the bump on her left forehead are toward us; her face at picture right "
     "of centre, about 35% of the frame WIDTH, her eyes about 33% from the top. Her RIGHT hand holds a small black "
     "KEYPAD mobile to her RIGHT ear on the far side: only her fingers and the phone's edge show past her cheek at the "
     "picture-left side of her face. FACE: the HAPPIEST face of the story: brows lifted at both ends, eyes OPEN, bright "
     "and shining with clear catchlights, lower lids pushed up by the smile, a WIDE warm open smile, mouth OPEN mid-word "
     "(calling 'Beta!'), teeth showing a little; cheeks lifted; eyes dry, no tears, no red, no blush. Her face clear of "
     "the right edge (at least 15% in).",
     [hall, mum, s506, shoes], "02a: Mummy 68 MCU, brightest smile, mouth open, keypad phone at RIGHT ear, shut door + tiny shoes soft at picture left"),
]
W[6] = [
 edit("S9-02b", "S9-02a", "her MOUTH only: the same wide warm smile but with the lips CLOSED (a closed wide smile, "
      "corners up, cheeks still lifted). Eyes, brows, bump, phone and everything else unchanged.",
      "02b: 02a mouth closed wide smile (lip flap pair)"),
]

n = int(sys.argv[1])
json.dump({"board": B, "jobs": W[n]}, open(f"projects/reel14-darwaza/art/s9/jobs-w{n}.json", "w"), indent=1)
print(len(W[n]), "jobs in wave", n)
