"""kalign (handover method): P1 > P2-reg (reach + tap), P2-reg > P3-reg (to the mouth) on the REGISTERED plates.
Crop = only the moving parts (his arms/hands, kadhai, her ladle arm; chins at the top edge), 41 frames, 3 seeds, H100.
  python prep_align.py -> kitchen/in/a-*.png, in/crops-aligned.json, run-aligned.json"""
import json
from pathlib import Path
from PIL import Image
import prep_kitchen as PK
HERE = Path(__file__).resolve().parent
FR = HERE.parents[1] / "kitchen" / "frames"
CROP = (170, 640, 890, 1600)       # 720x960 plate px (1080 wide): his head (he leans in P2) down to his feet (no seam across the legs), arms, kadhai, ladle arm
SIZE = (720, 960)
MOVES = {"reach": ("P1", "P2-reg"), "bite": ("P2-reg", "P3-reg")}
SEEDS = (1234, 777)
clips = []
for k, (a, b) in MOVES.items():
    for end, nm in (("first", a), ("last", b)):
        Image.open(FR / f"{nm}.png").convert("RGB").crop(CROP).resize(SIZE, Image.LANCZOS).save(HERE / "in" / f"a-{k}-{end}.png")
    for s in SEEDS:
        clips.append(dict(name=f"kal2-{k}-s{s}", image=f"kitchen/in/a-{k}-first.png", last=f"kitchen/in/a-{k}-last.png",
                          frames=41, seed=s, width=SIZE[0], height=SIZE[1], prompt=PK.MOVES[k]["prompt"]))
(HERE / "in" / "crops-aligned.json").write_text(json.dumps(dict(crop=CROP, size=SIZE, moves=MOVES)))
(HERE / "run-aligned.json").write_text(json.dumps(dict(width=SIZE[0], height=SIZE[1], steps=8, shift=5.0, guide=1.0,
                                                       frames=41, clips=clips), indent=1))
print(len(clips), "clips")
