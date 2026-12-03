# Shared prompt blocks for the ep 02 board (art agent, 2026-11-27)
B = "projects/chhota-sourabh/ep02-barber/board"
F = B + "/frames/"
MASTER = "brand/characters/chhota-sourabh/master.png"
C1 = F + "S0-boy-barber.png"
C3 = F + "S0-barber.png"
P1 = F + "S0-brush.png"
PROPS = F + "S0-props.png"

STYLE = ("Style: the same illustrated anime style as the attached references: clean dark ink outlines, flat cel colour "
         "with one or two shade tones, soft simple shading, simplified detail, never painterly, never photo-real. "
         "A 9:16 vertical storyboard frame, final colour. Light: warm soft morning daylight from the open shop front "
         "on the picture-left, cool tube light from above. ")

BOY = ("THE BOY: Chhota Sourabh, the 4-year-old boy from the attached character master and barber-look sheet (same face, same "
       "hair, same eyes). Mid-haircut hair: messy spiky black hair on top with the one fringe strand hanging between his "
       "eyes, the sides above the ears already cut shorter. An off-white barber cape tied snug at his neck covers his whole "
       "body; both his hands are hidden under the cape, no hand of his is visible. Cut hair on his face exactly as the "
       "barber-look sheet's front close-ups: short black curved clippings, each a third to half an eye long, irregular in "
       "length and curve, in loose uneven groups, some crossed in pairs, on the nose bridge, the nose tip, both cheeks, "
       "the forehead under the fringe, the upper lip and the chin, a few sticking out past the outline of the cheeks and "
       "the nose so they read as hair; never dots, never even rows, none on the eyes or lashes. More than 15 clippings "
       "lie on the cape's shoulders and chest. ")

def guards(tears="dry", mouth=True):
    g = ("Age: about 4 years old, round soft cheeks, small nose and mouth, the same face as the master. Eyes: his RIGHT "
         "eye gold (#EAA81A, on the picture-left when he faces us), his LEFT eye brown (#663928). ")
    if tears == "dry":
        g += "Eyes dry, no tears, no wet streaks or shine on the cheeks. "
    else:
        g += ("Eyes glassy: one thin wet shine along each lower lash line, thin, never thicker; no tear drop, nothing "
              "running, cheeks dry. ")
    if mouth:
        g += "Mouth closed, lips pressed together, no pout, no lips pushed forward. "
    g += "No sweat drops, no blush lines added, no veins, no sparkles. "
    return g

BARBER = ("THE BARBER: seen only as hands, forearms and shirt, never his face, chin, jaw or neck; if his body shows, the top "
          "of the frame cuts him at or below the collarbone. Pale blue small-check half-sleeve shirt as in the attached "
          "barber sheet, comb in the shirt pocket. A steel kada and a red thread on his LEFT wrist only, no watch; his "
          "right wrist is bare. Five fingers on every visible hand. Every touch on the boy is gentle fingertips or a flat "
          "palm, never a grip. ")

BRUSH = ("THE NECK BRUSH exactly as the attached brush sheet: a round fluffy white bristle dome about the width of an "
         "adult palm (about one and a fifth times the width of its red handle's top collar, never bigger than the hand "
         "that holds it), a short glossy bright red handle, a round flat red base. ")

NOTEXT = "No readable words, letters, numbers, labels or logos anywhere. No speech bubbles, no motion lines, no text."
