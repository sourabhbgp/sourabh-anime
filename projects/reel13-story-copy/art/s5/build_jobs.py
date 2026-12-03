"""Writes the Scene 5 Codex job files (art/s5/jobs-copy-s5*.json). Run from anywhere."""
import json, os
H = os.path.dirname(os.path.abspath(__file__))
P = "projects/reel13-story-copy"
R = lambda t: f"{P}/ref/copy/c{t}.png"
F = lambda n: f"{P}/board/frames/{n}.png"

COPY = ("The FIRST image is the REFERENCE FRAME to copy: copy its camera angle, shot size, composition, staging, poses, "
 "hand positions, expression and lighting mood as exactly as possible. Redraw it as a VERTICAL 9:16 frame (extend the "
 "scene above and below with dark kitchen; keep the subjects in the same arrangement and relative size), in OUR anime "
 "style (clean ink outlines, flat cel colour with one or two shade tones, the same style as the attached character sheet) "
 "with OUR character, props and place from the other attached images. Ignore any text, subtitle or watermark in the "
 "reference. ")
WORLD = ("Indian version, a POOR home. BEFORE DAWN, almost dark: the same small poor Indian kitchen as the attached stove "
 "sheet, the bulb is OFF; the only light is ONE small blue gas flame on the old rusty two-burner steel stove, plus a very "
 "faint cold blue from the barred window. Deep shadows, most of the frame near black, soft blue light on what is close to "
 "the flame. Rough damp plaster, a worn cement counter, chipped old tiles. Poor, matte, worn: nothing shiny, new or "
 "polished. ")
ARMS = ("Maa's arms (the attached before-dawn Maa sheet): warm brown skin, green and red glass bangles on both wrists; her "
 "RIGHT forearm carries the small brown burn mark on the inside of the wrist PLUS three or four more small healed and "
 "fresh burn marks up the forearm (pinkish and brown patches, as on the sheet). Her LEFT arm has NO burn marks. "
 "Adult woman's hands, about 35 to 40, a little rough from work, five fingers each. ")
CLOCK = ("The clock: our old rusty twin-bell wind-up alarm clock from the attached tools sheet (two bells on top with a "
 "carry handle, cream face with black dots and hands, the winding key on its side), dull and worn, not shiny. ")
TAWA = ("The pan: our old flat black iron tawa from the tools sheet (round, flat, a long thin iron handle), worn and matte, on "
 "the stove's burner, a small ring of blue flame under it. ")
END = "No text, no watermark, no subtitles."

def job(id_, refs, prompt, note, out=None):
    return {"id": id_, "prompt": prompt, "refs": refs, "aspect": "9:16", "out": out or F(id_), "note": note}

base = [
 job("S5-01a", [R("118.3"), F("S0-maa-dawn"), F("S0-kitchen-tools"), F("S0-kitchen-stove")],
  COPY + WORLD + ARMS + CLOCK + "Shot: a LOW SIDE CLOSE at counter height, the camera at the level of the counter top, "
  "looking along the worn cement counter toward the stove. Only her two hands and forearms, no face, no body: both arms "
  "come in from the picture LEFT edge. On the counter in the middle-left stands the clock; her LEFT hand comes from the upper "
  "left, from behind, and holds the clock, palm around its back and side, fingers on the winding key. Her RIGHT forearm, "
  "with the burn marks clearly visible on its top, crosses the lower foreground from the left edge toward the right; its "
  "fingers turn the stove's knob on the picture RIGHT: the old black knob with a RED RUBBER BAND wound around it (tools "
  "sheet cell 2), set in the rusty front of the stove, thumb and two fingers pinching the knob. Above the stove at the top "
  "right edge, a small blue gas flame just catching, its blue light touching her fingers and the knob. The rest is near "
  "black, the clock and the hands only softly lit blue. " + END,
  "Flashback before dawn, near black: her left hand on the twin-bell clock, burnt right forearm turns the red-banded knob (ref 1:57)"),
 job("S5-02a", [R("120.3"), F("S0-maa-dawn"), F("S0-kitchen-stove"), F("S0-kitchen-tools")],
  COPY + WORLD + "Maa (the attached before-dawn Maa sheet, use its big close face): about 35 to 40, loose messy plait with "
  "many loose wavy strands falling around her face, a few grey strands, red sindoor in the parting, small red bindi, maroon "
  "blouse and pink saree at the very bottom edge. Shot: a LOW CLOSE, only her face and the top of her shoulder, nobody else: "
  "her head in the lower LEFT half of the frame, bent forward and down toward the pan on the right, seen in three-quarter "
  "view. Her EYES ARE CLOSED (soft closed lids, lashes down, not squeezed), calm and concentrating: she is listening to the "
  "pan, smelling it, feeling its heat. Brows relaxed, a tiny tired line between them, mouth closed soft and relaxed, no "
  "smile. Loose strands of hair fall over her forehead and cheek. In the lower RIGHT corner the dark rim of the iron tawa "
  "cuts in, and behind it a small BLUE gas flame glows, its cold blue light on her cheek, nose and chin from below right; "
  "the rest of her face and the kitchen in deep shadow, the dark tiled wall behind soft. Face dry, no tears. " + END,
  "Close, low: her face bent to the tawa, eyes closed, listening; blue flame behind, tawa rim in the corner (ref 2:00)"),
 job("S5-03a", [R("122.8"), F("S0-kitchen-tools"), F("S0-kitchen-stove")],
  COPY + WORLD + CLOCK + TAWA + "Shot: CLOSE on the tawa on the burner, seen a little from above at the reference's angle, "
  "no people, no hands. The black iron tawa fills the middle of the frame, its long handle going off to the back right; a "
  "ring of small blue flame glows under its rim. On the tawa lies ONE round aloo paratha (an Indian stuffed flatbread, "
  "flat, about two thirds of the tawa wide), its PALE uncooked side UP: soft creamy off-white dough with a few dusty flour "
  "specks and a faint bulge of the potato filling, no brown spots yet, a thin wisp of steam. In the lower LEFT foreground, "
  "close to the camera and beside the stove, stands the twin-bell clock, its face toward us, slightly cut by the frame edge. "
  "Behind, the dark tiled wall and shelf in near black. The paratha catches the most light in the frame so its colour reads. "
  + END,
  "Tawa on the flame, clock beside: one aloo paratha, pale side up (ref 2:02)"),
]
json.dump({"board": f"{P}/board", "jobs": base}, open(os.path.join(H, "jobs-copy-s5.json"), "w"), indent=1)

KEEP = "No text, no watermark."
LOCK = ("Keep EVERYTHING else exactly the same, pixel for pixel: the camera and framing, the stove, the counter, the clock, "
        "the tawa, the wall, the light and the drawing style. ")
E = lambda n: f"{P}/art/s5/edits/{n}.png"
edits = [
 job("S5-01b", [F("S5-01a")],
  "EDIT this image. " + LOCK + "Change ONLY one thing: BOTH of her hands and forearms are gone, slid back out of the frame "
  "to the left. The clock now stands ALONE on the counter, untouched, in exactly the same place and size; the red-banded "
  "knob is alone on the stove front, turned a little. Fill where the arms were with the same dark counter, stove front and "
  "shadow that would be behind them. The small blue flame stays. Nobody in the frame. " + KEEP,
  "Hands slide back; the clock stays alone", out=E("S5-01b-edit")),
 job("S5-03b", [F("S5-03a"), F("S0-maa-dawn")],
  "EDIT the FIRST image (our frame). " + LOCK + "Change ONLY this: her RIGHT hand comes in from the picture LEFT edge holding "
  "our worn flat steel CHIMTA (Indian kitchen tongs, two long flat steel strips joined at the back end, from the tools "
  "sheet); only her hand, wrist and a little forearm show (warm brown skin, green and red glass bangles, the small brown burn "
  "mark on the inside of the wrist and a few burn marks on the forearm, as on the SECOND image's arms). The chimta pinches "
  "the near edge of the paratha and LIFTS it, turning it over: the paratha is up in the air above the tawa, tilted almost "
  "upright, mid-flip, so we see its UNDERSIDE: golden brown with darker brown spots, cooked, not burnt. The tawa below is "
  "now empty, dark, the blue flame ring under it. The clock in the lower left unchanged. " + KEEP,
  "Her chimta lifts and turns it over", out=E("S5-03b-edit")),
 job("S5-03c", [F("S5-03a")],
  "EDIT this image. " + LOCK + "Change ONLY the paratha: it has been flipped and lies flat in the same place on the tawa, "
  "the same size and shape, now its COOKED side UP: golden with brown toasted spots and a few darker brown patches, the "
  "edges a little crisp and darker, a faint touch of ghee shine on the surface (very little, matte overall), a thin wisp of "
  "steam. NO butter, nothing on top. Not perfect, just not burnt. No hands, no tool. " + KEEP,
  "It lands golden with brown spots, not burnt", out=E("S5-03c-edit")),
]
edits.append(job("S5-02a", [F("S5-02a")],
  "EDIT this image. Keep EVERYTHING exactly the same, pixel for pixel: her face, closed eyes, hair, the tawa, the flame, "
  "the window, the wall and the light. Change ONLY the shelf at the top right: remove the small alarm clock standing on the "
  "right end of the shelf; that spot is now empty dark shelf and wall. The tins, the jar and the matchbox stay. " + KEEP,
  "Close, low: her face bent to the tawa, eyes closed, listening (clock off the shelf: it is on the counter)", out=E("S5-02a-noclock")))
json.dump({"board": f"{P}/board", "jobs": edits}, open(os.path.join(H, "jobs-copy-s5-b.json"), "w"), indent=1)
print("ok")
