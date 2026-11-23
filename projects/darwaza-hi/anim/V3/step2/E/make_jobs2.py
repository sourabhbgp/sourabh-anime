"""builder3 Codex jobs, round 2: E3-03 on the redrawn layers (the plate push in b, the palm-down reach in c, the
mouths on c2's small face). Run after prep_e.py has re-cut the work copies from the new frames. Writes jobs-2.json."""
import json
from pathlib import Path
from make_jobs import R, KEEP, MUM, END, mouth, edit
HERE = Path(__file__).resolve().parent
TABLE = ("She sits at the dining table at dusk in her faded pink saree with a maroon blouse, gold-rimmed glasses, warm "
         "low sunlight through the window, steel dishes on a lace mat. ")
J = [
    edit("E3-03-q1", "e33-q1", ["E3-03b", "E3-03b2"], TABLE + "her right arm is one third of the way from image 1 to "
         "image 2: the hand has left its resting place and moves forward over the table toward the small steel plate "
         "with the roti, the forearm lifting a little. The plate itself exactly where image 1 has it. Her face, smile, "
         "glasses, hair, the dishes and the room exactly as image 1."),
    edit("E3-03-q2", "e33-q2", ["E3-03b", "E3-03b2"], TABLE + "her right arm is two thirds of the way from image 1 to "
         "image 2: the hand reaching out over the table, fingers just about to touch the rim of the small steel plate "
         "with the roti. The plate itself exactly where image 1 has it. Her face, smile, glasses, hair, the dishes and "
         "the room exactly as image 1."),
    edit("E3-03-r1", "e33-r1", ["E3-03c-crop", "E3-03c2-crop"], TABLE + "her right hand is halfway from image 1 to image "
         "2: lifting off the rim of the plate and moving forward, the palm turning down, the arm stretching out toward "
         "the empty chair. The plate and every dish exactly as image 1. Her face, glasses and hair exactly as image 1."),
    mouth("e33c", "An old mother smiling, gentle and warm, gesturing to her son to keep eating,",
          "Bajne do, beta. Tum khao."),
]
json.dump({"jobs": J}, open(HERE / "jobs-2.json", "w"), indent=1)
print(len(J), "jobs")
