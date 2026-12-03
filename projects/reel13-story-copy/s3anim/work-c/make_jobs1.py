"""Agent C Scene 3 batch 1: 01 flames, knob hand, head turn, door in-betweens; 06 Maa closed mouth, boy eyes,
her arm (low, rising, touch), thumb stroke, a motion guide sheet."""
import json
P = "projects/reel13-story-copy"
WC = f"{P}/s3anim/work-c"
C = lambda n: f"{WC}/crops/{n}.png"
R = lambda n: f"{WC}/raw/{n}.png"
FR = lambda n: f"{P}/board/frames/S3-{n}.png"
G = ("Image 1 is a crop of an approved frame of our anime short. Return the SAME image edited in place: identical "
     "camera, framing, crop, scale, colours, lighting, outlines, line style and every detail, except the change below. "
     "Change ONLY: {c} Everything else stays exactly as in image 1 (do not move, redraw, restyle or recolour anything "
     "else). Dim, matte, nothing shiny. No text.")
GF = G.replace("a crop of ", "")
jobs = []


def J(id_, out, refs, prompt, aspect):
    jobs.append({"id": id_, "prompt": prompt, "refs": refs, "out": out, "aspect": aspect})


KEEPF = ("The frying pan, the burnt roti in it, the burner grate, the stove body, the knobs, the tiles, the wall and "
         "the steam stay exactly as they are. ")
J("01-f2", R("f2"), [C("01flame")], G.format(c=(
  "the blue gas flame under the pan only: another moment of the same live high flame: the flame tongues flicker into "
  "different shapes, some tongues lean to the left, a few taller and thinner, a few shorter, a small split in one "
  "tongue; overall the same height, same blue colour and same brightness. ") + KEEPF), "1:1")
J("01-f3", R("f3"), [C("01flame")], G.format(c=(
  "the blue gas flame under the pan only: another moment of the same live high flame: the flame tongues flicker into "
  "different shapes, the tongues lean a little to the right and curl, two tongues merge into one wider tongue, one "
  "tongue on the right is taller; overall the same height, same blue colour and same brightness. ") + KEEPF), "1:1")
J("01-d1", R("d1"), [C("01flame")], G.format(c=(
  "the blue gas flame under the pan only: the gas is being turned down: the flame is now about TWO THIRDS of its "
  "height, the tongues shorter and a little thinner, still blue, slightly less bright. ") + KEEPF), "1:1")
J("01-d2", R("d2"), [C("01flame")], G.format(c=(
  "the blue gas flame under the pan only: the gas is being turned down: the flame is now about ONE THIRD of its "
  "height, short small blue tongues around the burner under the pan, dimmer. ") + KEEPF), "1:1")
J("01-l1", R("l1"), [C("01flame")], G.format(c=(
  "the blue gas flame under the pan only: the gas is turned LOW: only a ring of small short blue flame tips around "
  "the burner just under the pan (about a fifth of the old height), dimmer blue; the tall tongues are gone. ") + KEEPF),
  "1:1")
J("01-l2", R("l2"), [C("01flame")], G.format(c=(
  "the blue gas flame under the pan only: the gas is turned LOW: only a ring of small short blue flame tips around "
  "the burner just under the pan (about a fifth of the old height), dimmer blue, the little tips leaning slightly "
  "left; the tall tongues are gone. ") + KEEPF), "1:1")
KEEPH = ("Her hand stays on the knob, five fingers, same size, the green and red glass bangles on her wrist unchanged; "
         "the stove, the flame and her saree stay exactly as they are. ")
J("01-k1", R("k1"), [C("01hand")], G.format(c=(
  "her right hand on the stove knob only: she turns the knob down: her wrist rotates a little (about 30 degrees) "
  "anticlockwise, the fingers still gripping the knob, the knob turned with them. ") + KEEPH), "1:1")
J("01-k2", R("k2"), [C("01hand")], G.format(c=(
  "her right hand on the stove knob only: she has turned the knob down: her wrist rotated further (about 60 degrees) "
  "anticlockwise, thumb now on top of the knob, fingers still gripping the knob, the knob turned with them. ") + KEEPH),
  "1:1")
KEEPHD = ("Same face, same cloudy white blind eyes with no focus (looking at nothing), same nose, mouth, hair, grey "
          "streak, red sindoor, braid and blouse; the window, wall, stove and steam do not change. ")
J("01-h1", R("h1"), [C("01head")], G.format(c=(
  "the woman's head and neck only: her head turns a LITTLE toward the picture-left (toward a sound behind her at the "
  "door), a small turn of about 10 degrees, her head comes up very slightly from looking down at the stove. ") + KEEPHD),
  "1:1")
J("01-h2", R("h2"), [C("01head")], G.format(c=(
  "the woman's head and neck only: her head turns toward the picture-left (toward a sound behind her at the door), a "
  "turn of about 20 degrees, her head comes up slightly from looking down at the stove, her face still mostly in "
  "profile. ") + KEEPHD), "1:1")
KEEPD = ("The wall, the floor, the window, the curtain and everything right of the door stay exactly as in image 1. ")
J("01-crack", R("crack"), [C("01door"), C("01door-b")], G.format(c=(
  "the wooden door on the left only: it starts to open INTO the room (image 2 shows it fully open): it is open just a "
  "crack, its free edge swung a short way into the room on the same hinges, a thin vertical strip of cold blue rainy "
  "night light shows in the gap, and a thin wedge of blue light falls on the floor in front of the door. ") + KEEPD),
  "9:16")
J("01-half", R("half"), [C("01door"), C("01door-b")], G.format(c=(
  "the wooden door on the left only: it is HALF open into the room, halfway between image 1 (closed) and image 2 "
  "(open), swung on the same hinges; through the gap the cold blue rainy night shows and the dim shape of the same "
  "boy from image 2 standing in the doorway, partly hidden behind the door; a wedge of blue light on the floor, "
  "smaller than in image 2. ") + KEEPD), "9:16")

KEEPM = ("Keep her eyes (cloudy white, looking past, unfocused), eyebrows, nose, hair, face outline, jaw, chin and "
         "line weight exactly as they are. ")
CL = ("the woman's mouth only: her mouth is now CLOSED in a warm, gentle, soft smile: lips together, no teeth, no "
      "opening, the corners turned up softly, a small mouth at the scale of her face; where the open mouth was is now "
      "her skin (same warm skin, same shading). ")
for v in "ab":
    J(f"06-closed{v}", R(f"closed{v}"), [C("06maa")], G.format(c=CL + KEEPM), "1:1")
KEEPB = ("Keep his eyebrow, hair, ear, nose, lips, face outline and her hand on his cheek exactly as they are. Eyes "
         "dry, no tears, no wetness. ")
J("06-bhalf", R("bhalf"), [C("06boy")], G.format(c=(
  "the boy's eye only: his upper eyelid comes down slowly to HALF, covering the top half of the brown iris, the lashes "
  "along the lid edge, a soft calm look. ") + KEEPB), "1:1")
J("06-bclosed", R("bclosed"), [C("06boy")], G.format(c=(
  "the boy's eye only: his eye is gently CLOSED, leaning into his mother's hand, a calm curved lash line curving "
  "down, peaceful, same eye width and place. ") + KEEPB), "1:1")
J("06-thumb", R("thumb"), [C("06boy")], G.format(c=(
  "the woman's hand on the boy's cheek only: her thumb strokes his cheek: the thumb has slid a little forward along "
  "his cheek toward his nose (about the width of the thumb tip), the fingers behind his ear unchanged. Keep the boy's "
  "face, eye, ear, hair exactly as they are. Five fingers. ")), "1:1")

ARM = ("The woman is blind: her cloudy white eyes look past the boy, never at him. Keep her face, eyes, mouth, hair, "
       "braid, saree, her shoulder and torso, her left hand at the lower right, the boy (his face, eye, hair, ear, "
       "backpack, the red checked bundle in his hands) and the whole room exactly as they are. Her right arm is her "
       "own arm from the same shoulder and the same short maroon sleeve, same size, five fingers, the green and red "
       "glass bangles on the wrist and the small burn mark on the forearm stay. ")
J("06-low", R("low"), [FR("06a")], GF.format(c=(
  "the woman's right arm only (the arm now touching the boy's cheek): it hangs relaxed down by her side, the hand low "
  "near her waist in front of her saree; the boy's cheek, jaw and ear are now fully visible and unchanged; behind "
  "where her arm was, the stove front, counter and curtain show. ") + ARM), "9:16")
J("06-mid1", R("mid1"), [FR("06a")], GF.format(c=(
  "the woman's right arm only (the arm now touching the boy's cheek): it is rising from her waist toward his face: "
  "the elbow bent and low near her side, the forearm angled up and forward, the open hand at the height of the red "
  "bundle, reaching slowly toward him, fingers soft and open; the boy's cheek, jaw and ear fully visible. ") + ARM),
  "9:16")
J("06-mid2", R("mid2"), [FR("06a")], GF.format(c=(
  "the woman's right arm only (the arm now touching the boy's cheek): it has almost reached his face: the arm reaching "
  "forward, the open hand just below his jaw and a little in front of his ear, fingers open and searching, not "
  "touching yet; the boy's cheek, jaw and ear fully visible. ") + ARM), "9:16")
J("06-touch", R("touch"), [FR("06a")], GF.format(c=(
  "the woman's right hand only: it has not yet settled on his cheek: only her fingertips lightly touch the boy's ear "
  "and the back of his jaw, searching by touch (she is blind), the palm a little away from his cheek, slightly lower "
  "and further back than in image 1; his cheek mostly visible. ") + ARM), "9:16")
J("06-guide", R("guide"), [FR("06a")], (
  "Image 1 is an approved frame of our anime short. Draw a 4x4 sprite sheet (16 equal cells, read left to right, top "
  "to bottom) of this exact locked camera, the same frame in every cell: the blind mother's right hand rises from low "
  "by her waist, reaches slowly toward the boy's face, her fingertips first touch his ear and jaw (searching), then "
  "slide onto his cheek and rest there as in image 1. Only her right arm moves; her face, the boy and the room are the "
  "same in every cell. Five fingers, bangles on the wrist. No text, no numbers, thin gaps between cells."), "9:16")
json.dump({"jobs": jobs}, open(f"{WC}/jobs1.json", "w"), indent=1)
print(len(jobs))
