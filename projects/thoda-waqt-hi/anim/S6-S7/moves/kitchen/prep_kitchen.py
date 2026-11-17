"""Scene 7 kitchen moves (worker kvid): P1>P2 (reach+tap), P2>P3 (to the mouth). Crop around arms/hands/ladle from the
1080x1920 finals, model 960x960, 2 seeds each, H100 parallel.  python prep_kitchen.py -> kitchen/in/*, kitchen/run.json"""
import json
from pathlib import Path
from PIL import Image
HERE = Path(__file__).resolve().parent
FR = HERE.parents[1] / "kitchen" / "frames"
CROP = (150, 500, 1014, 1364)      # 864x864 plate px: both heads, arms, kadhai, counter top
SIZE = (960, 960)
STYLE = "2D anime, hand-drawn cel animation, a warm Indian home kitchen at night. "
SET = ("A young man with spiky black hair in an open blue denim jacket, navy t-shirt and black shorts sits ON the black "
       "granite counter top; beside him on the counter is one two-burner gas stove with one black kadhai of fried "
       "potatoes and one steel saucepan. His mother in a teal sari with a yellow blouse and a long braid stands on the "
       "floor at the stove, her right hand holding a long steel ladle by its handle, her left hand flat on the granite "
       "counter top. ")
PHYS = (" His left hand stays flat on the counter top. Her head stays upright, her left hand stays flat on the counter. "
        "The ladle is always in her right hand. One right hand, five fingers, nothing passes through the counter, the "
        "stove, the kadhai or the other person. Their bodies stay sitting and standing where they are. Locked static "
        "camera, no zoom, no pan. The background stays still. aesthetic score: 6.0. motion score: 3.0. "
        "There is no text in the video.")
MOVES = {
    "reach": dict(first="P1", last="P2", prompt=STYLE + SET + "He has both palms raised beside his face; he lowers his "
                  "left hand flat onto the counter top and brings his RIGHT hand down and forward over the stove into "
                  "the kadhai, pinching one fried potato between his fingers. His mother lifts the ladle out of the "
                  "kadhai and taps the back of his right wrist with the ladle's bowl. Playful, light, quick." + PHYS),
    "bite": dict(first="P2", last="P3", prompt=STYLE + SET + "Holding one fried potato in his RIGHT hand, he pulls "
                 "the same right hand back from the kadhai and lifts it up to his mouth, biting the potato. His mother "
                 "lowers the ladle back into the kadhai, her right hand stays on the ladle handle, laughing." + PHYS),
}
SEEDS = (4096, 777)
if __name__ == "__main__":
    clips = []
    for k, mv in MOVES.items():
        for end in ("first", "last"):
            Image.open(FR / f"{mv[end]}.png").convert("RGB").crop(CROP).resize(SIZE, Image.LANCZOS).save(
                HERE / "in" / f"{k}-{end}.png")
        for s in SEEDS:
            clips.append(dict(name=f"kitchen-{k}-h100-s{s}", image=f"kitchen/in/{k}-first.png",
                              last=f"kitchen/in/{k}-last.png", frames=33, seed=s, width=SIZE[0], height=SIZE[1],
                              prompt=mv["prompt"]))
    (HERE / "in" / "crops.json").write_text(json.dumps(dict(crop=CROP, size=SIZE, moves={k: [m["first"], m["last"]]
                                                                                         for k, m in MOVES.items()})))
    (HERE / "run.json").write_text(json.dumps(dict(width=960, height=960, steps=8, shift=5.0, guide=1.0, frames=33,
                                                   clips=clips), indent=1))
    print(len(clips), "clips")
