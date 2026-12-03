"""Agent D batch 2: the chimta flip (53, in-place edits, 03b as the hand/tongs reference), flame redos, a small
knob turn (wrist locked)."""
import json
import sys
sys.path.insert(0, "projects/reel13-story-copy/s456anim/work-d/tools")
import make_jobs1 as m1  # noqa: E402
from make_jobs1 import G, C, R, WD  # noqa: E402
jobs = []


def J(id_, out, refs, prompt, aspect="1:1"):
    jobs.append({"id": id_, "prompt": prompt, "refs": refs, "out": out, "aspect": aspect})


GP = ("Image 1 is a crop of an approved frame of our anime short (a poor dark kitchen before dawn, an iron tawa on a "
      "gas stove). Image 2 is another frame of the SAME locked camera, for reference only: it shows her hand, the "
      "metal tongs (chimta) and her forearm exactly as they must look. Return image 1 edited in place: identical camera, "
      "framing, crop, scale, colours, dim lighting, outlines, line style; the tawa, its handle, the stove, the blue "
      "flame, the wall tiles, the shelf and the window stay exactly as in image 1. Change ONLY: {c} Her hand is the same "
      "hand as in image 2 (her right hand seen from the back, five fingers, the same size and skin, the green and red "
      "glass bangles on the wrist, old burn marks on the forearm), the same long plain iron tongs. Dim, matte, nothing "
      "shiny. No text.")
A, B, Cc = C("53pan"), C("53pan-b"), C("53pan-c")
J("53-c1", R("53c1"), [A, B], GP.format(c=(
  "add her right hand holding the open tongs, coming in from the left edge of the picture at the height of the "
  "tawa's left rim: only the hand, the wrist with the bangles and a short piece of forearm are in frame at the left "
  "edge; the tongs point to the right and slightly down, their open tips hover above the empty left part of the "
  "tawa, still a short way from the paratha. The paratha is unchanged, flat on the tawa. ")))
J("53-c2", R("53c2"), [A, B], GP.format(c=(
  "add her right hand holding the open tongs, coming in from the left edge of the picture: the hand, the wrist with "
  "the bangles and a short piece of forearm at the left edge, a little above the tawa's left rim; the tongs reach "
  "right and down, their open tips just touching the left edge of the paratha, the lower tip slipping under the "
  "edge. The paratha is unchanged, flat on the tawa. ")))
J("53-c3", R("53c3"), [A, B], GP.format(c=(
  "add her right hand holding the tongs, coming in from the left edge of the picture: the hand, the wrist with the "
  "bangles and a short piece of forearm at the left edge, a little above the tawa's left rim; the tongs reach right "
  "and down and their tips are CLOSED, pinching the left edge of the paratha. The paratha is still flat on the tawa, "
  "unchanged. ")))
J("53-c4", R("53c4"), [A, B], GP.format(c=(
  "add her right hand holding the tongs, coming in from the left edge, a little higher than the tawa's rim: the "
  "closed tong tips pinch the left edge of the paratha and LIFT it: the left part of the paratha bends up off the "
  "tawa, its edge lifted about a hand's width, showing a little of its browned underside, while its right half "
  "still lies flat on the tawa. The paratha keeps the same size. ")))
J("53-c5", R("53c5"), [B, B], GP.format(c=(
  "the paratha is being flipped over: it is now tipping past vertical toward us and to the right, at a steep slant, "
  "its lower edge about to touch the right part of the tawa, its golden browned side facing up toward us; a soft "
  "motion blur along the swing; the tongs still pinch its top edge, and her hand and the tongs have moved a little "
  "down and to the right to follow it. The paratha keeps the same size. ")))
J("53-c6", R("53c6"), [Cc, B], GP.format(c=(
  "add her right hand holding the tongs, coming in from the left edge of the picture: the hand, the wrist with the "
  "bangles and a short piece of forearm at the left edge, a little above the tawa's left rim; the closed tong tips "
  "still hold the left edge of the golden paratha, which lies flat on the tawa exactly as in image 1. ")))
J("53-c7", R("53c7"), [Cc, B], GP.format(c=(
  "add her right hand holding the OPEN tongs, leaving: the hand, the wrist with the bangles and a short piece of "
  "forearm at the left edge, higher than the tawa's rim; the open tongs point to the right and slightly down, their "
  "tips lifted off the paratha and above the left part of the tawa, moving away to the left. The golden paratha lies "
  "flat on the tawa exactly as in image 1. ")))
for j in m1.jobs:
    if j["id"] in ("51-h1", "51-h2", "51-h3", "52-f2", "53-f2", "53-f3"):
        jobs.append(j)
KH = ("Her wrist, forearm, bangles and the back of her hand stay EXACTLY as they are (same place, same size, same "
      "outline); five fingers; the stove body, the counter and the wall stay exactly as they are. ")
for n, deg in [("k1", 15), ("k2", 30)]:
    J(f"51-{n}b", R(f"51{n}b"), [C("51hand")], G.format(c=(
      f"her thumb and fingertips on the stove knob, and the knob: her fingertips roll the knob a little "
      f"anticlockwise, about {deg} degrees: the knob with its white indicator line and its red band turns {deg} "
      f"degrees, the thumb and the fingertips move a little with it. ") + KH))
json.dump({"jobs": jobs}, open(f"{WD}/jobs2.json", "w"), indent=1)
print(len(jobs), [j["id"] for j in jobs])
