"""Agent D batch 1: flames (51 up, 52, 53), the knob turn (51), her lips part (52), the chimta flip guide sheet (53)."""
import json
P = "projects/reel13-story-copy"
WD = f"{P}/s456anim/work-d"
C = lambda n: f"{WD}/crops/{n}.png"
R = lambda n: f"{WD}/raw/{n}.png"
G = ("Image 1 is a crop of an approved frame of our anime short (a poor kitchen before dawn, near dark). Return the "
     "SAME image edited in place: identical camera, framing, crop, scale, colours, lighting, outlines, line style and "
     "every detail, except the change below. Change ONLY: {c} Everything else stays exactly as in image 1 (do not "
     "move, redraw, restyle or recolour anything else). Dim, matte, nothing shiny. No text.")
jobs = []


def J(id_, out, refs, prompt, aspect="1:1"):
    jobs.append({"id": id_, "prompt": prompt, "refs": refs, "out": out, "aspect": aspect})


K51 = "The pan above, the burner grate, the stove body, the tiles and the wall stay exactly as they are. "
J("51-h1", R("51h1"), [C("51flame")], G.format(c=(
  "the blue gas flame under the pan only: the gas has just been turned UP HIGH: the flame is now tall, lively blue "
  "tongues about three times their old height, licking up around the bottom of the pan, a few tongues leaning left, "
  "pale blue cores, darker blue tips. ") + K51))
J("51-h2", R("51h2"), [C("51flame")], G.format(c=(
  "the blue gas flame under the pan only: the gas is turned UP HIGH: tall lively blue tongues about three times their "
  "old height licking up around the bottom of the pan; another moment of the live flame: the tongues lean a little to "
  "the right, two tongues merge into one wider tongue, one tongue taller and thinner. ") + K51))
J("51-h3", R("51h3"), [C("51flame")], G.format(c=(
  "the blue gas flame under the pan only: the gas is turned UP HIGH: tall lively blue tongues about three times their "
  "old height licking up around the bottom of the pan; another moment of the live flame: the tongues curl and split, "
  "some shorter, one on the left taller, a small gap between two tongues. ") + K51))
K52 = "The tawa above, the burner, the stove, the knob, the counter and the tiles stay exactly as they are. "
J("52-f2", R("52f2"), [C("52flame")], G.format(c=(
  "the small ring of blue gas flame under the tawa only: another moment of the same live flame: the little tongues "
  "flicker into different shapes, some lean left, a few a little taller, a few shorter; same overall height, same blue "
  "colour, same brightness. ") + K52))
J("52-f3", R("52f3"), [C("52flame")], G.format(c=(
  "the small ring of blue gas flame under the tawa only: another moment of the same live flame: the little tongues "
  "lean a little to the right and curl, two merge into one wider tongue, one on the right a little taller; same "
  "overall height, same blue colour, same brightness. ") + K52))
K53 = "The tawa and the paratha on it, the burner grate, the stove, the knob and the tiles stay exactly as they are. "
J("53-f2", R("53f2"), [C("53flame")], G.format(c=(
  "the ring of blue gas flame under the tawa only: another moment of the same live flame: the tongues flicker into "
  "different shapes, some lean left, a few a little taller and thinner, a few shorter; same overall height, same blue "
  "colour, same brightness. ") + K53))
J("53-f3", R("53f3"), [C("53flame")], G.format(c=(
  "the ring of blue gas flame under the tawa only: another moment of the same live flame: the tongues lean a little "
  "to the right and curl, two merge into one wider tongue, one on the right a little taller; same overall height, "
  "same blue colour, same brightness. ") + K53))
KH = ("Her hand stays on the knob, the same size, five fingers, the same skin, nails and outlines; the stove body, the "
      "red rubber band on the knob (it turns with the knob), the counter and the wall stay exactly as they are. ")
J("51-k1", R("51k1"), [C("51hand")], G.format(c=(
  "her right hand on the stove knob and the knob only: she turns the knob to light the gas: her wrist and fingers "
  "rotate a little (about 25 degrees) anticlockwise, still gripping the knob, and the knob with its white indicator "
  "line and its red band turns the same 25 degrees with her fingers. ") + KH))
J("51-k2", R("51k2"), [C("51hand")], G.format(c=(
  "her right hand on the stove knob and the knob only: she has turned the knob: her wrist and fingers rotated about "
  "50 degrees anticlockwise, still gripping the knob, and the knob with its white indicator line and its red band is "
  "turned the same 50 degrees with her fingers. ") + KH))
J("52-lips", R("52lips"), [C("52lips")], G.format(c=(
  "her mouth only: her lips part very slightly, a thin dark gap between the upper and lower lip (relaxed, silent, "
  "breathing softly), no teeth, no tongue, same lip shape, size, colour and outline otherwise. Her closed eyes, nose, "
  "cheek, jaw, hair strands and the tawa stay exactly as they are. ")))
J("53-guide", R("53guide"), [C("53pan"), C("53pan-b"), C("53pan-c")], (
  "Image 1, 2 and 3 are three approved frames of the same locked camera from our anime short: a dark poor kitchen "
  "before dawn, an iron tawa on a gas stove, a plain paratha on it. Image 1 = the start (the pale paratha flat on the "
  "tawa), image 2 = the middle (her right hand with metal tongs (chimta), coming in from the left, holds the paratha "
  "up by its top edge, the browned underside facing us; green and red glass bangles and old burn marks on her "
  "forearm), image 3 = the end (the paratha lies flat again, its golden browned side up). Draw a motion guide sheet: "
  "2 rows x 3 columns, six equal square cells, read left to right, top to bottom, every cell the SAME locked camera "
  "and the same tawa, stove and wall (nothing else moves): 1) her hand with the open tongs comes in from the left "
  "edge, the tong tips above the left part of the tawa; 2) the tong tips reach the left edge of the paratha and "
  "pinch it; 3) the tongs lift the left edge of the paratha, the paratha bends up, its right side still on the tawa; "
  "4) the paratha held up by its edge as in image 2; 5) the paratha turning over past vertical toward the right, "
  "half way down, motion blur; 6) the paratha flat on the tawa golden side up as in image 3, the tongs still holding "
  "its left edge. Same hand, same tongs, same paratha size in every cell. No text, no numbers, thin gaps between "
  "cells."), "3:2")
json.dump({"jobs": jobs}, open(f"{WD}/jobs1.json", "w"), indent=1)
print(len(jobs))
