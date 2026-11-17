"""S6-S7 moves (worker moves67): the video model's inputs for all 5 moves, ONE batched run (Sourabh: batch, A100 first).
Each move = a plate crop around the moving parts (plate px), scaled to the model size (multiples of 16), first frame and
(where there is an approved end plate) last frame. Faces are never taken from the model (see composite.py).
  python prep.py [run1|run2]   (.venv-parler)  -> in/<move>-first.png / -last.png, in/crops.json, runs/<run>.json
"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
PROJ = HERE.parents[2]
FR = PROJ / "board" / "frames"
PW, PH = 941, 1672

STYLE = "2D anime, hand-drawn cel animation, Indian home, "
TAIL = (" Locked static camera, no zoom, no pan. The background stays still, nothing else moves. aesthetic score: 6.0."
        " motion score: 3.0. There is no text in the video.")

# move: first plate, last plate (None = image-to-video from the first only; "reverse" = generated from the END plate
# moving away from it, played backwards so it lands exactly on the plate), crop (x0, y0, x1, y1), model size, frames
MOVES = {
    "walk": dict(first="S6-01a", last="S6-01b", crop=(60, 480, 700, 1440), size=(768, 1152), frames=41,
                 prompt=STYLE + "night after rain, a high view of a wet shining lane beside a small house with a black "
                 "iron gate and a porch lamp. A young man with spiky black hair, an open blue denim jacket with rolled "
                 "mustard-yellow cuffs, a navy t-shirt, black shorts and white flip-flops walks calmly up the wet lane "
                 "toward the gate, two unhurried steps, his reflection in the wet road moving with him; he reaches the "
                 "gate and pushes it open with his right hand, his back now to us. Natural weighted walk, feet planted, "
                 "no sliding."),
    "feet": dict(first="S6-02", last=None, crop=(80, 0, 880, 1200), size=(768, 1152), frames=33,
                 prompt=STYLE + "night, a low shot from inside a home at the front door threshold, the wet porch, the "
                 "gate and the rainy lane behind. A young man's legs in black shorts: his left foot is already bare on "
                 "the doormat; he lifts his right foot out of the white flip-flop, leaving it on the mat, and steps "
                 "forward barefoot onto the cream floor tiles toward us, then his left foot follows. Slow, tired, "
                 "weighted steps."),
    "turn": dict(first="S6-04b", last="S6-04c", crop=(0, 0, 940, 1672), size=(768, 1360), frames=33,
                 prompt=STYLE + "warm hallway at night, a medium close shot of a smiling young man with spiky black "
                 "hair, an open blue denim jacket with rolled mustard-yellow cuffs and a navy t-shirt. He stands "
                 "looking to the right toward the kitchen, then turns his body to the right and walks forward toward "
                 "the kitchen, his right arm swinging naturally. Smooth, natural body turn."),
    "reach": dict(first="S7-01a", last="S7-01b", crop=(60, 380, 940, 1260), size=(960, 960), frames=33,
                  prompt=STYLE + "a warm kitchen at night. A young man in an open blue denim jacket sits on the kitchen "
                  "counter with both palms raised; he lowers his left hand onto the counter edge and leans to reach "
                  "his right hand toward the kadhai on the gas stove to pick a fried snack; his mother at the stove, "
                  "in a teal sari and yellow blouse, swings her steel ladle and taps the back of his hand with it. "
                  "Playful, light, quick hand movement. Their bodies stay seated and standing where they are."),
    "lean": dict(first="S7-03a", last="reverse", crop=(200, 450, 840, 1090), size=(960, 960), frames=33,
                 prompt=STYLE + "a warm kitchen at night. A young man in an open blue denim jacket sits on the kitchen "
                 "counter laughing; his mother in a teal sari and yellow blouse stands beside him with her head "
                 "resting on his shoulder, laughing with her eyes closed. She slowly lifts her head off his shoulder "
                 "and stands upright beside him, still laughing. Gentle, slow, weighted movement of her head and "
                 "shoulders only; he stays sitting still."),
}
SEEDS = {"run1": (4096, 1234)}


def plate(name):
    a = np.asarray(Image.open(FR / f"{name}.png").convert("RGB"))[:PH, :PW]
    return np.pad(a, ((0, PH - a.shape[0]), (0, PW - a.shape[1]), (0, 0)), mode="edge")


def crop(name, mv):
    x0, y0, x1, y1 = mv["crop"]
    return Image.fromarray(plate(name)[y0:y1, x0:x1]).resize(mv["size"], Image.LANCZOS)


if __name__ == "__main__":
    run = sys.argv[1] if len(sys.argv) > 1 else "run1"
    clips = []
    for k, mv in MOVES.items():
        x0, y0, x1, y1 = mv["crop"]
        assert abs((x1 - x0) / (y1 - y0) - mv["size"][0] / mv["size"][1]) < 0.02, k
        crop(mv["first"], mv).save(HERE / "in" / f"{k}-first.png")
        if mv["last"] not in (None, "reverse"):
            crop(mv["last"], mv).save(HERE / "in" / f"{k}-last.png")
        for s in SEEDS[run]:
            c = dict(name=f"{k}-{run}-s{s}", image=f"in/{k}-first.png", frames=mv["frames"], seed=s,
                     width=mv["size"][0], height=mv["size"][1], prompt=mv["prompt"] + TAIL)
            if mv["last"] not in (None, "reverse"):
                c["last"] = f"in/{k}-last.png"
            clips.append(c)
    (HERE / "in" / "crops.json").write_text(json.dumps({k: {kk: v[kk] for kk in ("first", "last", "crop", "size", "frames")}
                                                         for k, v in MOVES.items()}, indent=1))
    (HERE / "runs" / f"{run}.json").write_text(json.dumps(dict(width=960, height=960, steps=8, shift=5.0, guide=1.0,
                                                               frames=33, clips=clips), indent=1))
    print(len(clips), "clips ->", f"runs/{run}.json")
