"""Codex jobs for Scene 5 v2: mouth, laugh and uncle-hand states as in-place edits of the tight crops (crops/*-1024.png).
Run: python3 make_jobs.py  ->  jobs.json  (then scripts/codex_image.py --jobs ...)"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
REL = "projects/thoda-waqt-hi/anim/S5/faces2"

KEEP_FACE = ("Square 1:1 frame. Edit this exact picture. Keep EVERYTHING identical, pixel for pixel: the same framing "
             "and size, the same head position and angle, the hair and every hair strand, the ears, the nose, the neck, "
             "the clothes, the skin colour and every skin line, the warm golden late-afternoon light and shadows, the "
             "background, the same anime cel style with clean dark ink outlines and flat cel colour; do not simplify, do "
             "not move, resize or redraw anything. ")
LIPS = (" The mouth keeps its exact place and size on the face, the corners where they are; ONE upper lip line and ONE "
        "lower lip with ONE clean contour (never a second line or a double lower lip, never two chins); the same lip "
        "and ink colours as the original; no new wrinkles; the chin outline moves only as much as the jaw needs. "
        "Eyes dry, no tears. No text, no labels.")
ONLY_MOUTH = "ONLY the mouth changes (the lips and the opening, the jaw a hair with it); the eyes and eyebrows stay EXACTLY as they are. "


def face(id_, crop, txt, eyes=False):
    pre = KEEP_FACE + ("ONLY the mouth, the cheeks right beside it and the eyes change, as written; the eyebrows stay. " if eyes
                       else ONLY_MOUTH)
    return dict(id=id_, out=f"{REL}/raw/{id_}.png", refs=[f"{REL}/crops/{crop}-1024.png"], prompt=pre + txt + LIPS)


HIM02 = "He is a young man talking warmly to his friend, eyes on the friend. "
A02 = "He is a stocky young man listening with a small closed smile, now starting to speak softly. "
LAUGH = "He is laughing with his friends, eyes shut in happy laughing crescents. "
B04 = "He is a slim young man in three-quarter profile, laughing and talking toward his friends on the left. "

JOBS = [
    face("him02-closed", "him02", HIM02 + "Mouth CLOSED, relaxed, as in a pause between two words: the lips meet in one "
         "soft dark line about the width of the original mouth, the corners very slightly up (a friendly face), no "
         "teeth, no gap; the chin a little higher than the original because the jaw is closed."),
    face("him02-slight", "him02", HIM02 + "Mouth only SLIGHTLY open, as on a soft consonant: a thin dark gap between "
         "the lips about one quarter as tall as the original opening, the lower edge of the upper teeth just visible, "
         "the same width as the original."),
    face("him02-o", "him02", HIM02 + "Mouth on the vowel 'oo' / 'o': the lips pushed slightly forward and rounded, the "
         "opening a small dark rounded oval about half as wide as the original mouth and a little taller than wide, "
         "only a hint of the upper teeth, no tongue."),
    face("him02-ee", "him02", HIM02 + "Mouth on the vowel 'ee': the lips stretched a little wider sideways than the "
         "original, the opening a narrow slit showing the upper teeth and the lower teeth close together, the jaw "
         "almost closed."),
    face("him02-smile", "him02", HIM02 + "Mouth CLOSED in a warm smile: the lips together in one dark curved line, both "
         "corners turned up, no teeth, no gap."),
    face("a02-slight", "a02", A02 + "His lips parted SLIGHTLY as when speaking softly: a thin dark gap between the "
         "lips, the edge of the upper teeth just visible, the same smile corners as the original."),
    face("a02-mid", "a02", A02 + "His mouth open a little mid-word: a small open mouth about one third as tall as it "
         "is wide, the upper teeth visible along the top, the dark inside below them, the corners still gently up."),
    face("him04-half", "him04", LAUGH + "The SAME laugh with the mouth HALF as open: the opening about half as tall as "
         "the original, the upper teeth along the top, less of the dark inside and the tongue; the eyes stay shut in "
         "the same laughing crescents, the cheeks still pushed up."),
    face("him04-smile", "him04", LAUGH + "The laugh settling into a big CLOSED-mouth smile: the lips together in one "
         "curved dark line, both corners up high, the cheeks pushed up; the eyes stay shut in the same happy crescents."),
    face("a04-half", "a04", LAUGH + "The SAME laugh with the mouth HALF as open: the opening about half as tall as the "
         "original, the upper teeth along the top, less of the dark inside and the tongue; the eyes stay shut in the "
         "same laughing crescents, the cheeks still pushed up."),
    face("a04-smile", "a04", LAUGH + "The laugh settling into a big CLOSED-mouth smile: the lips together in one curved "
         "dark line, both corners up high, the cheeks pushed up; the eyes stay shut in the same happy crescents."),
    face("b04-wide-sq", "b04", B04 + "Keep the open laughing mouth EXACTLY as it is. His eye squeezes shut in a big "
         "laugh: a happy downward-curved crescent lash line where the open eye was, the cheek pushed up a little under "
         "it, a small laugh crease at the eye's outer corner.", eyes=True),
    face("b04-half-sq", "b04", B04 + "His eye squeezed shut in a big laugh (a happy downward-curved crescent lash line "
         "where the open eye was, the cheek pushed up a little under it), and the laughing mouth HALF as open: the "
         "opening about half as tall as the original, the upper teeth along the top.", eyes=True),
    face("b04-half", "b04", B04 + "The SAME laughing face with the mouth HALF as open: the opening about half as tall as "
         "the original, the upper teeth along the top, less of the dark inside and the tongue; the eye stays open "
         "exactly as it is."),
    face("b04-smile", "b04", B04 + "His mouth CLOSED in a big warm smile: the lips together in one curved dark line, "
         "the corner up, the cheek a little up; the eye stays open exactly as it is."),
]

KEEP_HANDS = ("Square 1:1 frame. Edit this exact picture. Keep EVERYTHING identical, pixel for pixel: the same framing "
              "and size, the old tea-stall man's head, face, grey hair and moustache, his blue shirt and body, the "
              "background, the shelves, every steel cup and pot, the counter, the light and shadows, the same anime cel "
              "style with clean ink outlines; do not simplify, do not move, resize or redraw anything else. ONLY his two "
              "forearms, hands, the white towel with red stripes in them and the small steel tumbler he is wiping change, "
              "as written. Same arms (each from its own shoulder, sleeves rolled the same), five fingers on each hand, "
              "the towel the same cloth and stripes, the tumbler the same size. ")
END_H = " No text, no labels."
W2 = ("He keeps wiping: the towel hand has rubbed UP to the tumbler's rim, the cloth now wrapped over the top edge of "
      "the tumbler, the other hand turning the tumbler a little; both hands about one finger-width higher than now.")
W3 = ("He keeps wiping: the towel hand has rubbed DOWN to the bottom of the tumbler, the cloth wrapped around its base, "
      "the other hand holding the tumbler near its rim, turned a little the other way; both hands about one finger-width "
      "lower than now.")
LOW = ("He is putting the clean steel tumbler down: his hand holding the tumbler has moved halfway down toward the "
       "counter in front of him, the tumbler upright, the towel hanging from his other hand beside it.")
DOWN = ("He has just set the clean steel tumbler down: it stands upright on the counter top in front of him (next to "
        "the other cups, not overlapping them), his hand still holding it from the side, the towel hanging from his "
        "other hand just above the counter.")
for u, extra in (("unc01", ""), ("unc02", ""), ("unc04", "")):
    sts = [("w2", W2), ("w3", W3)] + ([] if u == "unc02" else [("low", LOW), ("down", DOWN)])
    for st, txt in sts:
        if u == "unc01" and st in ("w2", "w3"):
            txt = txt.replace("the small steel tumbler he is wiping", "a small steel tumbler hidden inside the towel")
        JOBS.append(dict(id=f"{u}-{st}", out=f"{REL}/raw/{u}-{st}.png", refs=[f"{REL}/crops/{u}-1024.png"],
                         prompt=KEEP_HANDS + txt + END_H))

(HERE / "jobs.json").write_text(json.dumps({"defaults": {"aspect": "1:1"}, "jobs": JOBS}, indent=1))
print(len(JOBS), "jobs")
