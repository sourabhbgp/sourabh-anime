#!/usr/bin/env python3
"""One source for EKONTE-S1.md and konte.json (Do Thaliyan, Scene 1 re-cut). Run: python3 gen_ekonte.py <film_dir>"""
import json, sys
from pathlib import Path

FILM = Path(sys.argv[1])
PLATE = "on its woven mat on the raised cement verandah floor"

# ---- backgrounds: code -> (camera position, what is drawn once) ----
BG = {
 "DOOR": ("Close on the door from outside, chest height, long lens",
          "Old wooden door filling the right two thirds, house wall, bare bulb on the wall top left of the door, tin roof edge above. Night: warm bulb, blue wall. Morning: pale gold, the bulb still on and weak"),
 "LOW": ("Knee height just outside the threshold, looking up at her, normal lens (old C2)",
         "Door frame dark at the right, the bulb soft at the top, blue night soft on the left"),
 "TOP": ("Straight overhead on the verandah floor (old C3)",
         "Cement floor. Left half: HIS worn mat with a steel lota at its top corner. Right half: HER mat. Warm oval of bulb light, fading across his mat. Bottom edge: the verandah step, so the floor reads as verandah. Same layout night and morning"),
 "P2": ("Floor height at the verandah front edge, looking across HIS mat toward the lane end, long lens (old C7, C10, C11 merged)",
        "HIS mat on the cement verandah floor on the right third, house wall base behind it at the right edge, the wooden post at centre left, and left of the post the open gap: night = blue dark, bamboo shapes; morning = pale gold mist and the lane"),
 "SIDE": ("Floor height, three quarter side on, drawn 16:9 with headroom (old C4, the key frame). Three nested sizes: medium wide, mid, wide",
          "Right third: HER mat by the door, the door frame and house wall edge behind it. Left third: HIS mat, lota, the post. Between and behind: open air past the verandah, the neem, the gap. Night = blue dark with the far cold street light; morning = mist"),
 "LAP": ("Close, looking down at her lap from her own chest height",
         "Her folded legs in the cream saree, her plate " + PLATE + " in the top of the frame, warm bulb light"),
 "FACE-N": ("Close up at her seated eye height, three quarter from her lane side (old C5)",
            "Her face on the right third, 45% of frame width, looking left into two thirds of empty blue night. Warm light on the door-side cheek, blue on the lane side. ONE head drawing, only eyes, brows and mouth change"),
 "POV": ("Her eye height, looking west down the lane (old C6); night, and again in the morning for the villager leaving",
         "The lane runs 10 to 15 m and is swallowed by the neem shadow and the bamboo. Past it shapes only: straw stack, the locked house's wall corner, the pole. Far and small: the cold street light. Bottom right, sharp: the corner of HIS mat and plate on the verandah floor (night: in the last warm light)"),
 "WIDE": ("Across the lane, 1.2 m high, looking straight at the front of the verandah, normal lens (replaces the wrong yard frame of the old S1-08)",
          "The whole verandah front: one step up, cement floor, the door at the right with the bulb beside it, HER mat just left of the door, HIS mat further left by the post, wall behind both, tin roof above. Left quarter of frame: past the post, the dark gap. Nothing on the ground in front of the step"),
 "HIGH": ("Neighbour's roof height, three quarter, with a horizon (never a top or map view)",
          "Upper right: her small pool of warm light on the verandah, the plate on its mat, two mats. Left two thirds: lane, straw stack, the locked door with a small glint on the padlock, pole, the far cold light. A dark bamboo spray in the near corner"),
 "HAND": ("Very close on the floor at HIS mat, long lens, side on (night and morning)",
          "The plate rim sharp on the right half (night: full, roti and rice; morning: empty and clean), the lota at its side, the mat's weave under them, the wall base behind. Left half: night = the edge of the bulb light, then dark; morning = sunlit floor"),
 "BULB": ("Close on the bare bulb, level with it, long lens (old C1)",
          "The bulb on the wall, its wire, the tin roof edge. Soft behind it, far and small: the cold street light, the only other light"),
 "DOG": ("Low in the lane, long lens, about 20 m from the house",
         "The dirt lane in the dark near the straw stack, the bamboo behind, a little cold light from the far street light. No house in frame"),
 "LATCH": ("Very close on the door's edge from outside",
           "The edge of the old door and the frame, an iron chain latch hanging on the outside, warm bulb light from the left"),
 "ROOSTER": ("Medium, eye height, from the verandah looking into the gap",
             "The round rice-straw stack on the empty plot, bamboo behind, pale gold mist, first sun on the top of the stack"),
 "PUMP": ("Long lens from her verandah, across the gap",
          "Past the locked house: a hand pump at the corner of a lived-in house, cut by the frame edge, a thread of cooking smoke, mist"),
 "ARRIVE": ("Across the lane from her house, 1.2 m, looking up the lane toward the fields. He comes from deep screen RIGHT and walks LEFT; her house is ahead of him at the LEFT edge",
            "The dirt lane coming out of the mist from the fields on the right, crop edge and a palmyra far behind; at the LEFT edge of frame, near us, the corner of her verandah step and wall"),
 "V-FACE": ("Medium close up of the villager, three quarter, from her side of the lane",
            "Him on the left half, turned back toward screen right (toward her). Behind him the misty lane, bamboo, the locked house soft"),
 "FACE-LOW": ("Close up from low, looking up at her standing in the doorway (old C12)",
              "Her face on the right third, 45% of frame width, looking down left. Morning sun on the face, dark door behind. ONE head drawing, only eyes, brows and mouth change"),
 "WHEEL": ("Lane level, 20 cm high, side on to the passing bicycle, looking at the house",
           "Dirt lane in the foreground. Behind, in focus: the verandah step, HIS mat and the empty plate on the verandah floor, the wall, the door edge at the right. Morning mist"),
 "OTS": ("In the lane behind the villager, over his shoulder, looking back at the house (old C13)",
         "Left third, dark and soft: his shoulder, ear, gamchha, a milk can on the bicycle handle. Right third: Amma in her doorway, a hand on the door frame. Between them on the verandah floor: the two mats and the empty plate. Far behind, a person walking to the fields, back to us"),
 "FACE-FRONT": ("Tightest close up of the scene, nearly front on, a little above her eye line (old C14)",
                "Her face centre right, 50% of frame width, plain wall and door edge behind, soft morning light. ONE head drawing, only eyes, brows and mouth change"),
}

# ---- grids: code -> (layout, look, canvas) ----
GRIDS = {
 "G01": ("4x2", "Night, door and threshold: closed, ajar, open; her with the two plates; the look back", ["DOOR", "LOW"]),
 "G02": ("4x2", "Night, overhead: the two mats and plates, hands setting them, later cold", ["TOP"]),
 "G03": ("4x2", "Night, floor at his mat: the turn, steam full, thin, none, the hand arriving", ["P2"]),
 "G04": ("4x2", "Night, the key frame and the dark: side-on master, her view of the lane, the high three quarter", ["SIDE", "POV", "HIGH"]),
 "G05": ("4x2", "Night, whole verandah front: she rises, the door closes", ["WIDE"]),
 "G06": ("4x2", "Night, hands close: her hands in her lap, the stranger's wrist and hand at the plate", ["LAP", "HAND"]),
 "G07": ("4x2", "Night, the small things: moths at the bulb, the stray dog in the lane, the door latch", ["BULB", "DOG", "LATCH"]),
 "G08": ("2x2", "Night, big face: the dog bark, hope rising (4 states of one head)", ["FACE-N"]),
 "G09": ("2x2", "Night, big face: hope fading (3 states of the same head) and the look back at the door", ["FACE-N", "LOW"]),
 "G10": ("4x2", "Morning, close on the verandah: the empty plate and the sparrow, the door opening, the overhead", ["P2", "DOOR", "TOP"]),
 "G11": ("4x2", "Morning, the village wakes: rooster, the drunk lota, the bicycle wheel, the pull back in three sizes and the title frame", ["ROOSTER", "HAND", "WHEEL", "SIDE"]),
 "G12": ("4x2", "Morning, the milkman and the lane: he arrives, over his shoulder, he goes away; the woman at the hand pump", ["ARRIVE", "OTS", "POV", "PUMP"]),
 "G13": ("2x2", "Morning, the milkman's face: sees the plate, looks at her, speaks (3 states of one head), then the turn away", ["V-FACE"]),
 "G14": ("2x2", "Morning, big face from low: she sees the plate, the smile starts (one head)", ["FACE-LOW"]),
 "G15": ("2x2", "Morning, big face: the smile complete (low head, 2 states), then the line lands (front head, 2 states)", ["FACE-LOW", "FACE-FRONT"]),
 "G16": ("2x2", "Morning, tightest face: the smile goes (4 states of one head)", ["FACE-FRONT"]),
}

def P(end, bg, grid, brief):
    return {"end": end, "bg": bg, "grid": grid, "brief": brief}

def R(end, bg, src, brief):
    return {"end": end, "bg": bg, "reuse": src, "brief": brief}

# box/end are percent [x, y, w, h] for the first panel (red = start frame, blue = end frame)
PUSH = {"box": [1, 1, 98, 98], "end": [9, 9, 82, 82]}
PULL = {"box": [14, 14, 72, 72], "end": [1, 1, 98, 98]}

CUTS = [
 # ------------------------------------------------------------------ NIGHT
 dict(key='door', secs=2.5, tod="N", size="Close detail", cam="DOOR. Slow push 1.00 to 1.06. Picture at frame one, no black", mv=PUSH,
      action="The door opens and the two plates are the first thing through it.",
      sound="Crickets, a far night bird, no hum. Latch at 0.8 s, creak.",
      panels=[P(0.8, "DOOR", "G01", "Door CLOSED. A warm line of light under it, one moth at the bulb, blue night wall."),
              P(1.6, "DOOR", "G01", "Door AJAR a hand's width: a wedge of warm light, the rim of a steel thali and her fingers show in the gap."),
              P(2.5, "DOOR", "G01", "Door OPEN: AMMA stands in the doorway, a full steel thali held level in EACH hand, face in shadow, head a little bowed.")]),
 dict(key='low', secs=3.0, tod="N", size="Medium close, low angle", cam="LOW. Push 1.00 to 1.08", mv=PUSH,
      action="Habit: she looks at the food, then at his place, then goes down to set it. Face: brows inner ends slightly up, lids heavy, mouth closed with corners slightly down.",
      sound="Bangles, a small ring of steel. Crickets.",
      panels=[P(1.2, "LOW", "G01", "Two full thalis big and soft along the bottom, one in each hand. Her face upper left, 40% of frame width: eyes DOWN on the plates, lids heavy, mouth closed."),
              P(2.0, "LOW", "G01", "Same pose, head locked: eyes LIFT LEFT to his place, inner brow ends up a little more. Steam rises past her chin."),
              P(3.0, "LOW", "G01", "She starts to lower herself: knees bending, shoulders dropping out of the bottom of frame, both plates kept level, eyes on the floor ahead.")]),
 dict(key='topset', secs=4.0, tod="N", size="Insert, top shot", cam="TOP. Locked for the action (hands need a still frame), 2 degree slow turn", mv=None,
      action="Both plates go down on the two mats: hers first, then his. One layout for all four states.",
      sound="Steel on cement at 0.8 s, again at 2.9 s, the second softer.",
      panels=[P(0.8, "TOP", "G02", "Two EMPTY mats. Her knees at the right edge. Her two hands bring plate 1 down, a hand's height above HER mat."),
              P(1.7, "TOP", "G02", "Plate 1 SET on HER mat (right half). Her right hand lets go, her left already holds plate 2 at her knee."),
              P(2.9, "TOP", "G02", "Both hands carry plate 2 ACROSS to the left, low over the floor, half way between the two mats."),
              P(4.0, "TOP", "G02", "Plate 2 SET on HIS mat (left half), beside his lota, her fingertips still on its rim. Both plates steam.")]),
 dict(key='turn', secs=3.5, tod="N", size="Close, floor level", cam="P2. Push 1.00 to 1.08 toward her hands", mv=PUSH,
      action="She turns his plate to face his seat and straightens his lota. Hands only, coming in from the right.",
      sound="Steel scraping a quarter turn on the mat. Bangles.",
      panels=[P(1.0, "P2", "G03", "HIS plate " + PLATE + ", a little askew. Her two hands on its rim, forearms and bangles entering from the right."),
              P(2.2, "P2", "G03", "Her hands TURN the plate a quarter: roti and dal now on the side of his empty seat. Steam bends with the turn."),
              P(3.5, "P2", "G03", "One fingertip straightens the steel lota beside the plate; the other hand is already leaving frame right.")]),
 dict(key='hook', secs=2.5, tod="N", size="Insert, top shot", cam="TOP. Push 1.00 to 1.10 with the 2 degree turn. THE HOOK IMAGE", mv=PUSH,
      action="Hands leave. Two plates, one seat empty.",
      sound="Crickets. Nothing else.",
      panels=[P(0.8, "TOP", "G02", "Her hands WITHDRAW to the right edge. Two full plates on two mats, steam from both."),
              P(2.5, "TOP", "G02", "Hands GONE, only her knees at the right edge. Two plates in the warm oval, HIS at the edge of the light, his mat empty of anyone.")]),
 dict(key='key', secs=5.5, tod="N", size="Medium wide, floor camera (KEY FRAME)", cam="SIDE, medium wide. Drawn 16:9 with headroom so the real move fits: track right 4% plus push 1.00 to 1.10", mv=PUSH,
      action="She settles and waits. Face (profile): inner brow ends up, eyes soft and fixed on his empty mat, lips slightly pressed, shoulders rounded, head tilted a little toward his place.",
      sound="Crickets thin. A far night bird.",
      panels=[P(1.2, "SIDE", "G04", "AMMA seated cross-legged on HER mat, right third, facing left. She pulls her pallu over her shoulder with one hand, eyes down on her own plate. Both plates " + PLATE + ", steaming."),
              P(3.0, "SIDE", "G04", "Hands now loosely holding each other in her lap. Head turned a little left: eyes on HIS empty mat. She is small against the dark behind the post."),
              P(3.8, "SIDE", "G04", "Same pose: a slow BLINK, eyes closed, chin sinks a hair."),
              P(5.5, "SIDE", "G04", "Eyes open again on his mat, lips pressed a little. HOLD. Steam from both plates, a moth shadow on the wall.")]),
 dict(key='steam1', secs=1.5, tod="N", size="Close, floor level", cam="P2. Push 1.00 to 1.06. Her eyeline: what she is looking at", mv=PUSH,
      action="His place. Nobody. The food is hot.",
      sound="Crickets.",
      panels=[P(1.5, "P2", "G03", "No hands. HIS plate turned to his empty seat, " + PLATE + ", lota beside it. STEAM FULL: two thick threads. Dark gap on the left.")]),
 dict(key='bulb', secs=2.0, tod="N", size="Close detail", cam="BULB. Slow push 1.00 to 1.06", mv=PUSH,
      action="Two moths at the only warm light awake in the village.",
      sound="Moth wings ticking on glass. Crickets.",
      panels=[P(1.0, "BULB", "G07", "The bare bulb, two MOTHS circling it, one close, one wide. Far behind, small and cold: the street light."),
              P(2.0, "BULB", "G07", "One moth has LANDED on the wall beside the bulb, its shadow thrown big across the plaster; the other still circles.")]),
 dict(key='lap', secs=3.0, tod="N", size="Close on hands", cam="LAP. Push 1.00 to 1.08", mv=PUSH,
      action="She does not eat. Her hands have nothing to do.",
      sound="Bangles, very small. Cloth.",
      panels=[P(1.0, "LAP", "G06", "Her two old hands resting in her lap, right over left, still. Her own full plate untouched at the top of frame, " + PLATE + "."),
              P(2.0, "LAP", "G06", "The right thumb STROKES the left knuckles once. Bangles slide a little down the wrist."),
              P(3.0, "LAP", "G06", "The fingers PINCH and smooth the edge of her pallu, then stop. The plate still untouched.")]),
 dict(key='hope', secs=5.5, tod="N", size="Close up, three quarter", cam="FACE-N. Push 1.00 to 1.12", mv=PUSH,
      action="A dog barks far left. Hope rises: 'Woh aaya?' Head locked, features only.",
      sound="A dog barks, far left, at 1.5 s (we see it two cuts later). Then quieter than before: the crickets hold their breath.",
      panels=[P(1.5, "FACE-N", "G08", "REST: inner brow ends slightly up, eyes lowered on his plate, lids heavy, mouth closed with corners slightly down. Dry eyes."),
              P(2.3, "FACE-N", "G08", "EYES SNAP up and left to the lane: lids high, the top of the iris showing. Brows and mouth not yet changed."),
              P(4.0, "FACE-N", "G08", "HOPE: inner brow ends lift higher, lips part a hair. Eyes wide on the lane."),
              P(5.5, "FACE-N", "G08", "LISTENING: eyes slide a little further left, searching; lips still parted, breath held.")]),
 dict(key='pov', secs=2.5, tod="N", size="Wide, her view, one point", cam="POV. Push 1.00 to 1.08 toward the dark", mv=PUSH,
      action="Nothing comes.",
      sound="Leaves. No steps.",
      panels=[P(1.3, "POV", "G04", "The dark lane under the neem and bamboo, shapes only, the far cold street light. Bottom right: the corner of HIS plate on its mat on the verandah floor in the last warm light."),
              P(2.5, "POV", "G04", "Same view, later: the bamboo leaves have stirred, a thin ground mist crosses the lane. Still nobody.")]),
 dict(key='dog', secs=3.5, tod="N", size="Medium, low, long lens", cam="DOG. Locked, slow push 1.00 to 1.05. What the sound was", mv=PUSH,
      action="Only a stray dog. An ordinary thin village dog, not a threat. It has just barked at nothing; it barks once more and lies down again.",
      sound="The same bark, near now, once. A low huff. Crickets.",
      panels=[P(0.8, "DOG", "G07", "A thin stray village DOG lying on the dirt lane by the straw stack, already AWAKE: head up, ears pricked, looking away from us down the lane. A little cold light on its back."),
              P(1.6, "DOG", "G07", "It BARKS once more, mouth open, front legs half up. Nothing is there."),
              P(2.6, "DOG", "G07", "It LISTENS, mouth shut, one ear turning. Still nothing. It loses interest."),
              P(3.5, "DOG", "G07", "It SETTLES: head back down on its paws, eyes half shut, tail curled in.")]),
 dict(key='fade', secs=4.0, tod="N", size="Close up, three quarter", cam="FACE-N. Continues the push, 1.12 to 1.18", mv=PUSH,
      action="Hope is taken away the first time. Same head as the dog bark cut.",
      sound="Crickets come back. The far bird.",
      panels=[P(1.3, "FACE-N", "G09", "Lips CLOSE. Inner brows settle back down to rest. Eyes still on the lane."),
              P(2.6, "FACE-N", "G09", "Eyes come DOWN from the lane to his plate. Lids half lowered."),
              P(4.0, "FACE-N", "G09", "Lids heavy, lips pressed together, mouth corners lower than at rest. A long breath out. Dry eyes.")]),
 dict(key='keyret', secs=2.0, tod="N", size="Medium wide, floor camera", cam="SIDE, medium wide. Pull back 1.10 to 1.00 (the reverse of the key frame push)", mv=PULL,
      action="The wait, later. Same frame as the key frame, a different pose.",
      sound="One low held note enters (esraj or bansuri, no melody).",
      panels=[P(2.0, "SIDE", "G04", "Same frame as the key frame: AMMA's head now BOWED, shoulders lower, hands slack in her lap. Both plates " + PLATE + ", only a thin thread of steam left.")]),
 dict(key='steam2', secs=2.5, tod="N", size="Close, floor level", cam="P2. Locked; the two states dissolve over 1 s", mv=None,
      action="Time passes in two drawings: the food goes cold.",
      sound="The held note. Crickets.",
      panels=[P(1.2, "P2", "G03", "HIS plate " + PLATE + ". STEAM THIN: one faint thread. The moth shadow on the wall has moved."),
              P(2.5, "P2", "G03", "STEAM NONE. The dal has a dull skin, the roti edge has curled. Cold.")]),
 dict(key='take', secs=2.5, tod="N", size="Insert, top shot", cam="TOP. Slow pull 1.10 to 1.00", mv=PULL,
      action="She gives up for tonight and takes her own plate.",
      sound="Bangles. Steel lifting off the mat.",
      panels=[P(1.2, "TOP", "G02", "Both plates COLD on the two mats, no steam, both untouched. Her knees at the right edge."),
              P(2.5, "TOP", "G02", "Her two hands take hold of HER plate (right half) and lift it a finger's width. HIS plate stays.")]),
 dict(key='rise', secs=4.0, tod="N", size="Wide, whole verandah", cam="WIDE. Locked wide, slow push 1.00 to 1.06. Full figure, so the rising is seen", mv=PUSH,
      action="An old woman gets up from the floor with a plate in her hands. Slow, practised.",
      sound="Cloth, a small breath of effort, bangles.",
      panels=[P(1.0, "WIDE", "G05", "AMMA seated on HER mat by the door, her plate now in both hands at her chest. HIS plate on its mat to the left, by the post, on the verandah floor."),
              P(2.0, "WIDE", "G05", "HALF RISEN: one knee up, her left hand pressing on the wall for support, the plate held level in her right."),
              P(3.0, "WIDE", "G05", "STANDING, back a little bent, plate at her waist, turned right toward the door. Her mat is bare now."),
              P(4.0, "WIDE", "G05", "One step: she is ON THE THRESHOLD, back to us, a hand on the door frame. Behind her on the verandah: her bare mat, HIS mat with the full cold plate.")]),
 dict(key='look', secs=3.5, tod="N", size="Medium close, low angle", cam="LOW. Push 1.00 to 1.10 onto her face", mv=PUSH,
      action="The long look back at his plate. The end of her night.",
      sound="The held note. No crickets under the look.",
      panels=[P(1.0, "LOW", "G01", "AMMA on the threshold seen from behind and below: her back, the bun, her own plate held at her side, the lit room beyond."),
              P(2.0, "LOW", "G01", "Her head TURNS back over her left shoulder: profile, eyes not yet down."),
              P(3.5, "LOW", "G09", "LOOK BACK, face three quarter in the warm bulb light, 40% of frame width: eyes down left on his plate, inner brows up, lips pressed, chin a little low. Dry eyes.")]),
 dict(key='close', secs=3.5, tod="N", size="Wide, whole verandah", cam="WIDE. Locked. The door is the only thing that moves", mv=None,
      action="The door closes in four states. The bulb stays on. His plate stays out.",
      sound="Hinge, wood on wood. The note holds.",
      panels=[P(0.9, "WIDE", "G05", "AMMA inside the doorway, a dark shape against the room light, pulling the door toward her. HIS plate on its mat on the verandah, left."),
              P(1.7, "WIDE", "G05", "Door HALF closed: her hand on its edge, a sliver of her saree. The wedge of room light on the floor narrows."),
              P(2.6, "WIDE", "G05", "Door a hand's width from shut: a THIN WEDGE of light. The bulb, two mats, one plate."),
              P(3.5, "WIDE", "G05", "Door SHUT, a hair of light at its edge. Only the bulb's pool now: her bare mat, HIS mat and plate by the post on the verandah, the dark gap on the left.")]),
 dict(key='latch', secs=1.5, tod="N", size="Very close", cam="LATCH. Locked", mv=None,
      action="She bolts the door from inside. Her night is over.",
      sound="An iron bolt sliding home. The chain ticks against the wood.",
      panels=[P(0.7, "LATCH", "G07", "The door's edge, a hair of warm room light in the gap, the iron chain latch hanging on the outside."),
              P(1.5, "LATCH", "G07", "The gap goes DARK as the bolt slides across inside. The chain outside trembles from the knock.")]),
 dict(key='high', secs=2.5, tod="N", size="High three quarter", cam="HIGH. Pull back 1.15 to 1.00", mv=PULL,
      action="Nothing. One warm light awake in a sleeping village.",
      sound="Crickets carry on. One far cough from a dark house: they are near enough to hear. No drop to silence, no sting.",
      panels=[P(2.5, "HIGH", "G04", "Her small pool of warm light upper right: the plate on its mat on the verandah, two mats, the shut door. Left two thirds: the lane, straw stack, locked house, pole, the far cold light. With a horizon.")]),
 dict(key='hand1', secs=2.5, tod="N", size="Close, floor level", cam="P2. Push 1.00 to 1.08", mv=PUSH,
      action="The frame is empty first. Then someone is there. Unhurried.",
      sound="One near cricket stops. Cloth.",
      panels=[P(1.2, "P2", "G03", "HIS cold plate on its mat, nobody. The post, the dark gap on the left. EMPTY of any hand."),
              P(2.5, "P2", "G03", "From behind the post, low, at the LEFT edge: fingertips and the edge of a sleeve come out of the dark, still in shadow.")]),
 dict(key='wrist', secs=1.5, tod="N", size="Very close", cam="HAND. Tracks right with the wrist, 3%", mv=None,
      action="A working man's hand. Ordinary, not a ghost, not a thief.",
      sound="Cloth on wood.",
      panels=[P(1.5, "HAND", "G06", "Close on the wrist and forearm passing the post into the first warm light: a frayed cotton cuff, dust on the knuckles, short clean nails. No plate in frame yet.")]),
 dict(key='touch', secs=4.0, tod="N", size="Very close", cam="HAND. Push 1.00 to 1.10. HARD CUT TO BLACK on the touch", mv=PUSH,
      action="The pause, like asking leave. Then the touch.",
      sound="The note ends on the touch.",
      panels=[P(1.0, "HAND", "G06", "The hand, palm down, enters from the left and reaches the edge of HIS plate on its mat. Warm light on the fingers."),
              P(2.2, "HAND", "G06", "HOVER: the hand stops a finger's height above the roti, fingers a little curled. It does not take."),
              P(3.2, "HAND", "G06", "The fingers draw BACK a hair, the hand lowers and turns a little, like a man asking leave."),
              P(4.0, "HAND", "G06", "TOUCH: two fingertips come to rest on the steel rim.")]),
 dict(key='black', secs=3.0, tod="B", size="BLACK", cam="Black. Do not shorten. Fade up 12 frames into the next cut", mv=None,
      action="Black.",
      sound="A steel plate turned on cement, small. 1 s silence. A far rooster, morning birds fade in.",
      panels=[]),
 # ------------------------------------------------------------------ MORNING
 dict(key='mplate', secs=3.5, tod="M", size="Close, floor level", cam="P2, the same frame as the hand cut, in daylight. Push 1.00 to 1.08", mv=PUSH,
      action="The plate is empty. Someone kind ate here: it is wiped clean and set straight.",
      sound="Morning birds. A sparrow chirps close.",
      panels=[P(1.5, "P2", "G10", "Same frame, MORNING: HIS plate EMPTY, wiped clean, set straight " + PLATE + ", the lota moved and drunk. Pale gold mist where the dark was."),
              P(2.6, "P2", "G10", "A SPARROW has landed on the mat beside the plate and pecks one grain of rice."),
              P(3.5, "P2", "G10", "The sparrow FLIES off left, wings open, startled by the rooster.")]),
 dict(key='rooster', secs=1.5, tod="M", size="Medium", cam="ROOSTER. Locked, tiny push", mv=PUSH,
      action="Morning, said by an animal.",
      sound="The rooster, near. Birds.",
      panels=[P(1.5, "ROOSTER", "G11", "A ROOSTER on top of the rice-straw stack, neck stretched, beak open, crowing. Pale gold mist, bamboo behind.")]),
 dict(key='pump', secs=2.0, tod="M", size="Long lens, far", cam="PUMP. Locked", mv=None,
      action="The village is awake thirty metres away, with its back to her.",
      sound="Hand pump: iron squeak, water into a steel bucket. A pressure cooker somewhere.",
      panels=[P(1.0, "PUMP", "G12", "A village WOMAN at the hand pump, BACK TO US, the handle up at the top of its stroke, a steel bucket under the spout."),
              P(2.0, "PUMP", "G12", "Handle DOWN, water falling into the bucket. She does not turn round.")]),
 dict(key='mdoor', secs=3.5, tod="M", size="Close detail", cam="DOOR, the same frame as the opening cut, in daylight. Push 1.00 to 1.06", mv=PUSH,
      action="The same door, the other end of the night.",
      sound="Latch, the same creak. Birds.",
      panels=[P(0.7, "DOOR", "G10", "MORNING. Door CLOSED, sun on the wood, the bulb still on and pale."),
              P(1.4, "DOOR", "G10", "Door AJAR: her hand on its edge."),
              P(2.4, "DOOR", "G10", "Door OPEN: AMMA in the doorway, hair a little loose from sleep, squinting out at the morning, not looking down yet."),
              P(3.5, "DOOR", "G10", "She steps to the threshold edge and STOPS, one hand on the door frame, head starting to tip down.")]),
 dict(key='sees', secs=2.5, tod="M", size="Close up, low angle", cam="FACE-LOW. Push 1.00 to 1.06", mv=PUSH,
      action="She sees it. Head locked, features only.",
      sound="Birds. No music.",
      panels=[P(0.8, "FACE-LOW", "G14", "REST, morning: inner brow ends slightly up, eyes ahead at the lane, lids heavy, mouth closed with corners slightly down."),
              P(1.6, "FACE-LOW", "G14", "Eyes DROP down left, to the floor by the post."),
              P(2.5, "FACE-LOW", "G14", "SEEN: lids lift, brows rise a little, lips part a hair. A small stillness.")]),
 dict(key='mtop', secs=2.5, tod="M", size="Insert, top shot", cam="TOP, the same layout as the night overhead. Push 1.00 to 1.10", mv=PUSH,
      action="Her view. The rhyme of the hook image: last night two full plates, now one empty.",
      sound="Birds.",
      panels=[P(2.5, "TOP", "G10", "MORNING overhead: HER mat bare (right half). On HIS mat (left half) the plate EMPTY, clean, set straight, the lota beside it. Her toes at the right edge.")]),
 dict(key='lota', secs=1.5, tod="M", size="Very close", cam="HAND, the night hand frame in daylight. Push 1.00 to 1.06", mv=PUSH,
      action="He drank the water too.",
      sound="Birds.",
      panels=[P(1.5, "HAND", "G11", "HIS steel LOTA on the mat beside the clean plate rim: empty, one drop on its lip, a wet ring on the weave where it stood before.")]),
 dict(key='smile', secs=5.5, tod="M", size="Close up, low angle", cam="FACE-LOW. Continues the push, 1.06 to 1.18", mv=PUSH,
      action="'Usne khaya.' The smile arrives in order: cheeks, then mouth. Real and small, the old sadness still under it. No tears.",
      sound="Birds. In the last 1 s a bicycle tick starts, far off.",
      panels=[P(1.8, "FACE-LOW", "G14", "Lips close. LOWER LIDS push up, cheeks lift. No smile on the mouth yet. Eyes on the plate."),
              P(3.6, "FACE-LOW", "G15", "MOUTH CORNERS RISE: a small closed smile, crinkle at the eye corners, inner brows still slightly up."),
              P(5.5, "FACE-LOW", "G15", "The smile held through a slow BLINK: eyes closed, smiling, a breath in through the nose.")]),
 dict(key='arrive', secs=3.0, tod="M", size="Medium wide, full figure", cam="ARRIVE. Locked; he walks from deep right toward frame left, where her verandah is", mv=None,
      action="The MILKMAN comes up the lane from the fields, walking his bicycle. About 50, kurta, gamchha, a milk can on the handle. On his own business.",
      sound="Bicycle tick, the milk can knocking, chappals on dirt.",
      panels=[P(1.4, "ARRIVE", "G12", "The MILKMAN small in the mist on the right, walking his bicycle LEFT along the lane, milk can hanging from the handle, eyes on the road."),
              P(3.0, "ARRIVE", "G12", "Nearer and further left, mid step, full figure: his eyes have gone LEFT to the verandah corner at the frame edge. His step slows, it does not stop.")]),
 dict(key='wheel', secs=2.0, tod="M", size="Low, lane level", cam="WHEEL. Pans left 5% with the wheel", mv=None,
      action="He does not stop. He has seen the plate.",
      sound="Tick, tick. Chappals on dirt.",
      panels=[P(1.0, "WHEEL", "G11", "The bicycle wheel and his chappal feet walking it, right of centre, moving left. Behind, sharp: the empty plate on its mat on the verandah floor."),
              P(2.0, "WHEEL", "G11", "Wheel now left of centre, a foot mid step. The empty plate sits exactly between the spokes and the frame edge.")]),
 dict(key='ots', secs=2.5, tod="M", size="Medium wide, over the shoulder", cam="OTS. Push 1.00 to 1.06 past his shoulder toward her. The geography: him, the plate, her", mv=PUSH,
      action="He has passed her door. He looks back.",
      sound="The tick slows.",
      panels=[P(1.2, "OTS", "G12", "His BACK on the left third: shoulder, ear, gamchha, milk can. AMMA small in her doorway on the right third, smiling at the floor. The empty plate on its mat on the verandah between them."),
              P(2.5, "OTS", "G12", "His head TURNS back to the right, profile. Amma's head has come up to him, the smile still on.")]),
 dict(key='vface', secs=4.5, tod="M", size="Medium close up", cam="V-FACE. Slow push 1.00 to 1.06. He looks screen right, she looks screen left", mv=PUSH,
      action="His face: tired, ordinary, a little pity. Not cruel, not a villain. He says it the way you tell someone the bus has gone. P1 to P3 are one head, features only; P4 is a new head drawing (the turn away).",
      dialogue=["VILLAGER (tired, a little pity): Bees saal ho gaye, Amma."],
      sound="Line from 1.6 to 3.6 s. The bicycle tick slows almost to nothing; he never fully stops.",
      panels=[P(0.9, "V-FACE", "G13", "The MILKMAN's face, three quarter, about 50, stubble, gamchha on the shoulder: eyes DOWN on the empty plate, brows drawn a little together, mouth closed."),
              P(1.6, "V-FACE", "G13", "Eyes LIFT to her. Brows ease, the inner ends up a little: he is sorry for her. A breath in."),
              P(3.6, "V-FACE", "G13", "He SPEAKS, mouth open on 'Amma', chin tipped toward her, eyes soft and tired."),
              P(4.5, "V-FACE", "G13", "NEW HEAD: turned a little away from her, toward screen left, mouth closed, eyes down. He is already going.")]),
 dict(key='lands', secs=4.5, tod="M", size="Tightest close up", cam="FACE-FRONT. Push 1.00 to 1.08. His second sentence plays OFF SCREEN over her face", mv=PUSH,
      action="The line lands on her. Head locked, features only.",
      dialogue=["VILLAGER (off screen): Mare hue laut ke nahi aate."],
      sound="Line from 0.3 to 2.6 s. Then only the bicycle tick, moving away left.",
      panels=[P(1.5, "FACE-FRONT", "G15", "The small smile STILL THERE, eyes turned left on him, inner brows slightly up."),
              P(2.8, "FACE-FRONT", "G15", "A BLINK of not understanding: brows up a hair, the smile unchanged but no longer alive."),
              P(4.5, "FACE-FRONT", "G16", "The smile STIFF: mouth corners still up, lips tight, the light gone out of the eyes (lids a hair lower).")]),
 dict(key='away', secs=3.0, tod="M", size="Wide, her view", cam="POV, the night lane frame in morning light. Slow push 1.00 to 1.05", mv=PUSH,
      action="He goes on toward the village. He does not look back again.",
      sound="Bicycle tick fading left. Birds go on, uncaring.",
      panels=[P(1.5, "POV", "G12", "MORNING, her view down the lane: the MILKMAN's back, walking his bicycle away past the bamboo. Bottom right: the corner of HIS mat and the empty plate on the verandah floor."),
              P(3.0, "POV", "G12", "He is SMALL now, passing the locked house, half lost in the mist. The lane empty behind him.")]),
 dict(key='goes', secs=6.5, tod="M", size="Tightest close up", cam="FACE-FRONT. Continues the push, 1.08 to 1.20, stops 1.5 s before the cut. THE HOLD", mv=PUSH,
      action="The smile goes, in the order it came, reversed. Hope is taken away the second time. She does not answer. Dry eyes.",
      sound="At 4.5 s the night note returns, a second note under it.",
      panels=[R(1.2, "FACE-FRONT", ("lands", 3), "the stiff smile, eyes left where he was."),
              P(3.0, "FACE-FRONT", "G16", "Mouth corners SINK to level. Eyes still left."),
              P(4.8, "FACE-FRONT", "G16", "CHEEKS DROP, inner brows pull up and together. The folds beside the mouth deepen."),
              P(6.5, "FACE-FRONT", "G16", "Eyes LOWER to the plate on the floor, lips press together, chin pushed up. Holding it in. Dry eyes, no wet shine.")]),
 dict(key='mplate2', secs=2.0, tod="M", size="Close, floor level", cam="P2. Slow push 1.00 to 1.05", mv=PUSH,
      action="The same empty plate. A minute ago it was an answer.",
      sound="The two notes. Birds.",
      panels=[R(2.0, "P2", ("mplate", 1), "the empty plate, clean, set straight on its mat on the verandah floor.")]),
 dict(key='title', secs=8.0, tod="M", size="Medium wide pulling to wide", cam="SIDE, the key frame's angle in morning light. ONE straight pull back 3.0 to 1.0 through three nested drawings (medium wide inside mid inside wide), no dissolve between angles. Title from 5.5 s", mv=PULL,
      action="She stands where she is. The village wakes thirty metres away and nobody looks. TITLE: DO THALIYAN.",
      sound="The theme opens in full for the first time. Birds under.",
      panels=[P(1.8, "SIDE", "G11", "MEDIUM WIDE, the exact key frame in morning light: two empty mats, HIS empty plate on its mat, the post. AMMA standing in the door at the right edge, head a little bowed, shoulders dropped."),
              P(3.8, "SIDE", "G11", "MID, same angle, wider: the whole verandah, the tin roof, the bulb still on, the neem. Amma full figure in the doorway, 35% of frame height."),
              P(5.5, "SIDE", "G11", "WIDE, same angle: house on the right third, Amma 15% of frame height. The lane runs left and OUT of frame through the gap: bamboo, straw stack, locked house, pole, roof corners, cooking smoke, a woman at a hand pump with her back turned, the villager tiny, going away."),
              P(8.0, "SIDE", "G11", "Same WIDE with the TITLE: 'DO THALIYAN' in wide spaced Latin capitals in the pale sky above the gap. A bird crosses. Hold.")]),
]

MOTION = {
 "door": "FX: two moths circle the bulb, the glow breathes 2%. MID: the door (drawn states), the light wedge widening on the floor. BG: neem leaves just in frame top left.",
 "low": "CHAR: steam rising from both plates past her face, saree edge and loose hair strands in a light breeze, a blink. FX: bulb glow breathing. BG: soft dark leaves, left.",
 "topset": "CHAR: hands and plates (drawn states), bangles sliding. FX: steam from each plate as it lands, one moth shadow crossing the floor. MID: the warm oval breathes 2%.",
 "turn": "CHAR: hands, bangles. FX: steam bending with the turn, dust in the bulb light. BG: bamboo leaves stirring in the dark gap. FG: the post, parallax.",
 "hook": "FX: steam from both plates drifting a little left with the breeze, a moth shadow crossing his mat. MID: the oval of light breathes 2%. CHAR: her knees shift a hair as she sits back.",
 "key": "FG: the post, parallax under the track. CHAR: breathing, pallu edge and hair strands, the blink. FX: steam from both plates, a moth shadow on the wall, bulb glow. BG: neem leaves, thin mist low in the gap, the far street light steady.",
 "steam1": "FX: steam full and rising, dust in the light. BG: bamboo leaves, mist. FG: the post, parallax.",
 "bulb": "FX: the moths (sprites) and their moving shadows, glow breathing 2 to 3%, a few dust specks. BG: the tin roof edge still; a bamboo leaf crosses the far street light.",
 "lap": "CHAR: the thumb, the bangles, saree cloth lifting a little with her breath. FX: a last thread of steam from her plate at the top of frame.",
 "hope": "CHAR: loose hair strands moving on the lane-side cheek, her breath stopping on the bark (shoulders still). BG: soft leaves, out of focus. FX: bulb glow on the door-side cheek.",
 "pov": "BG: neem and bamboo leaves, ground mist crossing the lane right to left, a faint halo on the street light, slow cloud drift. MID: steam from his plate, bottom right. FX: one moth passes close to the lens.",
 "dog": "CHAR: the dog's ears, flank breathing, tail. BG: bamboo leaves, straw ends lifting on the stack. FX: thin mist low on the lane, a little dust where it shifts.",
 "fade": "CHAR: hair strands, the long breath out (shoulders sink 2 px). BG: soft leaves. FX: bulb glow.",
 "keyret": "CHAR: slow breathing, pallu edge. FX: the last thread of steam, moth shadow in a new place, bulb glow. BG: leaves, mist a little thicker than before. FG: the post, parallax.",
 "steam2": "FX: steam thinning to nothing across the dissolve, the moth shadow moved, dust. BG: bamboo, mist. Time is told by what stops moving.",
 "take": "CHAR: her hands, bangles. FX: no steam now (its absence is the point), a moth shadow, the light oval breathing.",
 "rise": "CHAR: the whole rising (drawn states), saree fall settling after each state. FX: moths at the bulb, glow. BG: tin roof still, neem leaves at the top left, mist in the gap on the left.",
 "look": "CHAR: the head turn (drawn), hair strands, pallu edge. BG: warm room light steady behind her. FX: one moth near the bulb at the top of frame, glow.",
 "close": "MID: the door, the wedge of light narrowing on the floor. FX: moths, glow breathing. BG: leaves, mist entering from the left. CHAR: her shadow leaving the floor.",
 "latch": "MID: the chain latch swinging and settling (the chain is its own whole layer, 2 drawn states and a small swing). FX: the hair of light going out, a moth shadow passing.",
 "high": "FX: the pool of light breathing, moths as two specks, ground mist drifting across the lane. BG: leaves on neem and bamboo, straw ends, slow cloud drift, the street light steady. FG: the bamboo spray swaying.",
 "hand1": "BG: bamboo leaves, mist in the gap. FG: the post, parallax. FX: bulb glow, dust. CHAR: the fingers come no faster than the mist drifts.",
 "wrist": "CHAR: the wrist travelling, the frayed cuff threads trembling. FX: dust in the first warm light. FG: the post edge, parallax.",
 "touch": "CHAR: the hand (drawn states), a small tremor in the hover. FX: dust in the light, glow breathing, his shadow sliding onto the mat ahead of the hand. Nothing else moves.",
 "black": "None. Black, sound only.",
 "mplate": "CHAR: the sparrow (hops, pecks, flies). FX: gold mist drifting where the dark was, dust in the first sun, morning light warming across the cut. BG: bamboo leaves. FG: the post, parallax.",
 "rooster": "CHAR: the rooster's neck and wattles on the crow, tail feathers. BG: bamboo leaves, straw ends. FX: mist drifting, the sun edge growing on the stack, two small birds crossing the sky.",
 "pump": "CHAR: her arm and the pump handle (2 states), her saree end. FX: water falling and splashing in the bucket, the cooking smoke thread leaning, mist. FG: soft bamboo leaves crossing the lens.",
 "mdoor": "MID: the door (drawn states), sunlight sliding across the wood as it opens. CHAR: hair loose from sleep, saree edge. FX: dust in the sun, the pale bulb steady. BG: neem leaf shadows moving on the wall.",
 "sees": "CHAR: hair strands in the morning breeze, a blink before the eyes drop. BG: the dark doorway, still. FX: leaf shadows moving on her shoulder, light rising.",
 "mtop": "FX: leaf shadows moving across the floor and the empty plate, a glint sliding on the steel as the light rises. CHAR: her toes, saree hem at the right edge.",
 "lota": "FX: the drop on the lip swelling and falling, the glint on the steel, leaf shadows. MID: the wet ring drying at its edge.",
 "smile": "CHAR: hair strands, saree edge, the breath in. FX: leaf shadows on her shoulder, sunlight a little stronger by the end. BG: still.",
 "arrive": "CHAR: his walk (2 mid-step poses, his layer sliding), the milk can swinging, gamchha end. FX: mist parting round him, dust at his feet. BG: crop tops and palmyra leaves, a bird crossing. MID: wheel spokes turning.",
 "wheel": "FG: the wheel turning, spokes flashing, his feet. MID: the plate and verandah holding still behind (the camera pans with the wheel). FX: dust from the tyre, mist. BG: leaf shadows on the wall.",
 "ots": "FG: his shoulder layer drifting left with parallax, the milk can swinging. CHAR: her head lifting (2 states), saree edge. BG: the far walker's back moving away, mist, a bird. FX: leaf shadows on the verandah.",
 "vface": "CHAR: mouth shapes on the line, gamchha end and hair in the breeze, a swallow. BG: mist drifting behind him, bamboo leaves, soft. FX: morning light on one side of his face.",
 "lands": "CHAR: hair strands only, breath held. FX: leaf shadows slow on the wall behind. Keep everything else quiet: the eyes own the frame.",
 "away": "CHAR: his back getting smaller (layer sliding and shrinking), the wheel. FX: mist closing behind him. BG: bamboo and neem leaves, cooking smoke far off, birds crossing. MID: leaf shadows on the plate corner.",
 "goes": "CHAR: hair strands, one slow breath out as the eyes lower, a swallow at the throat. FX: leaf shadows, the light steady now. Nothing else: this is the hold.",
 "mplate2": "FX: leaf shadows crossing the empty plate, mist thinning. BG: bamboo leaves. FG: the post, parallax. The sparrow does not come back.",
 "title": "FG, MID, BG: the three nested plates pull back at different rates (true parallax). CHAR: saree edge, her stillness. FX: mist over the gap, cooking smoke thread, the sun edge growing on the tin roof. BG: birds crossing, slow cloud drift, the milkman tiny and going, the pump woman's arm.",
}

# ---------------------------------------------------------------- derive
for i, c in enumerate(CUTS, 1):
    c["id"] = f"S1-{i:02d}"
    c.setdefault("dialogue", [])
    t0 = 0.0
    for j, p in enumerate(c["panels"], 1):
        p["n"] = j
        p["t0"], p["t1"] = t0, p["end"]
        t0 = p["end"]
        p["img"] = f"frames-ek/{c['id']}-P{j}.png"
    if c["panels"]:
        assert abs(t0 - c["secs"]) < 1e-6, (c["id"], t0, c["secs"])
        ts = [p["end"] for p in c["panels"]]
        assert ts == sorted(ts), c["id"]
t = 0.0
for c in CUTS:
    c["start"] = t
    t += c["secs"]
TOTAL = t
byid = {c["id"]: c for c in CUTS}
bykey = {c["key"]: c for c in CUTS}
K = lambda k: bykey[k]["id"]
for c in CUTS:
    c["motion"] = MOTION[c["key"]]
assert set(MOTION) == set(bykey)
for c in CUTS:
    for p in c["panels"]:
        if "reuse" in p:
            sk, sp = p["reuse"]
            src = bykey[sk]["panels"][sp - 1]
            assert "reuse" not in src and src["bg"] == p["bg"], (c["id"], p["n"])
            p["brief"] = f"REUSE of {bykey[sk]['id']} P{sp} (no new drawing): " + p["brief"]
            p["img"] = src["img"]

panels = [(c, p) for c in CUTS for p in c["panels"]]
new = [(c, p) for c, p in panels if "reuse" not in p]
ncuts, npan, nnew = len(CUTS), len(panels), len(new)
grid_members = {g: [(c, p) for c, p in new if p["grid"] == g] for g in GRIDS}
for g, (lay, look, bgs) in GRIDS.items():
    cap = 8 if lay == "4x2" else 4
    assert len(grid_members[g]) == cap, (g, len(grid_members[g]), cap)
    assert {p["bg"] for _, p in grid_members[g]} <= set(bgs), (g, {p["bg"] for _, p in grid_members[g]})
assert sum(len(v) for v in grid_members.values()) == nnew
assert all(p["bg"] in BG for _, p in panels)
assert 30 <= ncuts <= 45 and 80 <= npan <= 110, (ncuts, npan)
set5 = bykey["topset"]["start"] + bykey["topset"]["panels"][3]["t0"]   # plate 2 on his mat
assert set5 <= 10.0, set5

def at(key, pn=None):
    c = bykey[key]
    return c["start"] + (c["panels"][pn - 1]["t0"] if pn else 0)

def mmss(s):
    return f"{int(s // 60)}:{s % 60:04.1f}"

night = sum(c["secs"] for c in CUTS if c["tod"] == "N")
morn = sum(c["secs"] for c in CUTS if c["tod"] == "M")
drawn_cuts = [c for c in CUTS if c["panels"]]
longest = sorted(CUTS, key=lambda c: -c["secs"])[:3]

# ---------------------------------------------------------------- konte.json
konte = {"title": "Do Thaliyan: Scene 1 e-konte (re-cut 2)", "fps": 24, "aspect": "16:9", "cuts": []}
for i, c in enumerate(CUTS):
    kc = {"id": c["id"], "secs": c["secs"]}
    if i == 0:
        kc["scene"] = "Scene 1: Do Thaliyan"
    kp = []
    for p in c["panels"]:
        d = {"img": p["img"], "note": f"{p['t0']:.1f} to {p['t1']:.1f} s · {p['bg']} · {p['brief']}"}
        if p["n"] == 1 and c.get("mv"):
            d.update(c["mv"])
        kp.append(d)
    kc["panels"] = kp
    kc["action"] = c["action"]
    # ekonte.py has no motion row, so the motion line also rides in the camera text; "motion" is the clean field
    kc["camera"] = f"{c['size']}. {c['cam']}. MOTION: {c['motion']}"
    kc["motion"] = c["motion"]
    kc["dialogue"] = c["dialogue"]
    kc["sound"] = c["sound"]
    konte["cuts"].append(kc)

# ---------------------------------------------------------------- markdown
def ids(*ks):
    return ", ".join(K(k) for k in ks)

reused = [c["id"] + (f" P{p['n']}" if len(c["panels"]) > 1 else "") for c, p in panels if "reuse" in p]
L = []
A = L.append
A("# Do Thaliyan, Scene 1: e-konte (re-cut 2)")
A("")
A("Director pass, 2026-11-12, after Sourabh's notes on `render/s1-v1.mp4`. Text only, nothing drawn. Beats, place, floor")
A("plan and face arc are unchanged (`story/opening-scene-sourabh.md`, `PLACE-ISOLATION.md`, `board/reviews/expressions-s1.md`).")
A("This file replaces the shot list in `OPENING-DIRECTOR.md` section 4. The page data is `board/konte.json`")
A("(`python3 .claude/skills/rough-board/scripts/ekonte.py projects/film-01-do-thaliyan/board`).")
A("")
A("## 1. What changed and why")
A("")
A("| Problem in cut 1 | Change |")
A("|---|---|")
A(f"| 18 drawings over 131 s, about 7 s each: slow, few frames | **{ncuts} cuts, {npan} panels, {mmss(TOTAL)} ({TOTAL:.1f} s).** A new picture about every {TOTAL / npan:.1f} s, a new cut every {TOTAL / ncuts:.1f} s |")
A("| Old S1-08: the plate sat out in the yard, away from the house | That camera (yard foreground) is gone. The night exit is now the WIDE frame: the whole verandah front, both mats on the verandah floor by the door. No frame in this board has a plate on the ground |")
A(f"| The hand already touched the plate in its first frame | Empty frame, fingertips from the dark, wrist, reach, hover, draw back, touch: 7 panels over 3 cuts ({mmss(at('hand1'))} to {mmss(at('black'))}) |")
A("| The key frame barely moved (square drawing) | Drawn 16:9 with headroom, 4 states (settles, looks at his mat, blink, hold), and the wait returns to it once more with her head bowed |")
A("| Face changes inside shots had no drawings | Dog bark 4 states, hope fading 3, sees the plate 3, smile arriving 3, line landing 3, smile going 3: all on a locked head, eyes, brows and mouth only |")
A("| The door never moved | Night: closed, ajar, open. Night exit: pulling, half, wedge, shut, then the latch. Morning: closed, ajar, open, she stops |")
A("| Steam never thinned | Full, thin, none, as three drawings of his plate on one background |")
A("| The ending was a dissolve between two angles | Medium wide, mid and wide drawn from ONE angle (the key frame's), nested, so it is one real pull back |")
A("| 14 s of bulb and door before the plates | The plates are in her hands at 1.6 s and both on the mats by "
  f"{set5:.1f} s. The hook image (two plates, one seat empty) holds from {at('hook'):.1f} s. No black at the start |")
A(f"| Small things were only heard, or not there (Sourabh's later note: show them) | Each gets its own short cut: moths at the bulb ({K('bulb')}), her hands ({K('lap')}), the stray dog that barked ({K('dog')}), the latch ({K('latch')}), the sparrow ({K('mplate')}), the rooster ({K('rooster')}), the hand pump woman ({K('pump')}), the drunk lota ({K('lota')}) |")
A(f"| The milkman was a shoulder and an ear | He has his own shots: arriving with bicycle and milk can ({K('arrive')}), the wheel passing the plate ({K('wheel')}), over his shoulder ({K('ots')}), his FACE as he says it ({K('vface')}: tired, a little pity, no sneer), going away ({K('away')}) |")
A("| Shots felt like still pictures (Sourabh's later note: nothing still) | Every cut has a Motion line naming what moves on which layer; section 9 is the motion plan |")
A("")
A("**Assumptions I took (routine calls):**")
A("- The beats are not reordered. The hook research (`docs/research/youtube-film-hooks.md`) offers a morning-first")
A(f"  flash-forward (option C); this board is option A, plates first, because the brief says keep the beats. C can be")
A(f"  cut later from these same drawings ({ids('mplate', 'vface', 'lands')} are its teaser). I would test it on the animatic.")
A("- The milkman's line is split: the first sentence on his face, the second off screen over her face. Words unchanged.")
A("- He crosses in front of the house from the fields (screen right) to the village (screen left), on the lane")
A("  `PLACE-ISOLATION.md` drew in front of the verandah. The hand still comes from the dark on the left.")
A("- Each mat holds its plate (his mat also his lota), as in the current board frame of the key shot. She sits on hers.")
A("- The far cough is heard, not shown: a lit or coughing window would break 'her bulb is the only warm light awake',")
A(f"  and a dark window is a picture of nothing. It sits in the sound of {K('high')}.")
A("- The dog is shown AFTER her hope and the empty lane, so the picture itself takes the hope away: it was only a dog.")
A("")
A("**Density reference (my own knowledge of published Ghibli, Shinkai and Hosoda e-konte, not checked today):** a cut")
A("gets one panel only when nothing changes in it. Any action gets a panel per key pose (start, each change, end), a")
A("camera move gets its start and end frames marked on the drawing, and long acting cuts run to 4 to 8 panels. Feature")
A("cuts average roughly 4 to 5 s. This board follows that: 1 panel for a held insert, 3 to 4 for anything that acts.")
A("")
A("## 2. Pacing math")
A("")
A("| | Cut 1 | This board |")
A("|---|---|---|")
A(f"| Length | 131 s | {TOTAL:.1f} s ({mmss(TOTAL)}) |")
A(f"| Cuts | 15 + black | {ncuts - 1} + black |")
A(f"| Pictures | 18 | {npan} panels ({nnew} new drawings, {npan - nnew} reused) |")
A(f"| Average cut | 8.5 s | {TOTAL / ncuts:.1f} s |")
A(f"| Average time per picture | 7.3 s | {TOTAL / npan:.1f} s |")
A(f"| Night, black, morning | 82, 3, 46 s | {night:.1f}, 3, {morn:.1f} s |")
A(f"| Plates on screen | 0:07 | 0:01.6 (in her hands), {set5:.1f} s (both on the mats) |")
A(f"| First big face | 0:07 | {mmss(at('low'))} |")
A(f"| The hand | 1:15 | {mmss(at('hand1', 2))} (first fingertips), touch and black at {mmss(at('black'))} |")
A(f"| The line | 1:41 | {mmss(at('vface') + 1.6)} |")
A(f"| Title | 2:06 | {mmss(at('title', 4))} |")
A("")
A("Cuts over 4.5 s, and why they earn it: " + "; ".join(
    f"{c['id']} {c['secs']:.1f} s" for c in CUTS if c["secs"] > 4.5) + " (the key frame, the dog bark on her face, the smile arriving, the smile going, the pull back). "
  "Everything else is 4.5 s or less.")
A("")
A("## 3. Fixed rules for every panel")
A("")
A("- **Floor plan:** house and door screen RIGHT, lane and dark screen LEFT. Her mat is just left of the door, his mat")
A("  further left by the post, at the edge of the bulb light. Amma looks LEFT at everything she hopes for.")
A("- **Plates:** always on the mats, on the raised cement verandah floor, wall behind, door to the right. Never on the")
A("  ground, never in the yard. Every panel brief that shows a plate says so again on purpose.")
A("- **Amma:** as `amma-face-master.png`: about 70, weathered, realistic eye size, dry eyes always. Rest face = inner")
A("  brow ends slightly up, mouth corners slightly down.")
A("- **Face cuts:** one head drawing per background code; states change eyes, brows and mouth only.")
A("- **The hand:** a working man's hand, warm lit, slow, asks before it touches. No figure, no eyes, no silhouette.")
A("- **The milkman:** about 50, kurta, gamchha, stubble, tired. Pity, never a sneer. He slows, he never stops for long.")
A(f"- **Transitions:** soft cuts of 4 to 6 frames inside a location, 12 frame dissolves where time passes (into {ids('keyret', 'steam2', 'high')}),")
A(f"  one hard cut ({K('touch')} to black). States inside a cut change by 8 to 12 frame crossfades.")
A("")
A("## 4. Backgrounds (draw once, change only the character or the prop)")
A("")
A("| Code | Camera | The background | Used by | Panels |")
A("|---|---|---|---|---|")
both = []
for code, (cam, desc) in BG.items():
    users = [c for c in CUTS if any(p["bg"] == code for p in c["panels"])]
    n = sum(1 for _, p in panels if p["bg"] == code)
    tods = {c["tod"] for c in users}
    when = "night and morning" if tods == {"N", "M"} else ("night" if tods == {"N"} else "morning")
    if tods == {"N", "M"}:
        both.append(code)
    A(f"| **{code}** | {cam} | {desc} | {', '.join(c['id'][3:] for c in users)} ({when}) | {n} |")
A("")
A(f"{len(BG)} backgrounds carry {npan} panels. {len(both)} of them ({', '.join(both)}) are used both at night and in the morning:")
A("the morning rhymes the night frame for frame, and the background is drawn once and regraded.")
A("")
A("## 5. The cuts")
A("")
A("Times inside a cut are seconds from the start of that cut. `BG` is the background code from section 4. In Motion lines:")
A("FG = foreground layer, MID = the layer the action is on, BG = background layer, CHAR = on the character.")
A("")
sec_titles = {"door": "### Night: she sets two plates", "key": "### Night: the wait", "take": "### Night: she goes in",
              "hand1": "### Night: the hand", "mplate": "### Morning: the empty plate", "arrive": "### Morning: the milkman",
              "title": "### Title"}
for c in CUTS:
    if c["key"] in sec_titles:
        A(f"{sec_titles[c['key']]} ({mmss(c['start'])})")
        A("")
    A(f"**{c['id']}** · {c['secs']:.1f} s · {mmss(c['start'])} to {mmss(c['start'] + c['secs'])} · {c['size']}")
    A(f"- Camera: {c['cam']}")
    A(f"- Action: {c['action']}")
    for d in c["dialogue"]:
        A(f"- Dialogue: **{d}**")
    A(f"- Sound: {c['sound']}")
    A(f"- Motion: {c['motion']}")
    if c["panels"]:
        A("")
        A("| Panel | Time | BG | Draw |")
        A("|---|---|---|---|")
        for p in c["panels"]:
            A(f"| P{p['n']} | {p['t0']:.1f} to {p['t1']:.1f} | {p['bg']} | {p['brief']} |")
    A("")

A("## 6. Check against the known failures")
A("")
A("| Failure | Where it is fixed |")
A("|---|---|")
A(f"| Plate in the yard (old S1-08) | {ids('rise', 'close')} (WIDE: verandah front), {K('look')} (look back), {K('high')} (plate on its mat on the verandah) |")
A(f"| Hand touching from frame one | {K('hand1')} P1 empty, P2 fingertips; {K('wrist')} wrist; {K('touch')} reach, hover, draw back, touch |")
A(f"| Key frame barely moves | {K('key')} four states on a 16:9 drawing, {K('keyret')} returns to it |")
A(f"| Eyes to the lane | {K('hope')} P1 to P4, answered by {K('pov')} and {K('dog')}, undone in {K('fade')} |")
A(f"| Smile arriving | {K('sees')} P1 to P3 (sees), {K('smile')} P1 to P3 (cheeks, mouth, blink) |")
A(f"| Smile going | {K('lands')} P1 to P3 (still, blink, stiff), {K('goes')} P2 to P4 (corners, cheeks and brows, eyes down) |")
A(f"| Door never moves | {K('door')} (3 states), {K('close')} (4 states) and {K('latch')}, {K('mdoor')} (4 states) |")
A(f"| Steam never thins | {K('steam1')} full, {K('steam2')} thin and none; {K('keyret')} a last thread on the wide |")
A(f"| Ending a dissolve | {K('title')}: three nested sizes from one angle, one pull back |")
A(f"| Milkman faceless, dog only heard, details missing | {ids('arrive', 'wheel', 'ots', 'vface', 'away')}; {K('dog')}; {ids('bulb', 'lap', 'latch', 'rooster', 'pump', 'lota')} |")
A("")
A("## 7. For Sourabh to decide")
A("")
A(f"1. **Length.** {mmss(TOTAL)} with the hand at {mmss(at('hand1', 2))}. If it feels long on the animatic, the first cuts to drop are")
A(f"   {K('bulb')} (moths), {K('lap')} (hands), {K('pump')} (hand pump) and {K('wheel')} (wheel): "
  f"{sum(bykey[k]['secs'] for k in ('bulb', 'lap', 'pump', 'wheel')):.0f} s, no beat lost.")
A("2. **Opening order.** Plates first (this board) or morning first (option C in the hook research). My call: cut this")
A("   board first, then try C from the same drawings before any final art.")
A(f"3. **The line split** across two cuts (second sentence over her face). If the voice take reads better unbroken,")
A(f"   {K('vface')} takes the whole line and {K('lands')} starts on the silence.")
A(f"4. **The milkman's face.** Showing it risks making him the villain of the scene; the brief in {K('vface')} is written against")
A("   that (pity first, then the words). If the drawing comes out hard or mocking, redraw it; do not hide him again.")

A("")
A("## 8. Grid plan")
A("")
A("- **4x2 grid** (8 panels): 4 columns by 2 rows on the 3:1 canvas we already use (2172 x 724). Each cell is 3:2;")
A("  compose inside the middle 16:9 band of the cell and crop to it. Used for action, props and wide frames.")
A("- **2x2 grid** (4 panels): on the 16:9 canvas (1672 x 941). Each cell is exactly 16:9, about twice the size of a")
A("  4x2 cell. Used only for big faces, where the expression must read.")
A("- Every grid shares one light (night or morning) and one kind of place. Inside a grid, panels with the same BG code")
A("  are the same camera: say 'same background, only the character or prop changes' in the prompt, and for face grids")
A("  'same head, same size, same place in all cells, only eyes, brows and mouth change'.")
A("- Attach `amma-face-master.png` to every grid with Amma and `anchor-lane.png` to every grid with the place.")
A("- Cell order is reading order: top row left to right, then the bottom row.")
A("- **Heads that span two grids** (night face G08 then G09; morning low face G14 then G15; morning front face G15 then")
A("  G16): generate in that order and attach the earlier grid as the head reference, with 'same head as the attached'.")
A("- **Backgrounds used night and morning** (DOOR, TOP, P2, SIDE, POV, HAND): draw the night grid first (G01 to G06),")
A("  then attach it to the morning grid (G10, G11, G12) with 'same camera and layout, morning light'. Otherwise")
A("  'drawn once' will not hold and the rhymes will not line up.")
A("")
A("| Grid | Layout | Look (shared location and light) | Cells in order |")
A("|---|---|---|---|")
for g, (lay, look, bgs) in GRIDS.items():
    cells = ", ".join(f"{c['id'][3:]}-P{p['n']}" for c, p in grid_members[g])
    A(f"| **{g}** | {lay} | {look} | {cells} |")
n42 = sum(1 for v in GRIDS.values() if v[0] == "4x2")
n22 = len(GRIDS) - n42
A("")
A(f"**Total: {len(GRIDS)} images** ({n42} grids of 4x2 = {n42 * 8} panels, {n22} grids of 2x2 = {n22 * 4} panels) for "
  f"{nnew} new drawings. {npan - nnew} panels reuse a drawing ({', '.join(reused)}). No cell is empty.")
A("")
A("Suggested order: G02 and G03 first (the two plates, his plate, the hand: they answer Sourabh's first two notes), then")
A("G04 (key frame), then the face grids (G08, G09, G13 to G16), then the rest.")
A("")
A("## 9. Motion plan (nothing is a still picture)")
A("")
A("Every cut carries its camera move, its drawn states, and at least two ambient motions on different layers (its Motion")
A("line). All of it is gentle: slow, small, believable. Nothing here may read as horror.")
A("")
A("**Layers to draw final art in** (so each can move on its own; a background is never baked together with what moves):")
A("")
A("| Layer | What is on it | How it moves |")
A("|---|---|---|")
A("| FG | The post, a bamboo spray, the milkman's shoulder or wheel, a plate rim in front | Parallax against MID under every push or track (moves 1.5 to 2x the camera) |")
A("| MID | The verandah, mats, plates, lota, door, wall: the stage | Carries the camera move. Door, plates and props change by drawn states |")
A("| CHAR | Amma, the milkman, the hand, dog, sparrow, rooster | Drawn states, plus the small life below |")
A("| BG | Neem, bamboo, straw stack, locked house, pole and wire, far roofs, sky | Slower parallax (0.5x), leaves and mist |")
A("| FX | Steam, mist, dust, moths and their shadows, light | Separate transparent layers over the art, never painted into it |")
A("")
A("**The ambient kit** (each is one small reusable piece, built once):")
A("")
A("| Motion | Layer | Where | How much |")
A("|---|---|---|---|")
A("| Neem and bamboo leaves in a light breeze | BG, FG spray | Every exterior frame with trees | Leaf clusters cut out as whole separate layers over a clean plate, each swaying 2 to 4 px at 1080p, 3 to 5 s cycles, out of phase; never a bend or skew of part of the painting |")
A("| Saree edge, pallu and loose hair strands | CHAR | Every Amma frame | Drawn as 2 to 3 hair and hem states per head, crossfaded slowly. No part warps of the still (house rule) |")
A("| Breathing, blinks | CHAR | Every held face and figure | Breathing = the whole character layer rising 1 to 2 px over 4 s (or 2 drawn states), never a stretch of the chest; a blink every 4 to 6 s, drawn |")
A("| Steam | FX | Both plates while hot | 3 to 4 drawn steam shapes looped and drifting up; full, then thin, then none (the particle version read as bars of light: do not reuse it) |")
A("| Ground mist | FX | Night lane, all morning wides | One wide soft plate drifting 6 to 10 px per second; stronger than cut 1, where nobody saw it |")
A("| Moths and their shadows | FX | Bulb frames and any frame with the bulb | 2 sprites on slow loops; a soft shadow crossing the wall or floor now and then |")
A("| Bulb glow breathing | FX | All night frames with the bulb pool | Brightness 2 to 3% over 5 to 7 s, smooth sine. Never a flicker, never a dropout |")
A("| Dust in the light | FX | Bulb pool at night, sun shafts in the morning | A few slow specks, only inside the light |")
A("| Far street light | BG | Lane frames at night | Steady, a faint halo; bamboo leaves cross it |")
A("| Cloud and sky drift | BG | High view, title wide | Very slow slide, 1 to 2 px per second |")
A("| Morning light rising | FX | Across the whole morning | Each morning cut a little warmer and brighter than the one before; inside the pull back, the sun edge grows on the roof |")
A("| Birds crossing, smoke thread | BG | Morning wides, the title frame | One or two birds per wide; the cooking smoke leans with the breeze |")
A("")
A("**Guards (gentle mystery, never horror):** the bulb never flickers; nothing moves in the dark except leaves, mist and")
A("the dog; no wind gusts, no banging door, no sudden shadow; the hand moves slower than anything else in the scene; moth")
A("shadows stay small and soft. On the faces, ambient motion stops mattering: hair and breath only, so the eyes own the frame.")
A("")
md = "\n".join(L) + "\n"
js = json.dumps(konte, ensure_ascii=False, indent=1) + "\n"
for name, s in (("md", md), ("json", js)):
    assert "—" not in s and "–" not in s, name

(FILM / "director" / "EKONTE-S1.md").write_text(md)
(FILM / "board" / "konte.json").write_text(js)
print(f"cuts {ncuts}  panels {npan}  new {nnew}  total {TOTAL:.1f}s  night {night} morning {morn}  grids {len(GRIDS)} ({n42}x4x2, {n22}x2x2)")
print("plate2 set", set5, "hook image", at("hook"), "hand", at("hand1", 2), "black", at("black"), "line", at("vface") + 1.6, "title", at("title", 4))
for c in CUTS:
    print(c["id"], c["key"], c["secs"], len(c["panels"]), mmss(c["start"]))
