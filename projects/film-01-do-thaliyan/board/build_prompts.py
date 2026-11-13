#!/usr/bin/env python3
"""Do Thaliyan, Scene 1: the one source for the stage sheet, the state ledger and every image prompt.

Follows director/CONTINUITY-PROCESS.md sections 1 to 4. Run it from anywhere:
    python3 projects/film-01-do-thaliyan/board/build_prompts.py

Writes (all inside board/):
    STAGE-SHEET.md                 fixed set facts (section 2A)
    LEDGER-S1.md                   one row per cut (section 2B)
    konte.json                     adds "ledger" per cut, panel captions = the end state asked for
    chatgpt/jobs-v3-wave0.json     set masters (night, then morning)
    chatgpt/jobs-v3-wave1.json     first grid of each camera
    chatgpt/jobs-v3-wave2.json     later-in-time grids and morning rhymes
    GRIDS-V3.md                    the grid plan as a table (what is attached and why)

Every prompt = style + stage facts + that camera's sentence + the ledger rows of its cuts + one action paragraph
+ "exactly N panels" + one end-state line per panel. Nothing in a prompt is typed by hand outside this file.
The checks at the bottom are the pre-flight questions that code can answer; a failed check stops the build.
"""
import json
import re
import sys
from pathlib import Path

BOARD = Path(__file__).resolve().parent
REPO = BOARD.parents[2]
REL = BOARD.relative_to(REPO).as_posix()          # projects/film-01-do-thaliyan/board
FACE = f"{REL}/chatgpt/amma-face-clean.png"   # the face master on plain grey (pre-flight G1)
SET = {k: f"{REL}/set/{k}.png" for k in (
    "night-wide", "night-side", "night-top", "night-lane",
    "morning-wide", "morning-side", "morning-top", "morning-lane")}


def frame(cut, p):
    return f"{REL}/frames-ek/S1-{cut:02d}-P{p}.png"


# ---------------------------------------------------------------------------------------------------------------
# 1. STAGE FACTS (fixed for the whole scene). Printed into STAGE-SHEET.md and into the prompts.
# ---------------------------------------------------------------------------------------------------------------
STAGE = [
    ("House", "the last house on a village lane, flat north India. Small plaster house, low corrugated TIN roof. "
              "Front wall is plain plaster: one door, no window."),
    ("Verandah", "a narrow raised cement floor along the front, ONE step above the dirt lane. One wooden post holds "
                 "the roof at the lane-end front corner. Nothing else stands on it: no stool, pot, cloth or fence."),
    ("Order along the wall", "door, one step of bare floor, HER mat, a hand's gap, HIS mat, the post, then the open "
                             "gap. Seen from the lane (front view) that is right to left: door RIGHT, post LEFT."),
    ("Door", "one old wooden leaf, hinged on the side AWAY from the mats (screen right in the front view), opens "
             "INWARD into the room. Open = the leaf is inside, out of sight, the doorway is a plain opening. Ajar or "
             "closing = the gap is at the mat side of the doorway (screen left in the front view). The leaf never "
             "swings over the verandah. Bolt inside; an iron chain latch hangs outside on the opening edge."),
    ("Bulb", "one bare bulb on a short wire, on the wall just above and to the mat side of the door top. Always on."),
    ("Room light", "dim and warm. Through the open door it only makes a soft wedge on the bare floor in front of "
                   "the door; it never reaches the mats. The bulb lights the mats."),
    ("Mats", "two woven mats, each about 1 m by 60 cm, end to end in one row along the wall, long sides parallel "
             "to it. HER mat is nearest the door (it starts one step from the door frame). HIS mat is next, toward "
             "the lane end, ending by the post, at the edge of the bulb light. The mats never move."),
    ("Plate places", "each mat holds one steel thali at the end nearest the OTHER mat, so the two plates sit close "
                     "together in the middle of the row. Her seat is the door end of her mat. His seat is the post "
                     "end of his mat and is EMPTY always. His small steel lota stands on his mat."),
    ("Lota", "night: full, on the wall side of his plate. Morning: empty (drunk), moved to the lane side of the "
             "plate, a wet ring left where it stood."),
    ("Lota, night, in screen terms", "on HIS mat, on the wall side of his plate place (the plate place is the end of "
                                     "his mat nearest her mat), never at his seat end."),
    ("Lota and ring, morning, in screen terms",
     "front family (WIDE, DOOR, OTS, END): the empty brass lota stands IN FRONT of the plate (camera side "
     "= lane side); the wet ring is on HIS MAT between the plate and the wall, where the lota stood at night. HAND and "
     "WHEEL (low, close to the mat) are the exception: the empty lota stands FRONT LEFT (or just left) of the plate, so the empty plate is seen, and no ring is drawn "
     "(the plate hides the spot). Along "
     "family (SIDE, P2, POV): lota on the lane side = picture LEFT of the plate, ring picture RIGHT (wall side) on the "
     "mat. TOP: lota at the bottom (front edge) side of the plate, ring at the top (wall) side. The ring is always ON "
     "the mat, never on bare cement."),
    ("Morning plates", "may keep soft painted depth haze and the sun; no mist BANDS (those are overlays). A morning "
                       "edit matches its night master's pixel size and position."),
    ("The gap", "past the post there is NO house: a neem tree of normal size, a bamboo clump, a round straw stack "
                "on an empty plot, then about 30 m away a small shut house with a PADLOCK on its door, a pole with "
                "a sagging wire, and far down the lane one small cold street light. Lived-in houses only far off, "
                "cut by the frame edge."),
    ("Light", "night = about 2 AM, her bulb is the only warm light, no moon, no lit window anywhere. Morning = pale "
              "sun, thin mist, the bulb still on and weak."),
    ("Never", "a plate on bare floor, step, ground or yard; a plate anywhere but her hands or its mat; a house "
              "beside hers; a top or map view of the village (the only overhead is the insert straight down on the "
              "two mats); tiles on her roof; hills; moon; tears or wet eyes; any text; anyone on his seat; the "
              "stranger's body or face (a hand and forearm only); a hand entering from the door side at night 4."),
    ("Faces", "Amma = board/chatgpt/amma-face-clean.png (the face master's four heads on plain grey, same "
              "drawing), the only picture of her that is attached. The milkman "
              "has no master: his look is fixed in words, and frame S1-37-P1 becomes his reference for wave 2."),
]

CAMERA_SIDES = [
    ("Front family: WIDE, DOOR, LOW, LATCH, BULB, HAND, WHEEL, OTS",
     "camera on the lane side, facing the house. Door RIGHT, bulb just left of the door top, her mat left of the "
     "door, his mat further left, post LEFT, gap beyond the left edge. On his mat: his plate at the right end, his "
     "empty seat at the left end. An ajar door has its gap at the LEFT edge of the doorway."),
    ("Along family: SIDE, P2, POV, LAP",
     "camera at the door end, looking along the verandah toward the lane end. House wall on the RIGHT, lane on the "
     "LEFT, near = door end, far = post and gap. On the floor from near to far: her seat, her plate, his plate "
     "(his lota on its wall side = picture right at night), his empty seat, the post."),
    ("TOP", "straight down. Picture top = foot of the wall, bottom = front edge and step. HIS mat LEFT half, HER mat "
            "RIGHT half, the two plate places near the middle, door off the right edge, post off the left edge."),
    ("Faces: FACE-N, FACE-LOW, FACE-FRONT", "Amma looks to picture LEFT (the lane, his place, the milkman)."),
    ("Lane: DOG, ROOSTER, PUMP, HIGH, ARRIVE, V-FACE", "the milkman walks from picture RIGHT (fields) to LEFT "
                                                      "(village); in V-FACE he looks back to picture RIGHT."),
]

# --- sentences reused in prompts --------------------------------------------------------------------------------
STYLE = ("Japanese 2D anime storyboard, greyscale only: clean line art, flat grey tones, simple cel shading; "
         "rough is fine. No text, letters, numbers, labels, arrows or speech bubbles anywhere.")

BODY = ("BODY RULES: every hand is joined by its forearm and upper arm to a body; that body is either in the "
        "picture or hidden behind something solid (the picture edge, the post, the door frame). No hand or arm "
        "ever floats in the air or comes out of darkness alone. A head turns at most a quarter turn (to profile) "
        "over the shoulder, and the shoulders turn with it; to show more of the face the whole body turns. "
        "Every plate, cup or object rests on something or is held.")

PLACE = ("THE PLACE (fixed): the last house on a village lane in flat north India, no other house beside it. A "
         "small plaster house with a low corrugated TIN roof and a plain front wall with one old wooden door and "
         "no window. Along the front runs a narrow raised cement verandah, one step above the dirt lane. Along "
         "the wall, in this order: the door, one step of bare floor, HER woven mat, a hand's gap, HIS woven mat, "
         "then one wooden post at the corner, then an open gap with no house in it (a neem tree, a bamboo clump, a "
         "round straw stack, and about 30 m away a small shut house with a padlock). A bare bulb hangs on the wall "
         "just above the door top, on the mat side. Nothing else stands on the verandah: no stool, no pot, no "
         "cloth, no fence, and nothing is ever on the ground in front of the step. LEVELS: the room floor is at the "
         "SAME height as the verandah floor; across the doorway lies a low wooden sill about a hand high. The "
         "doorway's bottom edge is level with the mats. A person in the doorway stands on the sill or on the "
         "verandah floor, never lower: when the doorway's bottom is in the picture, her feet are seen on it.")

DOOR = ("THE DOOR: one wooden leaf hinged on the side away from the mats, opening INWARD into the room. When it is "
        "open the leaf is inside and out of sight and the doorway is a plain opening with dim warm room light. When "
        "it is ajar or closing, the gap is at the mat side of the doorway. The leaf never swings out over the "
        "verandah.")

PLATES = ("PLATES AND MATS: the two mats lie end to end in one row along the wall and never move. Each mat holds "
          "one steel thali (rice, roti, dal) at the end nearest the other mat, so the two plates sit close together "
          "in the middle of the row. Her seat is the door end of her mat. His seat is the post end of his mat and "
          "is EMPTY always: nobody ever sits there. His small steel lota (water cup) stands on his mat beside his "
          "plate. A plate is only ever in her hands or on its mat: never on bare floor, on the step or on the "
          "ground.")

LIGHT = {
    "night": ("LIGHT: about 2 AM. Her bare bulb makes one soft warm pool on the verandah; everything else is "
              "dark. One small cold street light far down the lane. No moon, no other lit window. Quiet and "
              "gentle, never horror."),
    "morning": ("LIGHT: early morning, pale soft sun and thin mist. The bulb is still on, pale and weak. Calm, "
                "ordinary."),
}

AMMA = ("AMMA is the old woman on the attached face sheet (use it for her face, hair and saree; it is the "
        "only picture of her): about 70, a Bihar village widow, thin, long weathered face, hollow cheeks, deep-set "
        "realistic-size eyes, grey-black hair streaked white in a loose low bun with loose strands, small round "
        "bindi, light cotton saree with a printed border, a few glass bangles. Never a smooth sweet grandmother. "
        "Resting face: inner brow ends slightly raised, mouth corners slightly down. Eyes always dry: no tears, no "
        "wet shine.")
AMMA_HANDS = ("HER HANDS: an old woman's thin veined hands and forearms, a few glass bangles on each wrist, the "
              "edge of a light cotton saree. No face in the picture. Any other part of her that shows is the woman on "
              "the attached face sheet, drawn as carefully as her face: grey-black hair streaked white in a loose low "
              "bun with loose wispy strands (never a smooth helmet), the light cotton saree with its printed floral "
              "border and real cloth folds, a thin old body with weight and bony shoulders, never smooth, rounded or "
              "doll-like. She is the same size in every panel of the grid.")
MILKMAN = ("THE MILKMAN: a village man of about 50, thin, short greying hair, grey stubble, tired eyes, a plain "
           "long kurta, a checked gamchha over one shoulder, rubber chappals. He walks an old bicycle with a steel "
           "milk can hanging from the handlebar. Ordinary and tired, a little pity, never a sneer.")
HAND = ("THE STRANGER'S HAND: a working man's hand and forearm only: a frayed cotton cuff, dust on the knuckles, "
        "short clean nails, warm bulb light on it. The forearm and sleeve continue back to behind the post (or "
        "the picture edge), where the rest of a crouching man is hidden; the arm comes in low, at the height a "
        "crouching man can reach. Ordinary and gentle, not a ghost, not a thief. No face, no eyes, no "
        "silhouette in the dark.")

CAM = {
    "DOOR": ("close on the door from outside, from the lane side facing the house, chest height, long lens. The "
             "door fills the right two thirds of the picture, the bulb is on the wall at the top left of the door, "
             "the tin roof edge runs along the top. In the bottom left corner the verandah floor shows, and on it "
             "the door end of HER woven mat: the mats are right there, one step to the picture left of the door. "
             "The bottom of the picture shows the verandah floor below the whole doorway: the sill, the doorway's "
             "bottom edge and the feet of anyone in the doorway are in the picture, level with the mat. "
             "An ajar door has its gap at the picture-LEFT edge of the doorway."),
    "LOW": ("knee height on the verandah floor just outside the threshold, looking up at the doorway from the "
            "lane side, normal lens. The dark door frame is at the right, the bulb glows soft at the top, soft "
            "night at the left. The mats lie on the floor to the picture LEFT of the doorway; the door end of her "
            "mat shows at the bottom left corner."),
    "TOP": ("straight overhead, looking straight down onto the cement verandah FLOOR: the whole picture is floor "
            "seen from above, no wall face and no horizon. Top edge of the picture = the line where the floor "
            "meets the foot of the house wall. Bottom edge = the front edge of the verandah with its step down to "
            "the dirt lane. RIGHT edge = a strip of bare floor and the stone threshold edge of the door. LEFT "
            "half: HIS mat. RIGHT half: HER mat, one step from the threshold. Each plate place is the end of a mat "
            "nearest the middle of the picture. His lota stands on his mat. Her seat is the right end of her mat, "
            "his empty seat the left end of his. The post is outside the picture to the left."),
    "P2": ("floor height at the front edge of the verandah, looking along the floor across HIS mat toward the lane "
           "end, long lens. HIS mat lies on the cement floor in the right third and centre with the foot of the "
           "house wall behind it at the right edge. His plate is on the NEAR end of his mat; the FAR end of the "
           "mat (his empty seat) runs toward the wooden post, which stands at centre left. Left of the post is the "
           "open gap. Her mat and the door are behind the camera, not in the picture."),
    "SIDE": ("floor height, three quarter side view from the front edge of the verandah, with headroom. RIGHT "
             "third: the open doorway's frame at the right edge, the house wall, HER mat on the floor. LEFT third: "
             "HIS mat and the wooden post. Behind and between: open air past the verandah, the neem, the gap. "
             "Along the floor from right to left: her seat (door end of her mat), her plate place, his plate "
             "place, his empty seat, the post."),
    "LAP": ("close, looking down at her lap from her own chest height as she sits on the door end of her mat. "
            "Lower two thirds: her folded legs in the light cotton saree and her two hands. Top of the picture: "
            "the rest of her woven mat on the cement floor in front of her knees, with her plate on it."),
    "FACE-N": ("close up at her seated eye height, three quarter view from her lane side. Her face is on the right "
               "third, about 45% of the picture width, looking to picture LEFT. The left two thirds is empty dark "
               "night with a few soft leaves. Warm bulb light on the cheek nearer the right edge, cool dark on the "
               "other. ONE head drawing: same head, same size, same place, same hair in every panel; only eyes, "
               "brows and mouth change."),
    "POV": ("her eye height, looking along the lane into the gap. The dirt lane runs away 10 to 15 m and is "
            "swallowed by the shadow of the neem and the bamboo; past it only shapes: the straw stack, the wall "
            "corner of the padlocked house, a pole; far and small, the cold street light. In the bottom right "
            "corner, near and sharp: the corner of HIS mat on the verandah floor with his plate on it."),
    "WIDE": ("from across the lane, 1.2 m high, looking straight at the whole front of the verandah, normal lens. "
             "From picture left to right: the dark gap (left quarter), the wooden post, HIS mat, HER mat, one step "
             "of bare floor, the door with the bulb just left of its top. Wall behind the mats, tin roof above, "
             "one step below. On his mat his plate is at the right end and his empty seat at the left end, by the "
             "post. Nothing on the ground in front of the step."),
    "HIGH": ("from a neighbour's roof height, three quarter view with a horizon (never a top or map view). Upper "
             "right, small: her verandah in its pool of warm light. Left two thirds: the lane, the straw stack, "
             "the padlocked house with a small glint on the padlock, a pole, the far cold street light. A dark "
             "bamboo spray in the near corner."),
    "HAND": ("very close on the verandah floor at HIS mat, the camera in front of the mat at floor height looking "
             "at the foot of the wall, long lens. RIGHT half: the near rim of his plate on the mat. LEFT half: the "
             "bare end of his mat (his empty seat), then the foot of the wooden post at the left edge, then the "
             "gap. Anything that comes from the gap enters from the LEFT edge."),
    "BULB": ("close on the bare bulb, level with it, long lens: the bulb on its short wire against the plaster "
             "wall, the tin roof edge above it. Soft and far behind it at the left, small: the cold street light."),
    "DOG": ("low in the dirt lane about 20 m from her house, long lens. The dirt lane, the round straw stack, "
            "bamboo behind, a little cold light from the far street light. No house in the picture."),
    "LATCH": ("very close on the outside of the door at its opening edge, with the door frame beside it. An iron "
              "chain latch hangs on the outside of the door. Warm bulb light from the upper left. Nothing else."),
    "ROOSTER": ("medium shot at eye height, from the verandah looking into the gap: the round rice-straw stack on "
                "the empty plot, bamboo behind, pale mist, first sun on the top of the stack."),
    "PUMP": ("long lens from her verandah, looking across the gap and PAST the padlocked house. Near foreground, "
             "soft and out of focus: at the picture-left edge the wall corner of the padlocked house with its "
             "padlocked door, and low in front a blurred edge of the straw stack. BEYOND them, in focus, in the "
             "middle of the picture: a hand pump on a small cement pad at the corner of a lived-in house that is "
             "cut by the picture-right edge, a thread of cooking smoke above its roof, mist. The pump and that "
             "house are further from us than the padlocked house: the long lens brings them close."),
    "ARRIVE": ("across the lane from her house, 1.2 m high, looking up the lane toward the fields. The dirt lane "
               "comes out of the mist from deep picture RIGHT; a crop edge and one palmyra palm far behind. At "
               "the picture LEFT edge, near us: the corner of her verandah step and wall, with no mat and no "
               "plate in view."),
    "V-FACE": ("medium close up of the milkman, three quarter view. He is on the left half of the picture, turned "
               "back toward picture RIGHT. Behind him, soft: the misty lane, bamboo, the padlocked house."),
    "FACE-LOW": ("close up from low, looking up at her as she stands in her open doorway. Her face is on the right "
                 "third, about 45% of the picture width, looking down toward picture LEFT. Morning sun on the "
                 "face, the dark doorway behind her. ONE head drawing: same head, same size, same place, same "
                 "hair in every panel; only eyes, brows and mouth change."),
    "WHEEL": ("in the lane, 20 cm above the ground, side on to the passing bicycle, looking at the front of the "
              "house. Foreground: the dirt lane. Behind, sharp: the verandah step, the cement floor with HIS mat, "
              "the wall behind it, the post near the left edge. The picture ends at the right before the door, so "
              "the door is not in it."),
    "OTS": ("in the lane to the left of the house, behind the milkman, over his shoulder, looking back at the "
            "front of the house. LEFT third, near and soft: his shoulder, ear and gamchha. RIGHT third, small: the "
            "open doorway. Between them, left to right: the post, HIS mat, HER mat on the verandah floor."),
    "FACE-FRONT": ("tightest close up, nearly front on, a little above her eye line. Her face is centre right, "
                   "about 50% of the picture width; plain plaster wall and the door frame edge behind, soft "
                   "morning light. ONE head drawing: same head, same size, same place, same hair in every panel; "
                   "only eyes, brows and mouth change."),
}

CAM_LIGHT = {   # camera sentences that depend on the time of day
    ("TOP", "night"): " The bulb's warm oval of light lies mostly on her mat and fades across his.",
    ("TOP", "morning"): " Flat pale daylight on the whole floor, soft leaf shadows; no warm oval.",
}
CAM_MORNING = {
    "POV": ("her eye height, looking along the lane into the gap, in morning mist. The dirt lane runs away past "
            "the neem and the bamboo; beyond them, soft in the mist: the straw stack, the padlocked house, a pole, "
            "far roof corners. In the bottom right corner, near and sharp: the corner of HIS mat on the verandah "
            "floor with his plate on it."),
}


def cam_text(code, light):
    base = CAM_MORNING[code] if (light == "morning" and code in CAM_MORNING) else CAM[code]
    return base + CAM_LIGHT.get((code, light), "")


LAYOUT = {
    1: ("16:9", "LAYOUT: exactly 1 panel: ONE single 16:9 picture filling the whole image. No grid, no border."),
    2: ("1:1", "LAYOUT: exactly 2 panels in ONE square image: two equal wide landscape panels stacked one above "
               "the other, panel 1 on top and panel 2 below. Pure white gutters between and around them, a thin "
               "dark outline round each panel, nothing pure white inside a panel. Keep everything that matters "
               "inside the middle 85% of each panel's width."),
    3: ("2:3", "LAYOUT: exactly 3 panels in ONE tall portrait image: three equal wide landscape panels stacked "
               "top to bottom, panel 1 on top, panel 3 at the bottom. Pure white gutters between and around them, "
               "a thin dark outline round each panel, nothing pure white inside a panel. Keep everything that "
               "matters inside the middle 85% of each panel's width."),
    4: ("16:9", "LAYOUT: exactly 4 panels in ONE 16:9 image: a 2 by 2 grid of four equal 16:9 landscape panels, "
                "read left to right, top row first (panel 1 top left, panel 2 top right, panel 3 bottom left, "
                "panel 4 bottom right). Pure white gutters between and around them, a thin dark outline round "
                "each panel, nothing pure white inside a panel."),
}
SAME = ("All panels are ONE fixed camera and the same few seconds: the background is drawn the same in every "
        "panel and only what the action names changes. A thing that is put down stays exactly there in every "
        "later panel. Nothing appears, moves or vanishes unless the action says so.")


# ---------------------------------------------------------------------------------------------------------------
# 2. STATE LEDGER: one row per cut, fixed vocabulary. A cut inherits the row above unless it sets a field.
#    vis = which tracked things are IN THE PICTURE in that cut: a Amma, h her plate, p his plate, l lota,
#    t steam (only meaningful with a plate in view), d door.
# ---------------------------------------------------------------------------------------------------------------
FIELDS = ["time", "amma", "her", "his", "lota", "steam", "door"]
LEDGER_SRC = [
    (1, dict(time="night 1", amma="indoors, then in doorway", her="in her hands, full",
             his="in her hands, full", lota="on his mat, full", steam="full",
             door="closed, then ajar, then open"),
     "door, bulb, Amma, both plates in her hands, door end of her empty mat", "Amma, through the door", "ahptd"),
    (2, dict(amma="in doorway, then lowering to the mats", door="open"),
     "Amma, both plates in her hands, door frame, bulb, door end of her empty mat", "none", "ahptd"),
    (3, dict(amma="kneeling at the mats", her="in her hands, then on her mat, full",
             his="in her hands, then on his mat, full"),
     "two mats, lota, her knees and forearms, both plates", "her hands, from the right", "ahplt"),
    (4, dict(her="on her mat, full, hot", his="on his mat, full, hot"),
     "his mat, his plate, lota, post, gap, her forearms", "her hands, from the right", "aplt"),
    (5, dict(amma="kneeling, then seated on her mat"),
     "two mats, both plates, lota, her hands, then only her knees", "her hands leave to the right", "ahplt"),
    (6, dict(amma="seated on her mat"),
     "Amma, both mats, both plates, lota, post, open doorway", "none", "ahpltd"),
    (7, {}, "his mat, his plate, lota, post, gap, no hands", "none", "plt"),
    (8, {}, "bulb, two moths, wall, roof edge, far street light", "none", ""),
    (9, {}, "her lap and hands, her plate on her mat", "none", "aht"),
    (10, {}, "her face", "none", "a"),
    (11, {}, "lane, gap, far street light, corner of his mat with his plate", "none", "pt"),
    (12, {}, "stray dog, lane, straw stack, bamboo", "none", ""),
    (13, {}, "her face", "none", "a"),
    (14, dict(time="night 2", amma="seated on her mat, head bowed", her="on her mat, full, cooling",
              his="on his mat, full, cooling", steam="thin"),
     "Amma, both mats, both plates, lota, post, open doorway", "none", "ahpltd"),
    (15, dict(his="on his mat, full, cooling, then cold", steam="thin, then none"),
     "his mat, his plate, lota, post, gap", "none", "plt"),
    (16, dict(time="night 3", amma="seated on her mat", her="on her mat, full, cold, then lifted in her hands",
              his="on his mat, full, cold", steam="none"),
     "two mats, both plates, lota, her knees, then her hands", "her hands, from the right", "ahplt"),
    (17, dict(amma="seated on her mat, then rising, then standing, then in doorway",
              her="in her hands, full, cold"),
     "whole verandah front: Amma, her plate in her hands, both mats, his plate, lota, post, door, bulb", "none",
     "ahpltd"),
    (18, dict(amma="in doorway, back to us, looking back"),
     "Amma, her plate in her hand, door frame, room light", "none", "ahtd"),
    (19, dict(amma="indoors, closing the door", her="indoors",
              door="open, then half closed, then a hand's width, then shut"),
     "whole verandah front: door, Amma's shape and hand, both mats, his plate, lota, post, bulb", "none",
     "apltd"),
    (20, dict(amma="indoors", door="shut, then bolted"), "door edge, door frame, chain latch", "none", "d"),
    (21, dict(door="shut, bolted"),
     "her verandah small (shut door, bulb, two mats, his plate, lota), lane, straw stack, padlocked house, pole, "
     "far street light", "none", "pltd"),
    (22, dict(time="night 4"), "his mat, his plate, lota, post, gap, then fingertips",
     "a hand, from the left, from behind the post", "plt"),
    (23, {}, "a man's forearm and hand, foot of the post, bare end of his mat", "the hand, from the left", ""),
    (24, {}, "the hand, his plate, lota, his mat", "the hand, from the left", "plt"),
    (25, dict(time="black", his="on his mat, EMPTY, clean, set straight (changed off screen)",
              lota="on his mat, empty, moved to the lane side of the plate (changed off screen)"),
     "nothing (black)", "none", ""),
    (26, dict(time="morning", his="on his mat, empty, clean, set straight",
              lota="on his mat, empty, moved to the lane side of the plate", door="closed"),
     "his mat, his empty plate, lota, post, mist, a sparrow", "the sparrow, from the left", "plt"),
    (27, {}, "rooster, straw stack, bamboo", "none", ""),
    (28, {}, "a village woman at a hand pump, bucket", "none", ""),
    (29, dict(amma="indoors, then in doorway", door="closed, then ajar, then open"),
     "door, pale bulb, Amma, door end of her bare mat", "Amma, through the door", "ad"),
    (30, dict(amma="in doorway", door="open"), "her face, dark doorway", "none", "a"),
    (31, {}, "two mats (hers bare), his empty plate, lota", "none", "plt"),
    (32, {}, "his lota, rim of his empty plate, his mat", "none", "plt"),
    (33, {}, "her face, dark doorway", "none", "a"),
    (34, {}, "milkman, bicycle, milk can, lane, corner of her verandah step", "the milkman, from the right", ""),
    (35, {}, "bicycle wheel, his feet, step, his mat, his empty plate, lota, wall, post",
     "the wheel, from the right", "plt"),
    (36, {}, "milkman's back, Amma in her doorway, both mats (hers bare), his empty plate, lota, post, a far walker",
     "none", "apltd"),
    (37, {}, "the milkman's face, misty lane", "none", ""),
    (38, {}, "her face", "none", "a"),
    (39, {}, "lane, the milkman's back going away, corner of his mat with his empty plate", "none", "pt"),
    (40, {}, "her face", "none", "a"),
    (41, {}, "his mat, his empty plate, lota, post, mist (reuse of S1-26 P1)", "none", "plt"),
    (42, {}, "Amma in her doorway, both mats (hers bare), his empty plate, lota, post, then the whole house, lane "
             "and gap", "none", "apltd"),
]


def build_ledger():
    rows, cur = {}, {}
    for cut, change, inframe, enters, vis in LEDGER_SRC:
        cur = {**cur, **change}
        rows[cut] = {**cur, "in_frame": inframe, "enters": enters, "vis": vis}
    return rows


LEDGER = build_ledger()
NAMES = {"her": "Her plate", "his": "His plate", "lota": "His lota", "steam": "Steam", "door": "Door"}
VISKEY = {"her": "h", "his": "p", "lota": "l", "steam": "t", "door": "d"}


def state_block(cuts, hands_only=False):
    out = []
    for c in cuts:
        r = LEDGER[c]
        seen, unseen = [], []
        for k in ("her", "his", "lota", "steam", "door"):
            if VISKEY[k] in r["vis"]:
                seen.append(f"{NAMES[k]}: {r[k]}.")
            else:
                unseen.append(NAMES[k].lower())
        amma = f"Amma: {r['amma']}." if "a" in r["vis"] else "Amma: NOT in the picture."
        if "a" in r["vis"] and hands_only:
            amma = f"Amma: {r['amma']} (only her hands, arms, shoulders, knees or lap are in the picture, never her face; her arms stay joined to her shoulders)."
        s = f"STATE for S1-{c:02d} ({r['time']}), draw exactly this: {amma} " + " ".join(seen)
        if unseen:
            s += " NOT in the picture, do not draw: " + ", ".join(unseen) + "."
        s += f" In the picture: {r['in_frame']}. Enters from: {r['enters']}."
        out.append(s)
    return " ".join(out)


# ---------------------------------------------------------------------------------------------------------------
# 3. GRIDS: one camera, one unbroken stretch of time, one action paragraph, an end state per panel.
#    refs: (path, what it is and why it is safe). who: amma | hands | milkman | hand (any mix). place: True when
#    the verandah is in the picture (prints PLACE, DOOR, PLATES).
# ---------------------------------------------------------------------------------------------------------------
def G(gid, wave, cam, light, panels, refs, who, place, action, ends, extra="", same=""):
    return dict(same=same, id=gid, wave=wave, cam=cam, light=light, panels=panels, refs=refs, who=who, place=place,
                action=action, ends=ends, extra=extra)


def P(cut, *ps):
    return [(cut, p) for p in ps]


USE_SET = ("this place EMPTY: use it for the house, the floor, the mats, the post and the land, then add only "
           "what this prompt names.")
USE_CLOSE = ("the same place from a wider camera: it shows both mats and the doorway. This camera is closer and "
             "shows only the FAR mat (his), the post and the gap: use the picture for the floor, the mat, the post "
             "and the land only.")


def use(ref, how):
    return (ref[0], ref[1], how)


M_N_WIDE = (SET["night-wide"], "set master, night, front wide: empty verandah, door open, two empty mats, no "
                               "people, no plates, no lota", USE_SET)
M_N_SIDE = (SET["night-side"], "set master, night, floor level along the mats: two empty mats, post, gap, no "
                               "people, no plates, no lota", USE_SET)
M_N_TOP = (SET["night-top"], "set master, night, straight overhead: two empty mats, no plates, no lota, no hands", USE_SET)
M_N_LANE = (SET["night-lane"], "set master, night, her view down the lane to the gap: no people, empty mat corner", USE_SET)
M_M_WIDE = (SET["morning-wide"], "set master, morning, front wide: empty verandah, door open, two empty mats, no "
                                 "people, no plates, no lota", USE_SET)
M_M_SIDE = (SET["morning-side"], "set master, morning, floor level along the mats: two empty mats, post, misty "
                                 "gap, no people, no plates, no lota", USE_SET)
M_M_TOP = (SET["morning-top"], "set master, morning, straight overhead: two empty mats, no plates, no lota", USE_SET)
M_M_LANE = (SET["morning-lane"], "set master, morning, her view down the lane to the gap: no people, empty mat "
                                 "corner", USE_SET)
FACE_REF = (FACE, "Amma's face sheet (the face master on plain grey): four heads, hair and saree; no background, "
                  "no plate, mat or door in it", "her face, hair and saree.")
FACE_HAIR = (FACE, FACE_REF[1], "her hair, saree, bangles and body only, to draw any part of her that shows; her "
                                "face is NOT in this picture.")
STYLE_N = (frame(12, 1), "style sample, wave 1 panel S1-12-P1: the dog in the lane at night; no plate, mat, door "
                         "or person in it", "a sample of the drawing style of this board.")
STYLE_M = (frame(27, 1), "style sample, wave 1 panel S1-27-P1: the rooster on the straw stack; no plate, mat, "
                         "door or person in it", "a sample of the drawing style of this board.")
MILK_REF = (frame(37, 1), "wave 1 panel S1-37-P1: the milkman's face and clothes (his reference); misty lane "
                          "behind, no plate, mat or door in it", "the milkman: same man, same face, hair and clothes.")

ONE_MAT = ("ONE mat only is in this picture: HIS. The attached picture is a wider camera that shows two mats; this "
           "camera is closer. The plate sits on the near end of his mat and the SAME mat runs on, bare, to the foot "
           "of the post. There is no second mat anywhere.")

GRIDS = [
    # ------------------------------------------------ WAVE 1 ---------------------------------------------------
    G("DOOR-N", 1, "DOOR", "night", P(1, 1, 2, 3), [M_N_WIDE, FACE_REF], ["amma"], True,
      "The closed door at night, seen from outside. Then it opens inward a hand's width, the gap at its "
      "picture-left edge, and in the gap show the rim of a steel thali and her fingers. Then the door is fully "
      "open (the leaf inside, out of sight) and AMMA stands on the threshold facing out, one full steaming steel "
      "thali held level on each palm, head a little bowed, face half in shadow, her body already turning toward "
      "picture left, where the two EMPTY mats lie on the floor at her feet. She stays on the threshold: she does "
      "not walk out toward the camera. The door end of her empty mat is in the bottom left corner in all three "
      "panels: no plate is on any mat yet.",
      ["Door CLOSED. A warm line of light under it, one moth at the bulb. Nobody. The door end of her EMPTY mat on "
       "the floor, bottom left.",
       "Door AJAR a hand's width, the gap at its picture-left edge: a wedge of warm light, and in the gap the rim "
       "of a full steel thali and her fingers. Mat still empty.",
       "Door OPEN: AMMA on the threshold, a full steaming thali level on EACH palm, head a little bowed, turning "
       "toward the empty mats at her feet on the picture left."]),
    G("LOW-N", 1, "LOW", "night", P(2, 1, 2, 3), [M_N_WIDE, FACE_REF], ["amma"], True,
      "AMMA stands on the threshold of her open door holding the two full steaming thalis level, one on each "
      "palm, low in the picture. Her head is locked in panels 1 and 2. She looks down at the food. Then her eyes "
      "lift to picture left, to his place on the mats. Then she bends her knees and starts to lower herself "
      "toward the two EMPTY mats, which lie on the floor right beside the door on the picture-left side. She "
      "never walks toward the camera or away from the door. Both plates stay in her hands in all three panels; "
      "no plate is on a mat yet.",
      ["Two full thalis big and soft along the bottom, one on each palm. Her face above them, about 40% of the "
       "picture width: eyes DOWN on the plates, lids heavy, mouth closed with corners slightly down.",
       "Same pose, head locked: her eyes LIFT to picture left (his place), inner brow ends a little higher. Steam "
       "rises past her chin.",
       "Knees bending, shoulders dropping toward the bottom of the picture, both plates still level in her hands, "
       "eyes on the empty mats at the bottom left."]),
    G("TOP-N1a", 1, "TOP", "night", P(3, 1, 2, 3, 4), [M_N_TOP], ["hands"], True,
      "At the start BOTH mats are empty: only his full lota stands on his mat, on the wall side of his plate "
      "place. AMMA kneels at her seat, the right end of her mat. Seen from straight above, her body is cut by "
      "the RIGHT edge of the picture: the top of her bun, one shoulder and her knees are just inside that edge, "
      "and both her arms come out of her shoulders there, so arm and body are always one piece. Her face is "
      "never seen. She has brought two full steaming "
      "steel thalis, one in each hand. With one hand she lowers plate 1 onto HER mat (right half), at its plate "
      "place near the middle of the picture, while her other hand holds plate 2 level, low over the bare floor just "
      "below her knee, plainly in her hand and never resting on her body. She lets go of plate 1. Then with both hands she carries plate 2 low over the floor to the left and "
      "sets it on HIS mat (left half) at its plate place, just below his lota. Once a plate is on a mat it does "
      "not move again. Nobody is on his seat.",
      ["Both mats EMPTY, only the lota on his mat. At the right edge her shoulder, bun and knees: one hand lowers plate 1, a hand's "
       "height above HER mat; her other hand holds plate 2 low over the floor below her knee.",
       "Plate 1 SET on HER mat. Her hands let go of it. Her other hand still holds plate 2 low below her knee. HIS mat "
       "still has only the lota.",
       "Plate 1 stays on her mat. She leans left from her knees, arms stretched from her shoulders at the right "
       "edge, both hands carrying plate 2 low over the floor, half way between the two plate places.",
       "Plate 2 SET on HIS mat just below his lota, her fingertips still on its rim. Plate 1 on her mat. Both "
       "plates steam."]),
    G("P2-N1", 1, "P2", "night", P(4, 1, 2, 3) + P(7, 1), [use(M_N_SIDE, USE_CLOSE)], ["hands"], True,
      "HIS full steaming plate has just been set on the near end of his mat, a little askew, with his full lota "
      "beside it on the wall side (picture right). AMMA is outside the picture at the near right: only her two "
      "forearms reach in from the RIGHT edge. Her hands turn the plate a quarter turn so the roti and dal face "
      "his empty seat, the far end of the mat toward the post. One fingertip straightens the lota while the other "
      "hand leaves to the right. Then both hands are gone and the plate is alone, steam full. The far end of his "
      "mat is empty in every panel and nothing comes from the left.",
      ["HIS full plate on the near end of his mat, a little askew, steaming. Her two hands on its rim, forearms "
       "entering from the RIGHT edge. Lota beside the plate on the wall side.",
       "Her hands TURN the plate a quarter: roti and dal now on the side of his empty seat. The steam bends with "
       "the turn.",
       "One fingertip straightens the steel lota beside the plate; her other hand is already leaving at the right "
       "edge.",
       "NO hands. His plate turned to his empty seat, lota beside it, STEAM FULL: two thick threads. The dark gap "
       "left of the post."],
      extra=ONE_MAT),
    G("SIDE-N1", 1, "SIDE", "night", P(6, 1, 2, 3, 4), [M_N_SIDE, FACE_REF], ["amma"], True,
      "AMMA sits cross-legged on the door end of HER mat, in the right third, in profile facing picture left. In "
      "front of her knees on her mat stands her full steaming plate; a hand's gap further left, on HIS mat, his "
      "full steaming plate with his full lota, then his empty seat and the post. She is small against the dark "
      "behind the post. Same seat and same framing in all four panels. She pulls her pallu over her shoulder with "
      "one hand, eyes down on her own plate. Then her hands come to rest holding each other in her lap and her "
      "head turns a little left, eyes on his empty seat. A slow blink. Her eyes open again on his seat. Neither "
      "plate is touched and neither moves; nobody sits on his seat.",
      ["She pulls her pallu over her shoulder with one hand, eyes down on her own plate. Both plates on their "
       "mats, both steaming.",
       "Hands loosely holding each other in her lap. Head turned a little left, eyes on HIS empty seat, inner "
       "brow ends up, lips slightly pressed, shoulders rounded.",
       "Same pose: a slow BLINK, eyes closed, chin sunk a hair.",
       "Eyes open again on his empty seat, lips pressed a little. Hold. Steam from both plates."]),
    G("BULB", 1, "BULB", "night", P(8, 1, 2),
      [use(M_N_WIDE, "use it only for the wall, the bulb and the roof edge.")], [], False,
      "Two moths at the only warm light awake in the village. They circle the bare bulb, one close and one wide. "
      "Then one moth lands on the plaster beside the bulb and its shadow is thrown big across the wall, while "
      "the other still circles.",
      ["The bare bulb with two MOTHS circling it, one close, one wide. Far behind, small and cold: the street "
       "light.",
       "One moth has LANDED on the wall beside the bulb, its shadow big and soft on the plaster; the other still "
       "circles."],
      extra="No door, mat, plate or person in the picture."),
    G("LAP", 1, "LAP", "night", P(9, 1, 2, 3),
      [use(M_N_SIDE, "the same place from a wider camera: use it only for the cement floor, the weave of her mat "
                     "(the NEAR mat) and the light.")], ["hands"], True,
      "She does not eat. Her two old hands rest in her lap with nothing to do, while her own full plate stands "
      "untouched on her mat at the top of the picture, a thread of steam rising from it. The hands lie still, "
      "right over left. Then the right thumb strokes the left knuckles once and the bangles slide a little down "
      "the wrist. Then the fingers pinch and smooth the edge of her pallu and stop. The plate is never touched "
      "and never moves. His plate is outside the picture.",
      ["Her two hands resting in her lap, right over left, still. Her full plate untouched on her mat at the top "
       "of the picture, steaming.",
       "The right thumb STROKES the left knuckles once. Bangles slide a little down the wrist. Plate as before.",
       "The fingers PINCH and smooth the edge of her pallu, then stop. The plate still untouched, still "
       "steaming."]),
    G("FACE-Na", 1, "FACE-N", "night", P(10, 1, 2, 3, 4), [FACE_REF], ["amma"], False,
      "She sits at rest with her eyes lowered on his plate, lonely. A dog barks far down the lane: her eyes snap "
      "up and to picture left, to the lane. Weak hope rises (is it him?): the inner brow ends lift higher and the "
      "lips part a hair. She listens, eyes sliding a little further left, searching the dark, breath held.",
      ["REST: inner brow ends slightly up, eyes lowered, lids heavy, mouth closed with corners slightly down. Dry "
       "eyes.",
       "EYES SNAP up and to picture left: lids high, the top of the iris showing. Brows and mouth not yet "
       "changed.",
       "HOPE: inner brow ends lift higher, lips part a hair. Eyes wide on the lane.",
       "LISTENING: eyes a little further left, searching; lips still parted, breath held."],
      extra="No house, lamp, plate, mat or door in the picture."),
    G("POV-N", 1, "POV", "night", P(11, 1, 2), [M_N_LANE], [], True,
      "Her view down the lane. Nothing comes. The dark lane under the neem and bamboo holds only shapes. A little "
      "later the bamboo leaves have stirred and a thin ground mist crosses the lane. Still nobody. In the bottom "
      "right corner his full plate sits on the corner of his mat in the last warm light, steaming, and does not "
      "change.",
      ["The dark lane under the neem and bamboo, shapes only, the far cold street light. Bottom right: the corner "
       "of HIS mat on the verandah floor with his FULL steaming plate. Nobody.",
       "Same view: the bamboo leaves have stirred, a thin ground mist crosses the lane. Still nobody. The plate "
       "as before, full, steaming."]),
    G("DOG", 1, "DOG", "night", P(12, 1, 2, 3, 4),
      [use(M_N_LANE, "for the land and the night only (lane, straw stack, bamboo): do not draw the verandah, the "
                     "post, the mat or any house.")], [], False,
      "What the sound was: only a stray dog, an ordinary thin village dog, not a threat. It lies on the dirt lane "
      "by the straw stack, already awake, head up and ears pricked, looking away from us down the lane. It barks "
      "once more at nothing. It listens. It loses interest and settles, head on its paws.",
      ["The thin DOG lying on the dirt lane by the straw stack, AWAKE: head up, ears pricked, looking away down "
       "the lane. A little cold light on its back.",
       "It BARKS once, mouth open, front legs half up. Nothing is there. No sound marks drawn.",
       "It LISTENS, mouth shut, one ear turned. Still nothing.",
       "It SETTLES: head down on its paws, eyes half shut, tail curled in."],
      extra="No house, door, mat, plate or person in the picture."),
    G("WIDE-N3a", 1, "WIDE", "night", P(17, 1, 2, 3, 4), [M_N_WIDE, FACE_REF], ["amma"], True,
      "Late: the food is cold and nothing steams. An old woman gets up from the floor with her plate, slow and "
      "practised. AMMA sits on the door end of HER mat, facing picture left, and has lifted her own full cold "
      "plate in both hands to her chest; her mat's plate place is now bare. HIS full cold plate stays on his mat, "
      "to the left by the post, with his lota. She half rises: one knee up, one hand pressing on the wall behind "
      "her, the plate held level in the other. She stands, back a little bent, the plate at her waist, turned to "
      "picture right toward the door. She takes the one step to the door and stands on the threshold with her "
      "back to us, a hand on the door frame, her plate in the other hand. The door is open the whole time. His "
      "plate and lota never move and nobody is on his seat.",
      ["AMMA seated on the door end of HER mat, her plate in both hands at her chest. HIS full cold plate on his "
       "mat to the left, by the post. No steam anywhere.",
       "HALF RISEN: one knee up, one hand pressing on the wall behind her, her plate held level in the other "
       "hand.",
       "STANDING, back a little bent, plate at her waist, turned to picture right toward the open door. Her mat "
       "is bare.",
       "ON THE THRESHOLD, back to us, a hand on the door frame, her plate in her other hand. Behind her on the "
       "verandah: her bare mat, HIS mat with his full cold plate and lota."]),
    G("LATCH", 1, "LATCH", "night", P(20, 1, 2), [], [], True,
      "The door has just been pushed shut from inside. For a moment a hair of warm room light still shows in the "
      "crack between the door's edge and the frame, and the iron chain latch hangs still on the outside. Then "
      "the bolt slides across inside: the crack goes dark and the chain outside trembles from the knock. No hand "
      "and no person in the picture.",
      ["The door SHUT: its edge against the frame, a hair of warm light in the crack, the iron chain latch "
       "hanging still on the outside.",
       "BOLTED: the crack is DARK. The chain outside trembles from the knock."],
      extra="The door is shut in both panels, never open. No mat or plate in the picture."),
    G("HIGH", 1, "HIGH", "night", P(21, 1),
      [use(M_N_WIDE, "her house from the front: use it for the house and for the order along the verandah (post, "
                     "his mat, her mat, door). In it the door is open; in this picture the door is SHUT.")],
      [], True,
      "One warm light awake in a sleeping village. Upper right, small: her verandah in its pool of bulb light "
      "with the door SHUT, her mat bare, and on his mat by the post his full cold plate and his lota. Nobody "
      "anywhere. The left two thirds: the dark lane, the straw stack, the padlocked house, the pole, the far "
      "cold street light, every house dark. A horizon is in the picture.",
      ["Her small pool of warm light upper right: shut door, bulb, two mats (hers bare, his with the full cold "
       "plate and lota), nobody. Left two thirds: lane, straw stack, padlocked house, pole, far cold light. With "
       "a horizon."],
      extra="Along her verandah from picture left to right: the post, HIS mat with the plate and lota, HER bare "
            "mat, then the shut door at the right end. The post end is the end nearest the gap and the padlocked "
            "house."),
    G("HAND-N4a", 1, "HAND", "night", P(23, 1), [use(M_N_SIDE, USE_CLOSE)], ["hand"], True,
      "A man's wrist and forearm come in low from the LEFT edge, past the foot of the wooden post, into the first "
      "warm light, palm down, over the bare end of his mat. The picture is framed on the left part of this "
      "camera: the foot of the post, the bare end of the mat (his empty seat), the foot of the wall behind. The "
      "plate is further right, outside the picture.",
      ["The forearm and hand entering from the LEFT past the foot of the post, low over the bare end of his mat: "
       "frayed cotton cuff, dust on the knuckles, short clean nails. No plate and no lota in the picture."],
      extra="Only the forearm and hand: the arm leaves the picture at the left edge."),
    G("ROOSTER", 1, "ROOSTER", "morning", P(27, 1),
      [use(M_M_LANE, "for the land and the morning only (straw stack, bamboo, mist): do not draw the verandah, "
                     "the post, the mat or any house.")], [], False,
      "Morning, said by an animal: a rooster stands on top of the round rice-straw stack, neck stretched, beak "
      "open, crowing. Pale mist, bamboo behind.",
      ["A ROOSTER on top of the straw stack, neck stretched, beak open, crowing. Pale mist, bamboo behind. No "
       "sound marks drawn."],
      extra="No house, door, mat, plate or person in the picture."),
    G("PUMP", 1, "PUMP", "morning", P(28, 1, 2), [STYLE_M], [], False,
      "The village is awake thirty metres away, with its back to her. A village woman (about 35, dark saree, "
      "hair in a plait, nothing like Amma) works a hand pump with her BACK TO US, a steel bucket under the "
      "spout. The handle is up; then it is down and water falls into the bucket. She never turns round.",
      ["The WOMAN at the hand pump, BACK TO US, the handle UP at the top of its stroke, a steel bucket under the "
       "spout.",
       "Handle DOWN, water falling into the bucket. She has not turned round."],
      extra="Amma, her house, door, mats and plates are not in the picture. The hand pump and the lived-in house "
            "are FAR, beyond the padlocked house. Her neem tree, her verandah and the empty plot are behind the "
            "camera and not in the picture. Nothing stands between the padlocked house and the pump but mist."),
    G("FACE-LOWa", 1, "FACE-LOW", "morning", P(30, 1, 2, 3) + P(33, 1), [FACE_REF], ["amma"], False,
      "Morning. She has stepped into her doorway, hair a little loose from sleep. She looks ahead at the lane. "
      "Her eyes drop down and to picture left, to the floor by the post. She SEES it: the lids lift, the brows "
      "rise a little, the lips part a hair, a small stillness. Then the lips close, the lower lids push up and "
      "the cheeks lift: the smile is starting in the cheeks, not yet on the mouth. Eyes stay on the plate. No "
      "tears.",
      ["REST, morning: inner brow ends slightly up, eyes ahead at the lane, lids heavy, mouth closed with corners "
       "slightly down.",
       "Eyes DROP down and to picture left, to the floor by the post.",
       "SEEN: lids lift, brows rise a little, lips part a hair. A small stillness.",
       "Lips close. LOWER LIDS push up, cheeks lift. No smile on the mouth yet. Eyes still down on the plate."],
      extra="No plate, mat or lota in the picture: only her face and the dark doorway behind it."),
    G("V-FACE", 1, "V-FACE", "morning", P(37, 1, 2, 3, 4),
      [use(M_M_LANE, "use it only for the misty lane, the bamboo and the padlocked house behind him: do not draw "
                     "her verandah, the post or the mat.")], ["milkman"], False,
      "The milkman has passed her door and looks back. Panels 1 to 3 are ONE head drawing, only eyes, brows and "
      "mouth change; panel 4 is a new head, turning away. His eyes are down on the empty plate on her verandah "
      "(outside the picture, low to the right), brows drawn a little together. His eyes lift to her and the "
      "brows ease, inner ends up a little: he is sorry for her. He speaks to her, gently, the way you tell "
      "someone the bus has gone. Then he turns a little away toward picture left, mouth closed, eyes down: he is "
      "already going.",
      ["His face, three quarter, looking back to picture right: eyes DOWN (low right), brows drawn a little "
       "together, mouth closed.",
       "Same head: eyes LIFT to her (picture right). Brows ease, inner ends up a little. A breath in.",
       "Same head: he SPEAKS, mouth open, chin tipped toward her, eyes soft and tired.",
       "NEW HEAD: turned a little away toward picture LEFT, mouth closed, eyes down. He is already going."],
      extra="Amma, her house, door, mats and plates are not in the picture. He is a different person from Amma "
            "in every feature."),
    G("FACE-FRONTa", 1, "FACE-FRONT", "morning", P(38, 1, 2, 3), [FACE_REF], ["amma"], False,
      "The milkman's words land on her (he is outside the picture to the left). Her small closed smile is still "
      "there, eyes turned to picture left on him. A blink of not understanding: brows up a hair, the smile "
      "unchanged but no longer alive. Then the smile goes stiff: the mouth corners are still up but the lips are "
      "tight and the light has gone out of the eyes. No tears.",
      ["The small closed smile STILL THERE, eyes turned to picture left on him, inner brows slightly up, eye "
       "corners crinkled.",
       "A BLINK of not understanding: eyes half closed in the blink, brows up a hair, the smile unchanged but no "
       "longer alive.",
       "The smile STIFF: mouth corners still up, lips tight, lids a hair lower, the light gone out of the eyes."],
      extra="No plate, mat or lota in the picture."),
    G("WHEEL", 1, "WHEEL", "morning", P(35, 1, 2), [M_M_WIDE], [], True,
      "The milkman walks his bicycle past her house from picture right to picture left and does not stop. We see "
      "only the front wheel, the spokes and his feet in rubber chappals, big in the foreground. Behind them, "
      "sharp, on the verandah floor: HIS mat with his EMPTY clean plate set straight at its right end and the "
      "empty lota on the lane side of the plate; the left end of his mat is bare. The wheel is right of centre; "
      "then it is left of centre with a foot mid step. The plate and lota never move.",
      ["The bicycle wheel and his chappal feet walking it, RIGHT of centre, moving left. Behind, sharp: his EMPTY "
       "clean plate and the lota on his mat on the verandah floor.",
       "The wheel now LEFT of centre, a foot mid step. The empty plate still on its mat, seen between the spokes "
       "and the right edge."],
      extra="Only his feet and the wheel: no face, no body above the knee. Amma and the door are outside the "
            "picture to the right."),
    # ------------------------------------------------ WAVE 2 ---------------------------------------------------
    G("TOP-N1b", 2, "TOP", "night", P(5, 1, 2),
      [M_N_TOP, (frame(3, 4), "wave 1 panel S1-03-P4, the instant before, same camera: both plates on their mats, "
                              "full and steaming, lota on his mat, her fingertips on his plate's rim. Same state "
                              "as this grid starts from")], ["hands"], True,
      "The attached storyboard panel is the instant before, from this same overhead camera: keep its layout "
      "exactly. Both full steaming plates are on their mats, his lota on his mat on the wall side of his plate. "
      "Her fingertips leave his plate's rim and her two hands draw back to the RIGHT edge. Then the hands are "
      "gone and only her knees show at the right edge as she sits back on her seat. Two plates, one seat empty: "
      "his plate at the edge of the light, nobody on his mat. Neither plate moves.",
      ["Her two hands WITHDRAWING to the right edge. Two full plates on two mats, steam from both, lota on his "
       "mat.",
       "Hands GONE, only her knees at the right edge. Two full steaming plates in the warm oval, HIS at the edge "
       "of the light, his seat empty."]),
    G("FACE-Nb", 2, "FACE-N", "night", P(13, 1, 2, 3),
      [FACE_REF, (frame(10, 4), "wave 1 panel S1-10-P4, the instant before, same camera and same head: her face "
                                "listening, lips parted; no plate, mat or door in it")], ["amma"], False,
      "The attached storyboard panel is the instant before, same camera: draw the SAME head, same size, same "
      "place, same hair. Nothing came. Her lips close and the inner brows settle back down to rest, eyes still on "
      "the lane at picture left. Her eyes come down from the lane, lids half lowered. Then the lids are heavy, "
      "the lips pressed together, the mouth corners lower than at rest: a long breath out. No tears.",
      ["Lips CLOSE. Inner brows settle back to rest. Eyes still to picture left, on the lane.",
       "Eyes come DOWN from the lane (down and a little left). Lids half lowered.",
       "Lids heavy, lips pressed together, mouth corners LOWER than at rest. A long breath out. Dry eyes."],
      extra="No house, lamp, plate, mat or door in the picture."),
    G("SIDE-N2", 2, "SIDE", "night", P(14, 1), [M_N_SIDE, FACE_REF, STYLE_N], ["amma"], True,
      "The wait, later the same night. AMMA still sits cross-legged on the door end of HER mat, in the right "
      "third, in profile facing picture left, small against the dark behind the post. Her head is now BOWED, her "
      "shoulders lower, her hands slack in her lap. In front of her knees on her mat her full plate, untouched; "
      "a hand's gap further left on HIS mat his full plate, untouched, with his full lota, then his empty seat "
      "and the post. The food is going cold: only ONE thin thread of steam is left on each plate.",
      ["AMMA seated on the door end of her mat, head BOWED, shoulders low, hands slack in her lap. Both full "
       "plates on their mats, untouched, only a thin thread of steam on each. His seat empty."]),
    G("P2-N2", 2, "P2", "night", P(15, 1, 2), [use(M_N_SIDE, USE_CLOSE), STYLE_N], [], True,
      "His place, with nobody at it, as the food goes cold. HIS full plate sits on the near end of his mat, "
      "turned to his empty seat, his full lota beside it on the wall side (picture right). First only one faint "
      "thread of steam rises from it. Then there is no steam at all: the dal has a dull skin and the edge of the "
      "roti has curled. Nothing else changes: no hand, nobody, the far end of the mat empty, the dark gap left "
      "of the post.",
      ["HIS full plate on its mat, lota beside it. STEAM THIN: one faint thread. No hands, nobody.",
       "Same plate, STEAM NONE: the dal has a dull skin, the roti edge has curled. Cold. No hands, nobody."]),
    G("TOP-N3", 2, "TOP", "night", P(16, 1, 2), [M_N_TOP, STYLE_N], ["hands"], True,
      "Late at night she gives up and takes her own plate. Both plates are still on their mats, full, untouched "
      "and COLD: no steam at all. His full lota stands on his mat on the wall side of his plate. Her knees are at "
      "the right edge. Then her two hands come in from the RIGHT edge, take hold of HER plate (right half) and "
      "lift it a finger's width off her mat. HIS plate (left half) and the lota do not move.",
      ["Both plates COLD and full on the two mats, no steam, both untouched. Lota on his mat. Her knees at the "
       "right edge, no hands yet.",
       "Her two hands, from the right edge, hold HER plate (right half) and lift it a finger's width. HIS plate "
       "stays on his mat, full and cold."]),
    G("LOW-N3", 2, "LOW", "night", P(18, 1, 2, 3), [M_N_WIDE, FACE_REF, STYLE_N], ["amma"], True,
      "The end of her night. AMMA stands on the threshold of her open door, going in, seen from behind and below: "
      "her back, the low bun, the dim warm room beyond her. She holds her own full cold plate level in one hand "
      "at her side (a hand under it, no steam). She stops. Her head and shoulders turn a quarter turn toward picture "
      "left, where his plate is (outside the picture), so we see her face in profile. Then she turns her whole "
      "body round on the threshold toward picture left, her feet turning too, and gives the long look back: her "
      "face three quarter in the warm bulb light, eyes down and left on his plate, inner brows up, lips pressed, chin a little low. She "
      "does not step back out. No tears.",
      ["From behind and below: her back, the bun, her own full cold plate held level at her side, the dim lit "
       "room beyond the open doorway.",
       "Her head and shoulders turn a QUARTER turn toward picture left: her face in profile, eyes not yet down. "
       "Her feet still face the room. The plate still in her hand.",
       "LOOK BACK: her whole body has turned round on the threshold toward picture left (feet, hips and "
       "shoulders), her face three quarter in the bulb light, about 40% of the picture width, eyes down and to "
       "picture left, inner brows up, lips pressed, chin a little low. Dry eyes. The plate still in her hand."],
      extra="HIS plate and the mats beyond the door end of her mat are outside the picture. Her mat end at the "
            "bottom left is bare."),
    G("WIDE-N3b", 2, "WIDE", "night", P(19, 1, 2, 3, 4), [M_N_WIDE, FACE_REF, STYLE_N],
      ["amma"], True,
      "AMMA has gone in and has put her own plate down inside the room: no plate is in her hands or anywhere "
      "near the door, in any panel. She stands just inside the doorway, a dark shape against the dim room light, facing "
      "out, and pushes the door shut from inside: the leaf swings from inside the room and closes toward the "
      "picture-LEFT edge of the doorway. The door is half closed, her hand on its edge, a sliver of her saree. "
      "Then it is a hand's width from shut: a thin wedge of light. Then it is shut. The bulb stays on. On the "
      "verandah nothing moves: her bare mat, and HIS mat with his full cold plate and lota by the post. No steam. "
      "Nobody on his seat.",
      ["AMMA just inside the open doorway, a dark shape against the room light, one hand on the door's edge, "
       "starting to push it shut. HIS full cold plate on its mat, left.",
       "Door HALF closed: the leaf covers the right half of the doorway, her hand on its edge, a sliver of her "
       "saree. The wedge of room light on the floor narrows.",
       "Door a hand's width from shut: a THIN WEDGE of light at the picture-left edge of the doorway. Nobody in "
       "view. Bulb, two mats, one plate.",
       "Door SHUT, a hair of light at its edge. Only the bulb's pool: her bare mat, HIS mat with the full cold "
       "plate and lota by the post, the dark gap on the left."],
      extra="Her own plate is indoors and not in the picture."),
    G("P2-N4", 2, "P2", "night", P(22, 1, 2), [use(M_N_SIDE, USE_CLOSE), STYLE_N], ["hand"], True,
      "Deep night, she is indoors, the door is shut. The picture is empty first: HIS full cold plate on the near "
      "end of his mat, no steam, his full lota beside it on the wall side (picture right), the bare far end of "
      "the mat, the post, the dark gap. Then someone is there, unhurried: from behind the post, low, at the LEFT "
      "edge, a man's hand and forearm in a frayed cotton sleeve reach in low along the floor, the sleeve "
      "running back behind the post where the rest of him, crouching, is hidden. The hand has not reached the "
      "mat. The plate and lota do not change.",
      ["HIS full cold plate on its mat, lota beside it, no steam. The post, the dark gap. EMPTY of any hand, "
       "nobody.",
       "Same picture: from behind the post, low near the floor, at the LEFT edge, a HAND and FOREARM in a frayed "
       "sleeve reach in, the sleeve going back behind the post. The plate untouched."],
      extra="Only the hand, forearm and sleeve show; the arm is clearly joined to someone hidden behind the post."),
    G("HAND-N4b", 2, "HAND", "night", P(24, 1, 2, 3, 4),
      [use(M_N_SIDE, USE_CLOSE), (frame(23, 1), "wave 1 panel S1-23-P1, the instant before, same camera: the stranger's forearm "
                                "and hand over the bare end of his mat; no plate or lota in it")], ["hand"], True,
      "The attached storyboard panel is the instant before, same camera a little to the left: draw the SAME hand "
      "and cuff. Now the picture holds HIS full cold plate on the mat in the right half (rice, roti, dal, no "
      "steam) and his full lota behind it by the wall. The hand, palm down, has come in from the LEFT edge and "
      "reaches the edge of the plate. It stops and hovers a finger's height above the roti, fingers a little "
      "curled: it does not take. The fingers draw back a hair and the hand lowers and turns a little, like a man "
      "asking leave. Then two fingertips come to rest on the steel rim. The plate stays full and the lota is not "
      "touched.",
      ["The hand, palm down, in from the LEFT, its fingertips at the edge of HIS full cold plate. Warm light on "
       "the fingers.",
       "HOVER: the hand stopped a finger's height above the roti, fingers a little curled. It does not take.",
       "The fingers drawn BACK a hair, the hand lowered and turned a little, like a man asking leave.",
       "TOUCH: two fingertips resting on the steel rim. The plate still full."],
      extra="Only the forearm and hand, always entering from the LEFT edge."),
    G("P2-M", 2, "P2", "morning", P(26, 1, 2, 3), [use(M_M_SIDE, USE_CLOSE), STYLE_M], [], True,
      "Morning, the same floor camera as the night. HIS plate on the near end of his mat is EMPTY: wiped clean "
      "and set straight. His lota is empty too and has been moved: it now stands on the lane side of the plate "
      "(picture left of it), and a faint wet ring on the mat marks where it stood on the wall side. Pale gold "
      "mist where the dark was, left of the post. A sparrow lands on the mat beside the plate and pecks one "
      "grain of rice. Then it flies off to the left, wings open. Nobody, no hand. The plate and lota do not "
      "move.",
      ["HIS plate EMPTY, wiped clean, set straight on its mat; the empty lota on its lane side. Pale mist beyond "
       "the post. No bird yet, nobody.",
       "A SPARROW has landed on the mat beside the empty plate and pecks one grain of rice.",
       "The sparrow FLIES off to the left, wings open. The empty plate and lota as before."]),
    G("DOOR-M", 2, "DOOR", "morning", P(29, 1, 2, 3, 4), [M_M_WIDE, FACE_REF, STYLE_M], ["amma"], True,
      "The same door as the first shot of the night, now in morning light. It is closed, sun on the wood, the "
      "bulb still on and pale. It opens inward a hand's width, the gap at its picture-left edge, her hand on its "
      "edge. Then it is fully open (the leaf inside, out of sight) and AMMA stands in the doorway, hair a little "
      "loose from sleep, squinting out at the morning, not looking down yet. She steps to the edge of the "
      "threshold and STOPS, one hand on the door frame, her head starting to tip down toward picture left. Her "
      "hands are empty: she carries no plate. The door end of her mat in the bottom left corner is bare in all "
      "four panels.",
      ["MORNING. Door CLOSED, sun on the wood, the bulb pale. Nobody. Her mat end bare, bottom left.",
       "Door AJAR a hand's width, the gap at its picture-left edge: her hand on the door's edge.",
       "Door OPEN: AMMA in the doorway, hair a little loose, squinting out at the morning, not looking down. "
       "Empty hands.",
       "She has stepped to the threshold edge and STOPPED, one hand on the door frame, head starting to tip down "
       "toward picture left."],
      extra="No plate in the picture at all."),
    G("TOP-M", 2, "TOP", "morning", P(31, 1), [M_M_TOP, STYLE_M], [], True,
      "Her view down at the two mats in the morning, the same overhead layout as the night. HER mat (right half) "
      "is bare: no plate. On HIS mat (left half), at its plate place near the middle, his plate is EMPTY, wiped "
      "clean and set straight; his empty lota now stands just BELOW the plate (the lane side), and a faint wet "
      "ring just above the plate marks where it stood. Leaf shadows on the cement. No hands, no feet, nobody.",
      ["MORNING overhead: HER mat bare (right half). On HIS mat (left half) the plate EMPTY, clean, set straight, "
       "the empty lota below it. Nobody."]),
    G("HAND-M", 2, "HAND", "morning", P(32, 1), [use(M_M_SIDE, USE_CLOSE), STYLE_M], [], True,
      "He drank the water too. Very close in morning light: HIS steel lota stands on the mat in front of the "
      "clean rim of his EMPTY plate (the lane side, nearer to us), empty, one drop on its lip. Behind the plate, "
      "by the wall, a faint wet ring on the weave shows where the lota stood in the night. No hand, nobody. The "
      "left half is sunlit bare mat and floor.",
      ["HIS empty LOTA on the mat in front of the clean EMPTY plate rim, one drop on its lip; a wet ring on the "
       "weave behind the plate where it stood before. No hand."]),
    G("FACE-LOWb", 2, "FACE-LOW", "morning", P(33, 2, 3),
      [FACE_REF, (frame(33, 1), "wave 1 panel S1-33-P1, the instant before, same camera and same head: her face, "
                                "cheeks lifting, no smile on the mouth yet; no plate, mat or lota in it")],
      ["amma"], False,
      "The attached storyboard panel is the instant before, same camera: draw the SAME head, same size, same "
      "place, same hair. 'He ate.' The smile arrives on the mouth: the corners rise into a small closed smile, a "
      "crinkle at the eye corners, the inner brows still slightly up: real and small, with the old sadness still "
      "under it. Then she holds the smile through a slow blink, eyes closed, a breath in through the nose. No "
      "tears.",
      ["MOUTH CORNERS RISE: a small closed smile, crinkle at the eye corners, inner brows still slightly up. Eyes "
       "down on the plate (down, picture left).",
       "The smile held through a slow BLINK: eyes closed, still smiling, a breath in through the nose."],
      extra="No plate, mat or lota in the picture: only her face and the dark doorway behind it."),
    G("ARRIVE", 2, "ARRIVE", "morning", P(34, 1, 2), [MILK_REF], ["milkman"], False,
      "The milkman comes up the lane from the fields, walking beside his bicycle, on his own business. First he "
      "is small in the mist at the picture right, walking LEFT along the lane, eyes on the road. Then he is "
      "nearer and further left, mid step, full figure: his eyes have gone to the picture LEFT, to the corner of "
      "her verandah at the edge of the picture. His step slows; it does not stop.",
      ["The MILKMAN small in the mist on the right, walking his bicycle LEFT along the lane, milk can on the "
       "handlebar, eyes on the road.",
       "Nearer and further left, mid step, full figure: his eyes have gone LEFT to the verandah corner at the "
       "picture edge."],
      extra="Amma, the door, the mats and the plate are not in the picture: only the corner of her step and wall "
            "at the left edge. From the attached panel take ONLY the man, his clothes and his bicycle, none "
            "of its background. This camera looks the other way, toward the fields: behind him are only the crop "
            "edge, one palmyra palm and mist. No neem, no bamboo, no straw stack, no padlocked house, no pole: "
            "those are on the other side of her house and are not in this picture."),
    G("OTS", 2, "OTS", "morning", P(36, 1, 2), [M_M_WIDE, FACE_REF, MILK_REF], ["amma", "milkman"], True,
      "He has passed her door and looks back. On the left third, near and soft, his back: shoulder, ear, "
      "gamchha, the milk can on the handlebar. On the right third, small, AMMA stands in her open doorway, a hand "
      "on the door frame, hair a little loose, empty hands, smiling down at the floor. Between them on the "
      "verandah floor: the post, HIS mat with his EMPTY clean plate and the empty lota, HER mat bare. Far behind, "
      "a person walking to the fields with their back to us. Then his head turns back to the picture right, in "
      "profile, and Amma's head has come up to him, the small smile still on. The plate does not move.",
      ["His BACK on the left third. AMMA small in her open doorway on the right third, smiling down at the floor. "
       "Between them: his EMPTY plate and lota on his mat, her mat bare.",
       "His head TURNED back to the right, profile. Amma's head has come UP to him, the smile still on. The empty "
       "plate as before."],
      extra=""),
    G("POV-M", 2, "POV", "morning", P(39, 1, 2), [M_M_LANE, MILK_REF], ["milkman"], True,
      "Her view down the lane in the morning, the same view as the night. The milkman goes on toward the village "
      "and does not look back: first his back, walking his bicycle away past the bamboo; then he is small, "
      "passing the padlocked house, half lost in the mist, the lane empty behind him. In the bottom right corner, "
      "near and sharp, the corner of HIS mat with his EMPTY clean plate, which does not change.",
      ["MORNING: the MILKMAN's back, walking his bicycle away down the lane past the bamboo. Bottom right: the "
       "corner of HIS mat with the EMPTY plate.",
       "He is SMALL now, passing the padlocked house, half lost in the mist. The lane empty behind him. The empty "
       "plate as before."],
      extra="He is seen only from behind."),
    G("FACE-FRONTb", 2, "FACE-FRONT", "morning", P(40, 2, 3, 4),
      [FACE_REF, (frame(38, 3), "wave 1 panel S1-38-P3, the instant before, same camera and same head: her face "
                                "with the stiff smile; no plate, mat or lota in it")], ["amma"], False,
      "The attached storyboard panel is the instant before, same camera: draw the SAME head, same size, same "
      "place, same hair. The smile goes, in the order it came, reversed. The mouth corners sink to level, eyes "
      "still to picture left where he was. The cheeks drop, the inner brows pull up and together, the folds "
      "beside the mouth deepen. Then her eyes lower to the plate on the floor, the lips press together, the chin "
      "pushes up: she is holding it in. She does not cry: dry eyes, no wet shine.",
      ["Mouth corners SUNK to level: no smile. Eyes still to picture left.",
       "CHEEKS DROPPED, inner brows pulled up and together, the folds beside the mouth deeper.",
       "Eyes LOWERED (down, picture left), lips pressed together, chin pushed up. Holding it in. Dry eyes, no wet "
       "shine. Mouth corners DOWN."],
      extra="No plate, mat or lota in the picture."),
    G("SIDE-M", 2, "SIDE", "morning", P(42, 1, 2, 3, 4),
      [M_M_SIDE, use(M_M_LANE, "the gap in the morning: use it for what lies left of the post in panels 3 and 4."),
       FACE_REF], ["amma"], True,
      "The key frame's camera in morning light, as ONE straight pull back: each panel is the same view from "
      "further back, so everything in one panel is still inside the next, smaller. AMMA stands in her open doorway at the right edge the whole time, head a little bowed, "
      "shoulders dropped, empty hands, not moving. On the floor: HER mat bare, HIS mat with his EMPTY clean plate "
      "and the empty lota, his seat empty, the post. Panel 1 is the medium wide key frame. Panel 2 is wider: the "
      "whole verandah, the tin roof, the pale bulb, the neem, Amma full figure. Panel 3 is the full wide: the "
      "house on the right third, Amma small, and the lane running left and OUT of the picture through the gap: "
      "bamboo, straw stack, the padlocked house, the pole, roof corners of far houses cut by the picture edge, a "
      "thread of cooking smoke, a woman at a hand pump with her back turned, the milkman tiny with his bicycle, "
      "going away. Panel 4 is the same full wide with one bird crossing the empty pale sky above the gap. The "
      "village wakes thirty metres away and nobody looks at her.",
      ["MEDIUM WIDE: two mats (hers bare), HIS empty plate and lota on his mat, the post. AMMA standing in the "
       "doorway at the right edge, head a little bowed, shoulders dropped.",
       "WIDER, same angle: the whole verandah, tin roof, the pale bulb, the neem. Amma full figure in the "
       "doorway, about 35% of the picture height. The empty plate on his mat.",
       "FULL WIDE, same angle: house on the right third, Amma about 15% of the picture height. The lane runs left "
       "and OUT of the picture through the gap: bamboo, straw stack, padlocked house, pole, far roof corners, "
       "smoke, a woman at a hand pump with her back turned, the milkman tiny, going away.",
       "The same FULL WIDE, unchanged, with one bird crossing the empty pale sky above the gap."],
      extra="No single road drawn as a line to a village, no village cluster, no spire, no hills. The sky above "
            "the gap stays empty.",
      same="One camera direction, moving straight back: each panel is the same scene from further away. Nothing in "
           "the scene moves except the bird in panel 4."),
]

# ---------------------------------------------------------------------------------------------------------------
# 4. SET MASTERS (wave 0): clean, empty, no people, no plates, no lota.
# ---------------------------------------------------------------------------------------------------------------
SET_PANELS = [
    ("wide", "FRONT WIDE. " + CAM["WIDE"][0].upper() + CAM["WIDE"][1:].replace(
        " On his mat his plate is at the right end and his empty seat at the left end, by the post.", "") + " The door is OPEN (leaf inside, out of "
             "sight): a plain doorway with dim light. Both mats are bare."),
    ("side", "ALONG THE MATS. Floor height at the front edge of the verandah near the door, looking along the "
             "floor toward the lane end, with headroom. RIGHT side: the house wall running away from us, with "
             "the open doorway's frame at the right edge. On the floor from near right to far left: HER bare mat, "
             "a hand's gap, HIS bare mat, then the wooden post left of centre. Left of and behind the post: open "
             "air, the neem, the gap."),
    ("top", "OVERHEAD OF THE MATS. " + CAM["TOP"][0].upper() + CAM["TOP"][1:].split(" Each plate place")[0] +
            " Both mats are bare woven mats lying flat on the cement floor: nothing on them, nothing between them."),
    ("lane", "HER VIEW DOWN THE LANE. " + CAM["POV"][0].upper() +
             CAM["POV"][1:].replace(" with his plate on it", ", bare") + " Nobody in the lane."),
]


def set_prompt(light):
    head = (f"{STYLE} This is a SET REFERENCE SHEET for a storyboard: four clean, EMPTY views of one place. No "
            "people, no animals, no hands. No plates, no food, no cups, no lota, no pots, no stool, no cloth, no "
            "clutter: only the house, the verandah and its two bare woven mats, the post, the bulb, and the "
            "land around. ")
    lay = LAYOUT[4][1] + " The four panels show the SAME place from four cameras; draw the house, door, mats "
    lay += "and post the same in each. "
    body = " ".join(f"PANEL {i + 1}: {t}" for i, (_, t) in enumerate(SET_PANELS))
    tail = (" NEVER: another house beside hers, a window in her front wall, roof tiles, hills, a moon, a fence, "
            "any object on the ground in front of the step, any map or bird's-eye view of the village (panel 3 "
            "looks straight down on the two mats only).")
    if light == "morning":
        pre = ("The attached picture is the NIGHT version of this exact sheet. Draw the SAME four panels: same "
               "cameras, same house, same door, same mats, same post, same trees, line for line. Change ONLY the "
               "light: early morning, pale sun, thin mist where the dark was, the bulb still on but pale and "
               "weak, the far street light off. ")
        return head + pre + lay + PLACE + " " + DOOR + " " + LIGHT["morning"] + " " + body + tail
    return head + lay + PLACE + " " + DOOR + " " + LIGHT["night"] + " " + body + tail


# ---------------------------------------------------------------------------------------------------------------
# 5. BUILD
# ---------------------------------------------------------------------------------------------------------------
WHO_TEXT = {"amma": AMMA, "hands": AMMA_HANDS, "milkman": MILKMAN, "hand": HAND}


def prompt_for(g):
    n = len(g["panels"])
    cuts = sorted({c for c, _ in g["panels"]})
    parts = [STYLE, BODY]
    parts += [WHO_TEXT[w] for w in g["who"]]
    if g["place"]:
        parts += [PLACE, DOOR, PLATES]
    parts.append(LIGHT[g["light"]])
    cam = "CAMERA (one fixed camera for the whole image): " + cam_text(g["cam"], g["light"])
    parts.append(cam)
    parts.append(state_block(cuts, "hands" in g["who"] and "amma" not in g["who"]))
    parts.append(LAYOUT[n][1])
    if n > 1:
        parts.append(g.get("same") or SAME)
    parts.append("THE ACTION, one continuous piece of film: " + g["action"])
    ends = " ".join(f"Panel {i + 1} ends: {e}" for i, e in enumerate(g["ends"]))
    parts.append(f"Exactly {n} panel{'s' if n > 1 else ''}. " + ends)
    if g["extra"]:
        parts.append(g["extra"])
    if g["refs"]:
        attach = "ATTACHED: " + " ".join(
            f"({i + 1}) {r[1].split(':')[0]}: {r[2] if len(r) > 2 else 'the instant before, as the action says.'}"
            for i, r in enumerate(g["refs"]))
    else:
        attach = "ATTACHED: nothing."
    parts.append(attach)
    return " ".join(parts)


def with_face(g):
    """Any grid that shows a part of Amma gets her face sheet (her hair and saree), even with no face in it."""
    if ("hands" in g["who"] or "amma" in g["who"]) and not any(r[0] == FACE for r in g["refs"]):
        refs = list(g["refs"]) + [FACE_HAIR if "amma" not in g["who"] else FACE_REF]
        if len(refs) > 4:
            refs = [r for r in refs if r is not STYLE_N and r is not STYLE_M][:4]
        g["refs"] = refs
    return g


for _g in GRIDS:
    with_face(_g)


def job_for(g):
    n = len(g["panels"])
    return {
        "id": f"v3-{g['id']}", "aspect": LAYOUT[n][0],
        "refs": [r for r, *_ in g["refs"]],
        "prompt": prompt_for(g),
        "out": f"{REL}/chatgpt/v3-{g['id']}.png",
        # the fields below are for the checker and the crop script; codex_image.py ignores them
        "camera": g["cam"], "time": sorted({LEDGER[c]["time"] for c, _ in g["panels"]}),
        "panels": [f"S1-{c:02d}-P{p}" for c, p in g["panels"]],
        "ref_notes": [{"file": r[0], "what": r[1], "use": r[2] if len(r) > 2 else "the instant before"} for r in g["refs"]],
    }


CUT_INS = {(18, 3)}   # S1-18 P3 shown as the close cut-in S1-18-P3c (jobs-v3-s18close.json)


def checks():
    errs = []
    k = json.loads((BOARD / "konte.json").read_text())
    want = set()
    for c in k["cuts"]:
        n = int(c["id"].split("-")[1])
        for i, p in enumerate(c.get("panels", []), 1):
            if p.get("img", "").endswith(f"{c['id']}-P{i}.png"):       # reused drawings point at another file
                want.add((n, i))
    want |= CUT_INS      # grid panels replaced on the page by a separate cut-in drawing
    got = [x for g in GRIDS for x in g["panels"]]
    if len(got) != len(set(got)):
        errs.append("a panel sits in two grids")
    if set(got) != want:
        errs.append(f"panels missing from grids: {sorted(want - set(got))}, unknown: {sorted(set(got) - want)}")
    for g in GRIDS:
        n = len(g["panels"])
        times = {LEDGER[c]["time"] for c, _ in g["panels"]}
        if len(times) != 1:
            errs.append(f"{g['id']}: more than one time span {times}")
        if n not in LAYOUT or n != len(g["ends"]):
            errs.append(f"{g['id']}: {n} panels, {len(g['ends'])} end lines")
        if len(g["refs"]) > 4:
            errs.append(f"{g['id']}: more than 4 attachments")
        if g["cam"] not in CAM:
            errs.append(f"{g['id']}: unknown camera")
        pr = prompt_for(g)
        if f"Exactly {n} panel" not in pr or f"exactly {n} panel" not in pr:
            errs.append(f"{g['id']}: panel count not fixed in the prompt")
        for c in {c for c, _ in g["panels"]}:
            for key, letter in VISKEY.items():
                if letter in LEDGER[c]["vis"] and f"{NAMES[key]}: {LEDGER[c][key]}." not in pr:
                    errs.append(f"{g['id']}: {NAMES[key]} state of S1-{c:02d} not in the prompt")
            if any(l in LEDGER[c]["vis"] for l in "hpld") and not g["place"]:
                errs.append(f"{g['id']}: shows a plate, lota or door but has no place block")
        if ("a" in "".join(LEDGER[c]["vis"] for c, _ in g["panels"])) != bool({"amma", "hands"} & set(g["who"])):
            errs.append(f"{g['id']}: Amma in the ledger and the who list disagree")
        if "No face in the picture" in pr and any(r[0] == FACE and r is not FACE_HAIR for r in g["refs"]):
            errs.append(f"{g['id']}: face sheet attached to a no-face grid without the hair-and-saree-only note")
        if "use it for the house, the floor, the mats" in pr and not g["place"]:
            errs.append(f"{g['id']}: told to use the set picture for house and mats, but the camera shows neither")
        if "copy none of its content" in pr:
            errs.append(f"{g['id']}: attaches a picture it tells the model to ignore")
        if "amma" in g["who"] and FACE not in [r for r, *_ in g["refs"]]:
            errs.append(f"{g['id']}: Amma's face without the face master")
        for r, *_ in g["refs"]:
            if g["wave"] == 1 and "/frames-ek/" in r and g["id"] != "PUMP":
                errs.append(f"{g['id']}: wave 1 grid attaches a generated panel")
            if "/frames-ek/" in r:
                m = re.search(r"S1-(\d+)-P(\d)", r)
                src = [x for x in GRIDS if (int(m[1]), int(m[2])) in x["panels"]]
                if not src or src[0]["wave"] != 1:
                    errs.append(f"{g['id']}: attached panel {m[0]} is not a wave 1 panel")
            if g["light"] == "night" and "/set/morning" in r or g["light"] == "morning" and "/set/night" in r:
                errs.append(f"{g['id']}: set master of the wrong time of day")
    texts = [prompt_for(g) for g in GRIDS] + [set_prompt("night"), set_prompt("morning")]
    texts += [v for _, v in STAGE] + [v for _, v in CAMERA_SIDES]
    for t in texts:
        if chr(8212) in t or chr(8211) in t:
            errs.append("em-dash or en-dash in a text")
        if "\n" in t:
            errs.append("line break inside a prompt")
    return errs


def write_stage():
    lines = ["# Stage sheet: Do Thaliyan, Scene 1 (fixed set facts)", "",
             "Built by `board/build_prompts.py` (edit it there). Continuity process section 2A. These never change "
             "inside the scene; every prompt prints them.", ""]
    lines += [f"- **{k}:** {v}" for k, v in STAGE]
    lines += ["", "## Left and right, per camera family", ""]
    lines += [f"- **{k}:** {v}" for k, v in CAMERA_SIDES]
    lines += ["", "## Camera codes (where each stands)", "", "| Code | Camera |", "|---|---|"]
    lines += [f"| {k} | {v} |" for k, v in CAM.items()]
    (BOARD / "STAGE-SHEET.md").write_text("\n".join(lines) + "\n")


def write_ledger():
    head = "| Cut | Time | Amma is | Her plate | His plate | Lota | Steam | Door | In frame | Enters from |"
    lines = ["# State ledger: Do Thaliyan, Scene 1", "",
             "Built by `board/build_prompts.py`. Continuity process section 2B. One row per cut; a cut inherits "
             "the row above unless something changes it. *Italic* = true but not in the picture in that cut. "
             "S1-25 (black) carries the change that happens off screen.", "", head, "|" + "---|" * 10]
    for c in range(1, 43):
        r = LEDGER[c]

        def cell(key):
            v = r[key]
            letter = {"amma": "a", **VISKEY}.get(key)
            return v if (letter is None or letter in r["vis"]) else f"*{v}*"
        lines.append(f"| S1-{c:02d} | {r['time']} | {cell('amma')} | {cell('her')} | {cell('his')} | "
                     f"{cell('lota')} | {cell('steam')} | {cell('door')} | {r['in_frame']} | {r['enters']} |")
    (BOARD / "LEDGER-S1.md").write_text("\n".join(lines) + "\n")


def write_konte():
    path = BOARD / "konte.json"
    k = json.loads(path.read_text())
    ends = {(c, p): (g["cam"], e) for g in GRIDS for (c, p), e in zip(g["panels"], g["ends"])}
    for c in k["cuts"]:
        n = int(c["id"].split("-")[1])
        r = LEDGER[n]
        c["ledger"] = {"time": r["time"], "amma": r["amma"], "her_plate": r["her"], "his_plate": r["his"],
                       "lota": r["lota"], "steam": r["steam"], "door": r["door"], "in_frame": r["in_frame"],
                       "enters_from": r["enters"],
                       "visible": [w for w, l in (("amma", "a"), ("her_plate", "h"), ("his_plate", "p"),
                                                  ("lota", "l"), ("steam", "t"), ("door", "d")) if l in r["vis"]]}
        for i, p in enumerate(c.get("panels", []), 1):
            if (n, i) in ends and p.get("img", "").endswith(f"{c['id']}-P{i}.png"):
                when = p["note"].split(" · ")[0]
                cam, e = ends[(n, i)]
                p["note"] = f"{when} · {cam} · {e}"
    path.write_text(json.dumps(k, ensure_ascii=False, indent=1) + "\n")


def top_prompt(light):
    t = (f"{STYLE} A SET REFERENCE picture for a storyboard: one clean, EMPTY view. No people, no hands, no plates, "
         "no food, no cup, no lota, no clutter. " + LAYOUT[1][1] + " CAMERA: " + CAM["TOP"].split(" Each plate place")[0]
         + " The post is outside the picture to the left. The two mats are bare woven mats, each about 1 m by 60 cm, lying FLAT on the floor side by side in one "
         "row, a hand's gap between them, long sides parallel to the top edge, their shadows tiny and directly "
         "under them. The floor is worn grey cement with a few cracks. This must read as a floor seen from "
         "directly above, like looking down from the roof beam: never as mats hanging on a wall, and no skirting "
         "line, wall face or plaster edge across the picture. ")
    if light == "morning":
        return t + ("The attached picture is the NIGHT version of this exact view: draw the same floor, mats, "
                    "threshold and step line for line, and change ONLY the light: early morning, soft pale "
                    "daylight on the whole floor, a few soft leaf shadows, the bulb's oval now very faint.")
    return t + ("LIGHT: night, about 2 AM. The only light is the bare bulb's warm oval, brightest on her mat on "
                "the right, fading across his mat on the left; the floor beyond it is dark.")


def write_jobs():
    out = BOARD / "chatgpt"
    w0 = {"jobs": [
        {"id": "set-night", "aspect": "16:9", "refs": [], "prompt": set_prompt("night"),
         "out": f"{REL}/chatgpt/set-night.png", "panels": [f"set/night-{n}" for n, _ in SET_PANELS]},
        {"id": "set-morning", "aspect": "16:9", "refs": [f"{REL}/chatgpt/set-night.png"],
         "prompt": set_prompt("morning"), "out": f"{REL}/chatgpt/set-morning.png",
         "panels": [f"set/morning-{n}" for n, _ in SET_PANELS]},
        {"id": "set-night-top", "aspect": "16:9", "refs": [], "prompt": top_prompt("night"),
         "out": f"{REL}/chatgpt/set-night-top.png", "panels": ["set/night-top"],
         "note": "replaces panel 3 of set-night (it read as mats on a wall)"},
        {"id": "set-morning-top", "aspect": "16:9", "refs": [f"{REL}/chatgpt/set-night-top.png"],
         "prompt": top_prompt("morning"), "out": f"{REL}/chatgpt/set-morning-top.png",
         "panels": ["set/morning-top"], "note": "replaces panel 3 of set-morning"}]}
    (out / "jobs-v3-wave0.json").write_text(json.dumps(w0, ensure_ascii=False, indent=1) + "\n")
    for w in (1, 2):
        jobs = {"jobs": [job_for(g) for g in GRIDS if g["wave"] == w]}
        (out / f"jobs-v3-wave{w}.json").write_text(json.dumps(jobs, ensure_ascii=False, indent=1) + "\n")


FAR_PUMP = ("The woman at the hand pump and the roof corners of lived-in houses are FAR, beyond the padlocked "
            "house, tiny, smaller than the milkman. Nothing but the empty plot, the straw stack and the bamboo lies "
            "between her neem and the padlocked house; no house and no person stands near her neem or in the "
            "foreground.")
# wave 2 post-check: panels 3 and 4 of S1-42 only (panels 1 and 2 of v3-SIDE-M stay)
SIDE_MB = G("SIDE-Mb", 2, "SIDE", "morning", P(42, 3, 4),
            [(frame(42, 2), "wave 2 panel S1-42-P2 (passed the post-check), the same camera a moment before, closer: "
                            "Amma in her open doorway, her mat bare, his empty plate and lota on his mat, the post",
              "the same camera a moment before, from closer: keep its house, verandah, mats, plate, lota and Amma "
              "exactly, now seen from further back."),
             use(M_M_LANE, "the gap in the morning: use it for what lies left of the post."), FACE_REF],
            ["amma"], True,
            "The end of one straight pull back from the key frame's camera, in morning light. The first attached "
            "panel is the same camera a moment before, from closer. Now the camera is at the full wide: the house on "
            "the right third, AMMA standing in her open doorway, small, about 15% of the picture height, head a "
            "little bowed, shoulders dropped, empty hands, not moving. On the verandah floor: HER mat bare, HIS mat "
            "with his EMPTY clean plate and the empty lota, his seat empty, the post. The lane runs left and OUT of "
            "the picture through the gap. Going left from her post, in this order and getting further away: her "
            "neem, the empty plot with the bamboo and the straw stack, then the padlocked house, a pole, and only "
            "beyond that, tiny in the mist at the far left: roof corners of lived-in houses cut by the picture "
            "edge, a thread of cooking smoke, a woman at a hand pump with her back turned, and on the lane the "
            "milkman tiny with his bicycle, going away. Both panels are the same picture; in the second one bird "
            "crosses the empty pale sky above the gap. The village wakes far away and nobody looks at her.",
            ["FULL WIDE: house on the right third, Amma about 15% of the picture height in her doorway, his empty "
             "plate and lota on his mat. The lane runs left and OUT of the picture through the gap: neem, bamboo, "
             "straw stack, padlocked house, pole, then far and tiny: roof corners, smoke, the woman at the hand "
             "pump with her back turned, the milkman going away.",
             "The same FULL WIDE, unchanged, with one bird crossing the empty pale sky above the gap."],
            extra=FAR_PUMP + " No single road drawn as a line to a village, no village cluster, no spire, no hills. "
                             "The sky above the gap stays empty.")
REDRAW2 = ["ARRIVE"]   # plus SIDE_MB
REDRAW1 = ["P2-N1", "HIGH", "PUMP"]   # wave 1 post-check fails (reviews/postcheck-v3.md)


def write_redraws():
    jobs = []
    for g in GRIDS:
        if g["id"] in REDRAW1:
            j = job_for(g)
            rev = "-r2" if g["id"] == "PUMP" else "-r1"
            j["id"] += rev
            j["out"] = j["out"].replace(".png", rev + ".png")
            jobs.append(j)
    (BOARD / "chatgpt" / "jobs-v3-redraw1.json").write_text(json.dumps({"jobs": jobs}, ensure_ascii=False, indent=1) + "\n")
    jobs = []
    for g in [x for x in GRIDS if x["id"] in REDRAW2] + [SIDE_MB]:
        j = job_for(g)
        j["id"] += "-r1"
        j["out"] = j["out"].replace(".png", "-r1.png")
        jobs.append(j)
    (BOARD / "chatgpt" / "jobs-v3-redraw2.json").write_text(json.dumps({"jobs": jobs}, ensure_ascii=False, indent=1) + "\n")


REDRAW3 = ["TOP-N1a", "LOW-N3", "P2-N4"]   # Sourabh's body fails (CHANGES.md round 10)


def write_redraw3():
    jobs = []
    for g in GRIDS:
        if g["id"] in REDRAW3:
            j = job_for(g)
            j["id"] += "-b1"
            j["out"] = j["out"].replace(".png", "-b1.png")
            jobs.append(j)
    (BOARD / "chatgpt" / "jobs-v3-body1.json").write_text(json.dumps({"jobs": jobs}, ensure_ascii=False, indent=1) + "\n")


REDRAW5 = ["TOP-N1a", "TOP-N1b", "TOP-N3"]   # puppet figure, size jump (CHANGES.md round 12)


def write_redraw5():
    jobs = []
    for g in GRIDS:
        if g["id"] in REDRAW5:
            j = job_for(g)
            j["id"] += "-pp1"
            j["out"] = j["out"].replace(".png", "-pp1.png")
            jobs.append(j)
    (BOARD / "chatgpt" / "jobs-v3-puppet1.json").write_text(json.dumps({"jobs": jobs}, ensure_ascii=False, indent=1) + "\n")


REDRAW4 = ["DOOR-N", "DOOR-M", "OTS"]   # floor level fails (CHANGES.md round 11)


def write_redraw4():
    jobs = []
    for g in GRIDS:
        if g["id"] in REDRAW4:
            j = job_for(g)
            j["id"] += "-lv1"
            j["out"] = j["out"].replace(".png", "-lv1.png")
            jobs.append(j)
    lv = ("Edit the attached picture only. Keep the camera, house, roof, post, mats, plate, lota, neem, bamboo, mist, "
          "light, Amma's face, saree and pose and the style (Japanese 2D anime storyboard, greyscale) the same. Fix "
          "one thing: the floor levels. The room floor is at the same height as the verandah floor; across the "
          "doorway lies a low wooden sill about a hand high, sitting ON the verandah floor. The doorway's bottom "
          "edge must be level with the verandah floor and the mats, never lower. Amma stands on the sill with both "
          "bare feet seen on it. No text.")
    for n in (1, 2):
        jobs.append({"id": f"S1-42-P{n}-lv1", "aspect": "16:9", "refs": [frame(42, n)], "prompt": lv,
                     "out": f"{REL}/chatgpt/v3-S1-42-P{n}-lv1.png"})
    (BOARD / "chatgpt" / "jobs-v3-level1.json").write_text(json.dumps({"jobs": jobs}, ensure_ascii=False, indent=1) + "\n")


def write_plan():
    lines = ["# Grid plan v3: Do Thaliyan, Scene 1", "",
             "Built by `board/build_prompts.py`. One grid = one camera and one unbroken stretch of time "
             "(continuity process 2C). Layouts: 1 panel = one 16:9 image; 2 = two stacked on a square; 3 = three "
             "stacked on a 2:3 portrait; 4 = 2x2 on 16:9.", "",
             "| Wave | Grid | Camera | Time | Panels | N | Attached (and why it is safe) |", "|---|---|---|---|---|---|---|"]
    for g in GRIDS:
        ps = ", ".join(f"{c:02d}-P{p}" for c, p in g["panels"])
        refs = "<br>".join(f"`{Path(r).name}`: {w}" for r, w, *_ in g["refs"])
        lines.append(f"| {g['wave']} | {g['id']} | {g['cam']} | {LEDGER[g['panels'][0][0]]['time']} | {ps} | "
                     f"{len(g['panels'])} | {refs} |")
    n1 = sum(1 for g in GRIDS if g["wave"] == 1)
    lines += ["", f"{len(GRIDS)} grids ({n1} in wave 1, {len(GRIDS) - n1} in wave 2), "
                  f"{sum(len(g['panels']) for g in GRIDS)} panels, plus 2 set master sheets (wave 0)."]
    (BOARD / "GRIDS-V3.md").write_text("\n".join(lines) + "\n")


def main():
    errs = checks()
    if errs:
        sys.exit("BUILD STOPPED:\n  " + "\n  ".join(errs))
    write_stage()
    write_ledger()
    write_konte()
    write_jobs()
    write_redraws()
    write_redraw3()
    write_redraw4()
    write_redraw5()
    write_plan()
    lens = [len(prompt_for(g)) for g in GRIDS]
    print(f"ok: {len(GRIDS)} grids, {sum(len(g['panels']) for g in GRIDS)} panels, "
          f"prompt length {min(lens)} to {max(lens)} characters")


if __name__ == "__main__":
    main()
