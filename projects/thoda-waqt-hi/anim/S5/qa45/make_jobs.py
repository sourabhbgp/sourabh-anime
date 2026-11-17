"""qa45 Codex jobs (QA B10, N7): in-place edits of S5-01 crops (crops/*-1024.png). Run: python3 make_jobs.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
REL = "projects/thoda-waqt-hi/anim/S5/qa45"
KEEP = ("Square 1:1 frame. Edit this exact picture. Keep EVERYTHING identical, pixel for pixel: the same framing and size, "
        "the clothes and every fold, the skin colour, the warm golden late-afternoon light and shadows, the background, "
        "the same anime cel style with clean dark ink outlines and flat cel colour; do not simplify, do not move, resize "
        "or redraw anything else. ")
HAND = (KEEP + "ONLY his right hand (on the left of the picture, the one with the red thread bracelet) and the small glass of "
        "tea in it change: the glass of tea is GONE completely. That hand now rests EMPTY and relaxed, palm down on the top "
        "of his thigh, fingers loosely draped over the thigh, just like his other hand resting on his other knee. Same "
        "forearm from the same elbow, the red thread bracelet on the wrist, five fingers, natural size (the same size as "
        "his other hand), clean anatomy. The khaki trousers continue where the glass was. No glass, no cup anywhere. "
        "No text, no labels.")
HEAD = (KEEP + "He is a young man sitting on a bench, about to talk to his friend who sits on HIS LEFT (the RIGHT side of "
        "the picture). ONLY his head turns, on the neck, as written; the neck, the jacket collar, the yellow t-shirt "
        "collar and the shoulders stay exactly as they are. The same face, the same messy black hair (the same spikes, "
        "rotated with the head), the same amber eyes, eyes OPEN and bright, mouth CLOSED in the same small friendly smile. "
        "No tears. No text, no labels. ")
JOBS = [
    dict(id="b01-empty", out=f"{REL}/raw/b01-empty.png", refs=[f"{REL}/crops/b01-1024.png"], prompt=HAND),
    dict(id="b01-empty2", out=f"{REL}/raw/b01-empty2.png", refs=[f"{REL}/crops/b01-1024.png"], prompt=HAND),
    dict(id="him01-t1", out=f"{REL}/raw/him01-t1.png", refs=[f"{REL}/crops/him01-1024.png"], prompt=HEAD +
         "The FIRST step of the turn: his head turned only slightly (about 20 degrees) toward the right side of the "
         "picture, the face still mostly toward us, the nose pointing a little to the right, his eyes already looking "
         "to the right toward his friend."),
    dict(id="him01-t2", out=f"{REL}/raw/him01-t2.png", refs=[f"{REL}/crops/him01-1024.png"], prompt=HEAD +
         "The turn finished: his head in three-quarter view turned toward the right side of the picture (about 45 "
         "degrees), we see more of his left cheek and his left ear, the far side of the face narrower, the nose "
         "pointing to the right, his eyes on his friend to the right."),
]
(HERE / "jobs.json").write_text(json.dumps(dict(defaults=dict(aspect="1:1"), jobs=JOBS), indent=1))
print(len(JOBS), "jobs")
