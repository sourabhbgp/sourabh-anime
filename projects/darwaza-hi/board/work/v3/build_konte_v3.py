"""Rebuild board/konte.json for story v3 (STORY-V3.md, HOOK-3S.md option A, H-FALL-PLAN.md).

Keeps every approved panel and its note; re-times kept cuts; adds the v3 cuts and refs.
Run from anywhere: python3 work/v3/build_konte_v3.py  (reads work/v3/konte-before-v3.json, writes konte.json)
"""
import copy
import json
import pathlib

BOARD = pathlib.Path(__file__).resolve().parents[2]
SRC = BOARD / "work/v3/konte-before-v3.json"
OUT = BOARD / "konte.json"

old = json.loads(SRC.read_text())
cuts = {c["id"]: copy.deepcopy(c) for c in old["cuts"]}

# ---------------------------------------------------------------- shared prompt blocks
DRY = "Eyes dry, no tears, no wet streaks or shine on the cheeks."
MARKS = "No anime marks (no sweat drops, blush lines, sparkles)."
OLD = ("Old Mummy = the same woman as the S0-mother sheet twelve years older (attach S0-mummy-old): about 60 and "
       "truly aged, never made up: forehead lines, crow's feet, soft nasolabial lines, cheeks and jaw a little "
       "sagging, thin lips, a few age spots, dull skin, bony veined hands, no makeup, realistic eye size; salt and "
       "pepper hair, thin gold oval reading glasses, faded rose-beige cotton saree with a thin maroon border, maroon "
       "blouse, dull maroon-brown wool shawl with a cream border, two thin gold bangles on the right wrist, barefoot. "
       "No sindoor. " + MARKS)
HURT_NIGHT = ("Old Mummy on the night of the fall = the S0-mummy-hurt sheet, view 5 (attach it, and S0-mummy-old for "
              "the face): the same face as H-07, about 60; above her RIGHT eyebrow (the side toward the camera) the "
              "bump has swollen into a raised dark-red lump the size of a large coin with a purple edge, the skin split "
              "in a short line at its top, and ONE thin dark-red line has DRIED from it down to the eyebrow (dried, not "
              "running; no fresh blood, no pool, nothing on the tiles); glasses OFF (on the floor); bun loose, grey "
              "strands across her cheek. " + MARKS)
HURT_DAYS_CORE = ("Old Mummy days after the fall = the S0-mummy-hurt sheet (attach it, and S0-mummy-old for the face "
                  "only): the same woman, about 60, a little thinner and paler than in the Hook, lips dry; above her "
                  "RIGHT eyebrow a dark brown-red DRY scab the size of a large coin, a yellow-green and violet bruise "
                  "spread from it onto the right upper eyelid and the temple, nothing ever put on it (no bandage, no "
                  "ointment shine, no running blood, no gore); hair LOOSE and uncombed, salt and pepper, hanging past "
                  "her shoulders down her back, a few strands across her face; the thin gold oval glasses back on but "
                  "CROOKED (right temple bent, the frame lower on her right), the RIGHT lens (picture left when she "
                  "faces us) cracked in a small spider web from its lower outer corner, the left lens whole; the same "
                  "faded rose-beige saree with the thin maroon border, crumpled, dusty at the hem; maroon blouse with "
                  "elbow sleeves; two thin gold bangles on the right wrist; realistic eye size. ")
SHAWL_ON = "The dull maroon-brown wool shawl with the cream border over both shoulders. "
SHAWL_OFF = ("NO shawl on her: her forearms bare below the elbow sleeves (thin, a few veins), her own shawl is on the "
             "sweater. ")
HURT_DAYS_ON = HURT_DAYS_CORE + SHAWL_ON + MARKS
HURT_DAYS_OFF = HURT_DAYS_CORE + SHAWL_OFF + MARKS
PHYS = ("Physics: one of each prop, fingers ON what they touch, every hand joined to an arm in frame or entering "
        "from the named edge, nothing floats.")
NEVER_MIRROR = "Never mirror: door hinged on its LEFT, handle right, parcel shelf right of the door."


def P(img, note, **kw):
    d = {"img": f"frames/{img}.png"}
    d.update(kw)
    d["note"] = note
    return d


def cut(id_, scene, secs, shot, panels, action, camera, motion, dialogue, sound):
    return {"id": id_, "scene": scene, "secs": secs, "shot": shot, "panels": panels, "action": action,
            "camera": camera, "motion": motion, "dialogue": dialogue, "sound": sound}


# ---------------------------------------------------------------- refs
refs = cuts["S0-REF"]
by = {p["img"]: p for p in refs["panels"]}
by["frames/S0-mummy-old.png"]["scenes"] = ["H", "S3", "E"]
by["frames/S0-hall-evening.png"]["scenes"] = ["H", "S3", "E"]
by["frames/S0-hall-doorcorner.png"]["scenes"] = ["H", "S3", "E"]
by["frames/S0-hall-doorcorner.png"]["name"] = "The hall, the door corner from low, evening (before the fall)"
by["frames/S0-hall-morning.png"]["scenes"] = ["S1", "S2"]
by["frames/S0-mummy-ill.png"]["scenes"] = ["S2"]
# S0-hall-floor stays as it is (approved, retired). S0-mummy-young S1/S2, S0-son-22 S1, S0-house-morning S1 unchanged.

refs["panels"] += [
    P("S0-mummy-hurt",
      "Character sheet, grey sheet background, the drawing style of S0-mummy-old (attach it: flat anime cel, clean "
      "ink, one shadow tone; attach frames/H-07.png for the bump's place). The SAME woman as S0-mummy-old, after the "
      "fall, alone for days. Keep her face, build and age EXACTLY (about 60, truly aged, realistic eye size). What "
      "changes: (a) the wound above her RIGHT eyebrow, never treated; (b) hair LOOSE: the bun gone, salt and pepper "
      "hair hanging uncombed past her shoulders down her back, strands across her face; (c) the thin gold oval "
      "glasses CROOKED (right temple bent, frame lower on her right), the RIGHT lens (picture left when she faces us) "
      "cracked in a small spider web from its lower outer corner, the left lens whole; (d) the same faded rose-beige "
      "saree with the thin maroon border, crumpled and dusty at the hem, maroon blouse with elbow sleeves; (e) a "
      "little thinner and paler than the Hook, lips dry (ill is not old: no extra wrinkles). Two thin gold bangles on "
      "the right wrist, small gold studs, no sindoor. Five views: (1) front full figure standing, the shawl over both "
      "shoulders, barefoot, arms hanging; (2) BACK view full figure standing, the shawl on, the loose hair down her "
      "back, arms hanging, ONE worn rubber chappal on her LEFT foot, the right foot bare; (3) seated on a plain wooden "
      "dining chair, three-quarter, NO shawl, forearms bare below the elbow sleeves, hands resting on a table edge, "
      "shoulders a little drawn in from cold; (4) face close-up three-quarter, DAYS after: a dark brown-red DRY scab "
      "the size of a large coin above the right eyebrow, a yellow-green and violet bruise spread from it onto the "
      "right upper eyelid and the temple, glasses on and crooked with the cracked right lens; a soft happy small "
      "smile, both corners up, light eye crinkle, eyes OPEN; (5) face close-up, the FIRST NIGHT, glasses off: a raised "
      "dark-red lump the size of a large coin with a purple edge above the right eyebrow, the skin split in a short "
      "line at its top, ONE thin dark-red line dried from it down to the eyebrow; eyes half open, dazed. The wound is "
      "always DRY: no running blood, no pool, no gore, no bandage. " + DRY + " " + MARKS + " No text on the sheet.",
      name="Old Mummy after the fall (wound, loose hair, cracked glasses)", kind="character", aspect="16:9",
      scenes=["S3", "E"]),
    P("S0-hall-gone-low",
      "STATE EDIT of the approved H-02a view (attach frames/H-02a.png as the PLATE: the SAME low camera about 15 cm "
      "above the tiles behind HER chair, the same lens, the same hall, door, shelf, sofa, window, lamp and fan in the "
      "same place and size; attach frames/S0-hall-evening.png for the room and frames/S0-hall-doorcorner.png for the "
      "door wall). REMOVE old Mummy entirely (clean tiles and hall where she ran). Her chair's back leg stays at the "
      "near LEFT, the chair still pushed back as she left it. Days after the fall, nobody home, DUSK: low GOLD light "
      "through the right-wall window laying long warm bars across the tiles toward the left (the light of the day he "
      "left), the rest of the hall cooling to blue. Gone off: the shine gone from the tiles under a grey film of dust "
      "(the gold bars show the dust); the pendant lamp DEAD (bulb dark) with a long cobweb running from its shade to "
      "the ceiling fan; the curtain on the right window hanging off one hook, sagging; the potted plant on the shelf "
      "by the door a bare brown stalk with dry leaves on the tiles around the pot; FOUR small white paper slips (no "
      "text) pushed under the shut front door onto the tiles; his parcel lying TIPPED on its side at the foot of the "
      "wall LEFT of the door (corner crushed, tape split, as in H-07), the chip in the paint above it; the stack of "
      "boxes on the shelf up to the chime box, dusty; the strip under the door a thin gold line. A crumpled pair of "
      "worn chappals near the wall, one of them missing. Dust, not ruin: no broken things, no rubbish. " + NEVER_MIRROR +
      " No people, no text anywhere. Used unchanged as E2-03 (the hall without her).",
      name="The hall gone off, from low behind her chair (days later, dusk)", kind="place", aspect="9:16",
      scenes=["E"]),
    P("S0-hall-gone-master",
      "STATE EDIT of the approved master frames/S0-hall-evening.png (attach it as the PLATE: the SAME camera, lens and "
      "framing, every wall, door, window, table, chair, sofa, sideboard, shelf, fan, lamp, photo in the same place and "
      "size; attach frames/S0-hall-gone-low.png for the decay so both views agree). Days after the fall, nobody, "
      "DUSK: low GOLD light through the right-wall window, a warm patch falling across the table and his chair (the "
      "only warm thing), the rest of the hall cool blue. Change ONLY the state: the pendant lamp DEAD (bulb dark), a "
      "long cobweb from its shade to the ceiling fan; a grey film of dust on the tiles, table and sofa, the tile shine "
      "gone; the curtain hanging off one hook; the plant a bare brown stalk, dry leaves under it; FOUR small white "
      "slips (no text) under the shut door; his parcel TIPPED on its side at the foot of the wall LEFT of the door; "
      "the stack up to the chime box; the mustard sweater on his chair as before (faded, dust on the shoulders); on "
      "the table: the two steel plates still laid (his with a little dried dal and a hard dried roti, hers empty), "
      "the lids off the dal pot and roti box, her phone lying dark (a dead black slab) beside her plate with dust on "
      "it, a steel glass with a water line dried inside. Her chair pushed in at her place. Dust, not ruin. " +
      NEVER_MIRROR + " No people, no text anywhere. The zoom out (E3-03) is built from this state.",
      name="The hall gone off, the master (days later, dusk)", kind="place", aspect="9:16", scenes=["E"]),
]

# ---------------------------------------------------------------- Hook (option A, HOOK-3S.md)
H00 = cut(
    "H-00", "H", 1.15,
    "Close on her hopeless face (frame 0); the bell; her eyes lift and her head turns to the door: 'Sourabh?'",
    [
        P("H-00a",
          "FRAME 0. CLOSE: a closer version of H-01a (attach frames/H-01a.png as the CAMERA, SET, LIGHT and FACE ref: "
          "the SAME spot just right of his chair at seated eye height, only a longer lens; never a new angle; H-01a is "
          "941 px wide, so this is a full redraw, not a crop). Her face about 40% of the frame width, face centre at x "
          "58, y 34 (upper third), head, shoulders and the shawl to the upper chest. Near LEFT edge, very soft and dark: "
          "a sliver of the mustard knit shoulder of the sweater on his chair (x 0 to 14, never over her). Behind her, "
          "soft: the hall in cool dusk blue and, at the upper RIGHT, part of the shut front door (teak-brown panels, "
          "its top cut by the frame). The pendant lamp's warm pool on her face from above-left. The table edge, if "
          "seen, only below y 82. Hair FRESHLY combed into the neat low bun, glasses on. FACE (sad, hopeless, 2; round "
          "6 wording, reel-expression): the inner ends of both brows tilted up and drawn together with a faint "
          "vertical crease; upper eyelids heavy over the top of the iris, the eyes dull and tired with small dim "
          "highlights, looking down to the LEFT at his empty chair; mouth closed, thin lips, both corners down, chin "
          "slightly raised; head a little lowered, shoulders sunk. No smile. " + DRY + " " + OLD,
          box=[0, 0, 100, 100], end=[3, 3, 94, 94]),
        P("H-00b",
          "Same camera, set, light and framing as H-00a (the room and the sweater sliver pixel-identical; her head and "
          "shoulders redrawn for the turn at the same size and place, base drawing for the motion step's in-betweens). "
          "On the bell her eyes lift and her head turns to screen RIGHT toward the far door, shoulders turning with it "
          "(body turns with the head; head at most a little past three-quarter), face centre moving to about x 62, y "
          "33. FACE (desperate trembling hope over the sadness, 3; round 6 wording): the inner ends of the brows still "
          "tilted up and worried while the outer ends lift; eyes widening, the upper lids lifted off the iris, a thin "
          "wet shine on the lower lids only (no tear falling, nothing on the cheeks), eyes fixed on the far door; mouth "
          "opening on 'Sourabh?', lips parted, the corners NOT turned up, a slight tremble. Not a bright happy face. "
          "Talking panel: lip flap on this drawing. " + OLD),
    ],
    "Frame 0: she sits ready, combed, hopeless, eyes down on his empty chair. The bell. Her eyes lift, her head turns "
    "to the door and her face opens: 'Sourabh?'",
    "CLOSE, the H-01 camera with a longer lens (a closer version of H-01a). Already PUSHING at frame 0: 1.00 to 1.05 "
    "over the cut (about 4% a second, motion visible from the first frame). a to b: her eyes lift at 0.25 s, the head "
    "turn 0.25 to 0.55 s (the motion step draws it; board: 4-frame swap). Join OUT: HARD cut on action at 1.15 (she "
    "shoves up off the table; close to medium is about 1.8 times: a clear change).",
    "Normal speed. Life: the push; her eyes lift before the head (thought first). Lip flap on b from 0.55.",
    ["MUMMY (desperate hope, fast), from 0.55 s: Sourabh?"],
    "BELL 1 'ding' at 0.00 with a hard front edge, about -3 dB peak, no room fade before it; the 'dong' at 0.50, "
    "ducked under her voice. 'Sourabh?' 0.55 to 1.07. Quiet room, the lane far. No music.")

h01 = cuts["H-01"]
h01["secs"] = 0.5
h01["shot"] = "Medium: she shoves up from the table, half risen, calling (H-01b only; H-01a now lives in S3-05)"
h01["panels"] = [p for p in h01["panels"] if p["img"] == "frames/H-01b.png"]
h01["panels"][0]["box"] = [0, 0, 100, 100]
h01["panels"][0]["end"] = [2, 2, 96, 96]
h01["action"] = "Half risen, both hands pushing on the table edge, the chair scraping back, calling to the door."
h01["camera"] = ("MEDIUM, the H-01 camera (seated eye level just right of his chair; sweater shoulder soft at the left "
                 "edge). Join IN: HARD cut on action at 1.15 (from the close H-00b: size about 1.8 times, same side, "
                 "her face stays right of centre: eye trace under 15%). The push continues at the same speed 1.00 to "
                 "1.02. Join OUT: HARD cut on action at 1.65 as she leaves the chair (into H-02).")
h01["motion"] = "Normal speed. Life: the chair sliding back, the shawl end swinging. Lip flap on 'Aayi beta,'."
h01["dialogue"] = ["MUMMY (desperate hope, fast), from 1.35 s (0.20 into the cut): Aayi beta,"]
h01["sound"] = ("A gasp right behind 'Sourabh?' (no gap over 0.3 s), the chair scraped back hard at 1.20. 'Aayi beta,' "
                "from 1.35, running over the cut into H-02.")

h02 = cuts["H-02"]
h02["secs"] = 0.6
h02["camera"] = ("LOW INSERT (about 15 cm), behind her chair, looking up the hall to the door. Eased push 1.00 to 1.04 "
                 "toward her. Join IN: HARD cut on action at 1.65 (she leaves the chair; first footfall 1.68). Join "
                 "OUT: HARD cut at 2.25 on her next stride (into H-05).")
h02["dialogue"] = ["(end of 'Aayi beta,' to about 2.05; 'aay...' starts at 2.12 and runs into H-05)"]
h02["sound"] = "Bare feet slapping the tiles: 1.68 and 1.93. Her voice over it. No music."

h05 = cuts["H-05"]
h05["secs"] = 0.47
h05["camera"] = ("LOW (about 40 cm), the door-corner camera (S0-hall-doorcorner), in front of the door's right part "
                 "looking back left along the wall. Eased push 1.00 to 1.05 toward the box (fast, under the action). "
                 "Join IN: HARD cut on action at 2.25 (her stride from H-02; she still moves up and right). HOLD the "
                 "drawing through 0.32 s of near silence (she is in the air, the wall coming). Join OUT: HARD cut at "
                 "2.72, fully in on the knock (H-06).")
h05["sound"] = ("Her 'aay...' broken at 2.38 by the box: toes striking the cardboard, a dull hollow thump and a short "
                "scrape. Then everything sucked out: 0.3 s of near silence to 2.70 (do not trim it). No music.")
h05["dialogue"] = ["MUMMY, 'aay...' (the last word, cut off by the box at 2.38)"]

h06 = cuts["H-06"]
h06["secs"] = 0.43
h06["camera"] = ("MEDIUM CLOSE, about 1 m high, beside the door looking LEFT along the wall (her right side, the same "
                 "side of the line as H-05; she faces screen RIGHT as she moved). No push, no shake: the hard cut and "
                 "the knock carry the impact. Join IN: HARD cut at 2.72 on the knock. a to b at 2.90 (GIF move; the "
                 "motion step draws the sink). Join OUT: HARD cut on the body settling (3.15).")
h06["sound"] = ("At 2.72 ('head_knock'): one dull, short, felt knock on plaster (low, close, not sharp, no ring, not "
                "comic). A small breath out, no cry. The glasses: a light metal click on the tiles at 3.00. Her body "
                "settles at 3.15 (the cut).")

h07 = cuts["H-07"]
h07["secs"] = 1.95
h07["camera"] = ("LOW (about 40 cm), the door-corner camera again (the same picture as H-05, she now on the floor: "
                 "pictures that answer each other). LOCKED: no move (S3-07 holds it again). Join IN: HARD cut on the "
                 "body settling at 3.15, fully in on it. Join OUT: dissolve 0.8 s into S1-01 at 5.10 (time jump; her "
                 "young voice from 4.60 carries the join).")
h07["motion"] = ("Stunned: picture at normal speed, sound muffled. Life right after the cut: the feet shadows shift "
                 "weight once; one slow blink on bell 2 (3.70, she hears it); a loose grey strand by her lips lifts "
                 "and falls with her breath; dust motes in the light fan.")
h07["sound"] = ("The body settling on the tiles at 3.15 (dull, soft), then snap to muffled (low-pass, as through "
                "water), a faint high ring in her ears. BELL 2 at 3.70, muffled and far. Her young voice from Scene 1 "
                "begins at about 4.60 ('Haan...').")

# ---------------------------------------------------------------- Scene 1 (re-timed per STORY-V2; S1-04/05/06 out)
s1_secs = {"S1-01": 2.4, "S1-02": 6.5, "S1-03": 3.6, "S1-07": 6.8, "S1-08": 3.1}
s1_v3 = {
    "S1-01": "v3 (5.10 to 7.50): dissolve 0.8 s in from H-07 (5.10 to 5.90), counted inside this cut; 'Haan... "
             "ekdum naap ka bana hai.' started at 4.60 over H-07 and ends about 7.40.",
    "S1-02": "v3 (7.50 to 14.00): his line is trimmed in the take: '[laughs] Mummy... itna bhaari sweater kaun "
             "pehnega?' (the middle 'wahan heater hai, jacket hai' cut, about 2.7 s out). Pats about 8.2 and 9.5; "
             "'Wahan ki thand alag hoti hai, beta.' about 7.9 to 10.1; his line about 10.8 to 13.9.",
    "S1-03": "v3 (14.00 to 17.60): 'Yahin rehne do. Aake pehnunga.' about 14.3 to 16.0; HOLD 1.0 on her face 16.0 to "
             "17.0 (feature paste at the end of the hold); the taxi horn at 17.1 takes us straight to the lane "
             "(S1-04, S1-05, S1-06 are out of the cut list; their frames stay on disk). Join OUT: soft cut 6 frames on "
             "the horn's tail into S1-07 (place change; the horn bridges).",
    "S1-07": "v3 (17.60 to 24.40): his head starts to turn; 'Mudna nahi! Jaate waqt peeche nahi dekhte!' about 17.9 "
             "to 21.8; car door 22.0; the pull back from 22.3; SLOW 1 (1.8 s, 22.3 to 24.1): her wave slows, the hand "
             "stays up after the lane is empty, then comes down (2 new in-betweens of her arm in the motion step, "
             "between S1-07b and S1-07c). The bansuri ENTERS at 23.0 (1.5 s fade in) as the taxi pulls away.",
    "S1-08": "v3 (24.40 to 27.50): the door shuts at 25.0, her palm stays flat on it: HOLD 2.5 (was 1.3). The "
             "bansuri's first clear phrase lands on the palm. Join OUT: dissolve 0.8 s on the same plate into S2-01.",
}
for k, v in s1_secs.items():
    cuts[k]["secs"] = v
    cuts[k]["camera"] = s1_v3[k] + " " + cuts[k]["camera"]
cuts["S1-08"]["sound"] = cuts["S1-08"]["sound"].replace("The theme thins to a few notes.",
                                                        "The bansuri (not Midvinter) carries on low under the palm.")

# ---------------------------------------------------------------- Scene 2 (all approved cuts, gaps tightened, 29.0 s)
s2_secs = {"S2-01": 2.6, "S2-02": 0.5, "S2-03": 5.9, "S2-04": 2.8, "S2-05": 2.1, "S2-06": 3.2, "S2-07": 1.8,
           "S2-08": 7.0, "S2-09": 3.1}
s2_start = 27.5
for k, v in s2_secs.items():
    cuts[k]["secs"] = v
    cuts[k]["camera"] = (f"v3 ({s2_start:.1f} to {s2_start + v:.1f}): re-timed from the built S2 (32.4 s) to 29.0 s, "
                         "gaps only (STORY-V2); internal marks below scale with the audio re-time, which sets them "
                         "exactly. Music is the bansuri, low under lines, up in the gaps. " + cuts[k]["camera"])
    s2_start += v
cuts["S2-04"]["camera"] = cuts["S2-04"]["camera"].replace("HOLD 1.0", "HOLD 0.8")
cuts["S2-09"]["camera"] = ("HOLD 1.0 on her back at the stack (was 1.5). Join OUT: dissolve 0.8 s into S3-A1 (time "
                           "jump of years; S3a). " + cuts["S2-09"]["camera"])

# ---------------------------------------------------------------- Scene 3a (new, wordless, 9.5 s, 56.5 to 66.0)
S3A1 = cut(
    "S3-A1", "S3", 3.6,
    "The master past the sweater's faded shoulders, dusk, lamp NOT lit: she far and small over ONE plate, turning a "
    "piece of roti, not eating",
    [
        P("S3-A1a",
          "STATE EDIT of the master (attach frames/S0-hall-evening.png as the PLATE: the SAME camera, lens and room, "
          "every wall, door, shelf, sofa, photo, table and chair in the same place; attach frames/S2-05.png for her "
          "place at the table seen from this camera). Some years after S2, before the Hook, DUSK: the pendant lamp "
          "OFF (cream shade dark, no warm pool), the hall lit only by the cool blue dusk from the right-wall window and "
          "a pale strip under the shut door; the room dim and grey-blue. The mustard sweater on his chair at the near "
          "LEFT, faded, dust on its shoulders (the near foreground). The stack of boxes on the shelf right of the door "
          "has reached the chime box. Walls faded, a few peeled patches. On the table: ONE steel plate, in front of "
          "her, with a little dal in its katori and half a roti; HIS place bare wood; the lidded dal pot and roti box "
          "on the crochet mat; no phone on the table. OLD MUMMY sits at her place across the table facing us, far and "
          "small (head about 4% of the frame width), the shawl over both shoulders, head bowed low over the plate, her "
          "RIGHT hand holding a torn piece of roti between thumb and fingers just above the plate, turning it, not "
          "eating; left hand flat on the table edge. Hair in the low bun, not freshly combed. No face reading (head "
          "bowed; HOLLOW, 2: the body says it: shoulders down, head low, still). " + OLD + " " + PHYS + " " +
          NEVER_MIRROR,
          box=[0, 30, 75, 75], end=[0, 24, 82, 82]),
        P("S3-A1b",
          "Same plate, camera and set as S3-A1a, pixel-identical outside her right hand and the roti (in-place edit, "
          "hand-action method): the piece of roti turned over in her fingers (the other face up), the hand a little "
          "lower, still above the plate. Nothing else changes."),
    ],
    "More years. Dusk, and she has not switched on the lamp. Past the sweater's faded shoulders: she is far and small "
    "across the table, head bowed over one plate, turning a piece of roti in her fingers. She does not eat it.",
    "MASTER, standing eye height (S2-05's camera), a 9:16 crop of the master that holds the sweater's shoulders near "
    "and low at the left and her far at the table (box start x 0 to 75, the crop of the master area). Join IN: "
    "dissolve 0.8 s from S2-09b (time jump of years; different camera, 1.5 s clean on both sides). Slow eased PUSH "
    "about 1.00 to 1.10 toward her over the cut (about 2.8% a second). a to b: drawn move of the hand at 1.8 s (the "
    "roti turns). BELL rings at 3.4 s (first tone); Join OUT: HARD cut on the second tone at 3.6 (into S3-A2).",
    "Life after the cut: the roti turning; her shoulders rise and fall once with a breath. No face.",
    [],
    "Dusk room tone, the lane thin. A wall clock ticking (heard, never shown: it ticks from here to E2). A small steel "
    "sound of her fingers on the plate at 1.8 s. The bansuri alone, a little louder (no words in S3a). BELL at 3.4 "
    "(ding) and 3.6 (dong, on the cut). The bansuri does not react to the bell.")

S3A2 = cut(
    "S3-A2", "S3", 3.4,
    "SLOW 2: from behind her chair, the bell: her hands go to the table edge, her shoulders lift an inch and sink; the "
    "door far up the hall stays shut",
    [
        P("S3-A2a",
          "NEW CAMERA on the approved hall (no plate of its own: build it from frames/H-02a.png for the line, the hall "
          "and the door seen from behind her chair, and frames/S0-hall-evening.png and S3-A1a for the room, the dusk "
          "state and the stack). Camera BEHIND HER CHAIR on H-02a's line, but at her shoulder height (about 1.0 m), "
          "looking over her shoulders up the long hall to the shut door far away at the upper RIGHT (the door small, "
          "about x 58 to 68, y 18 to 34, the chime box above it, the tall stack right of it, the pale strip under it). "
          "Same dusk as S3-A1a: lamp OFF, cool blue, grey. Near and low: OLD MUMMY from BEHIND, seated on her chair "
          "(the chair's slatted back at the bottom centre), her back, the shawl over both shoulders, the low bun, the "
          "back of her head at about x 38 to 52, y 40 to 50; her shoulders and upper back fill x 22 to 70, y 46 to 78. "
          "KEY 1 (the bell has just rung): both her hands have gone to the table edge in front of her (only the "
          "elbows bent out at her sides show; hands hidden by her body), her shoulders starting to lift, her head "
          "still level, not turned. The table's far edge and her plate are hidden by her body; the sofa soft at the "
          "left. " + OLD + " " + NEVER_MIRROR),
        P("S3-A2b",
          "Same camera, plate and room as S3-A2a, pixel-identical outside her body (in-place edit, hand-action method). "
          "KEY 2: her shoulders lifted about an inch (3 to 4% of the frame higher), the shawl tightening across her "
          "back, elbows pressed out, the old habit of rising; her head lifted a little toward the door, NOT turned "
          "(no face)."),
        P("S3-A2c",
          "Same camera, plate and room as S3-A2a, pixel-identical outside her body. KEY 3: the shoulders have SUNK, "
          "lower than in key 1, her back rounded, her elbows dropped to her sides, her hands slid off the table edge "
          "and lying open in her lap (hidden by her body; the forearms angle down), her head a little lower. The door "
          "far away unchanged, shut."),
    ],
    "The bell. Her hands go to the table edge, her shoulders lift an inch, the old habit, and sink. Her hands slide "
    "off and lie open. Outside a box is set down and a scooter leaves. The door, far up the hall, stays shut.",
    "Behind her chair, shoulder height, looking up the hall to the door (her chair's line; H-02a's direction raised to "
    "her shoulders). A slow eased PUSH 1.00 to 1.06 toward the door over the cut. Join IN: HARD cut on the bell's "
    "second tone (3.6 into the scene; cut on action, her hands already moving to the table edge). SLOW 2, 0.1 to 3.1 "
    "s: key a at 0.1, key b at 1.4 (the peak), key c at 2.6; the motion step adds about 4 in-betweens (a to b, b to "
    "c) and plays them slow. HOLD c to the cut. Join OUT: dissolve 0.6 s into S3-A3 at 3.4 (later that night).",
    "SLOW 2: the in-betweens played slowly, sound muffled. Life after the cut: the shawl fringe settles. She never "
    "turns, never stands.",
    [],
    "Muffled (slow motion): the bell's tail, the clock. Outside, small: a box set down on the mat at 2.9 s (a dull "
    "soft knock), a scooter starting at 3.1 and fading down the lane. No footsteps. The bansuri alone, it does not "
    "react.")

S3A3 = cut(
    "S3-A3", "S3", 2.5,
    "Later, dark, the door-corner camera: her foot in a worn chappal drags the box in over the sill; it scrapes and "
    "stops where she will trip on it",
    [
        P("S3-A3a",
          "Drawn on frames/S0-hall-doorcorner.png (attach it as the PLATE: the same low camera, door, left frame, "
          "chime box, wall, key hook, switch plate, shelf edge, tiles; it must be approved first). NIGHT, dark: the "
          "hall dark blue, only a faint lamp glow from the left behind the camera; outside the door the lane's "
          "street-lamp white. The door OPEN inward about 45 cm (hinged on its LEFT: the leaf swung in toward the "
          "left, its free edge at about x 62; the gap of cold white street light between the leaf and the right door "
          "frame, x 62 to 88). On the sill in the gap: the plain brown courier box (a 35 cm cube, brown tape, a blank "
          "white label), being scraped in over the sill by HER FOOT: her RIGHT foot in a worn rubber chappal, the side "
          "of the foot against the box's far face, pushing it in; she stands in the doorway, seen only from the "
          "knees down (her shins, the faded saree hem and the shawl's fringe from the sill up to about y 40; the top "
          "of the frame cuts her at the knees: no face, no hands). The worn chappals by the skirting are gone from the "
          "plate (she is wearing them). " + NEVER_MIRROR + " " + PHYS),
        P("S3-A3b",
          "Same plate and camera as S3-A3a. The door SHUT again (as the plate), the thin cold street-lamp strip under "
          "it; nobody in frame. The box stands on the tiles exactly where S0-hall-doorcorner has it (x 35 to 55, y 61 "
          "to 74, in front of the door's LEFT part, hiding the strip's left part), a fresh scrape mark on the dusty "
          "tiles from the sill to it. NIGHT light as S3-A3a. This is the state the Hook finds (light aside)."),
    ],
    "Later, dark. The door open: her foot in a worn chappal pushes the box in over the sill. It scrapes and stops on "
    "the floor in front of the door. She does not bend. HOLD on the box: the one she will trip on.",
    "LOW (about 40 cm), the door-corner camera (S0-hall-doorcorner), LOCKED (the Hook's trip and the held frame use "
    "this camera: the box is planted on the exact spot). Join IN: dissolve 0.6 s from S3-A2c (time, the same night). "
    "a: the scrape 0.4 to 1.3 s (the motion step draws 2 in-betweens of the box sliding); a to b at 1.5 (the door "
    "closes, a drawn move of the leaf, 6 frames; the box stays). HOLD b 1.0. Join OUT: dissolve 0.6 s on the SAME "
    "plate into S3-B1 (night to the afternoon of the surprise).",
    "Life: the street light flickers once on the tiles before the door shuts. She never bends; no hands.",
    [],
    "Night room tone, the clock far behind us. Cardboard scraping over the wooden sill and onto the tiles 0.4 to 1.3 "
    "s, a short stop. The door closing, the latch at 1.6. The bansuri alone, low.")

# ---------------------------------------------------------------- Scene 3b (trimmed, 10.0 s, 66.0 to 76.0)
S3B1 = cut(
    "S3-B1", "S3", 1.1,
    "The same door corner turns to afternoon; the box where her foot left it; her phone chimes (behind us)",
    [
        P("S3-B1",
          "LIGHT EDIT of frames/S3-A3b.png (attach it; pixel-identical in every line, the box exactly in place): the "
          "afternoon of the surprise, about 4 pm: soft warm grey daylight in the hall, the strip under the door bright "
          "warm white, the fan of light on the tiles; the scrape mark faint under a day's dust. Nobody. Then evening "
          "comes in the Hook (S0-hall-doorcorner's dusk)."),
    ],
    "The same door picture turns to afternoon; the box is where her foot left it. Her phone chimes.",
    "LOW, the door-corner camera, LOCKED. Join IN: dissolve 0.6 s on the same plate from S3-A3b (counted inside this "
    "cut; 0.5 s clean after it, short on purpose: an empty frame, the chime and his voice carry it). Join OUT: soft "
    "cut 6 frames under his voice note into S3-03 (the voice comes first).",
    "Life: dust motes in the strip's fan.",
    ["BETA (excited, normal), voice note (her phone, behind us, small), from 0.6 s: Mummy, aaj shaam ek surprise aa "
     "raha hai!..."],
    "Afternoon room tone, the lane by day. Her phone's message chime at 0.3 s from behind us (the table). His voice "
    "note starts at 0.6, small and bright, and runs into S3-03. The bansuri lifts a little with his voice.")

s303 = cuts["S3-03"]
s303["secs"] = 4.9
s303["camera"] = ("v3 (67.1 to 72.0): the voice note started on S3-B1 and runs to about 2.2 s here; her line about "
                  "2.4 to 4.3; c (the comb) from 4.4. MEDIUM, the H-01 camera. Join IN: soft cut 6 frames under his "
                  "voice note. Slow eased PUSH 1.00 to 1.08 over the cut. a to b: feature paste (10-frame dissolve on "
                  "the registered features) at 2.3 s, after his line. b to c: GIF move of her arms (phone down, comb "
                  "up) 4.3 to 4.7 s. Join OUT: soft cut 6 frames on the comb finishing its stroke into S3-04.")
s303["dialogue"] = ["BETA (excited, normal), voice note (phone speaker, in her hands), continues to about 2.2 s: "
                    "...Ghar pe hi rehna, haan?",
                    "MUMMY (hopeful, slow), to herself, from 2.4 s: Kahin... khud toh nahi aa raha?"]
s303["sound"] = ("His voice note small and bright in the room. Evening room tone, the lane thin. After 'haan?' a short "
                 "pause; her line soft and slow, the pause inside it held. The phone set on the wood at 4.4 (a soft "
                 "tap), the comb through hair at 4.6, her bangles heard again. The bansuri lifts with her hope (level "
                 "only).")

s304 = cuts["S3-04"]
s304["secs"] = 1.2
s304["shot"] = "Insert, hands only, quick: her palm wipes the dust off the wool, then her hands lay the second plate at his chair"
s304["panels"].insert(0, P(
    "S3-04c",
    "FIRST of this cut (order c, a, b). Same crop and plate as S3-04a (attach frames/S3-04a.png once drawn, or build "
    "both from frames/H-01a.png's lower-left crop x 0 to 60, y 55 to 100 redrawn at full detail; never a new angle): "
    "the mustard knit shoulder of the sweater on his chair at the LEFT edge, large, dusty, the bare wood of his place "
    "in front of it. HER RIGHT hand (old, bony, veins, two thin gold bangles at the wrist, the maroon blouse sleeve "
    "edge) comes in from the upper RIGHT and lies flat on the knit shoulder, mid-wipe, palm down, fingers together, "
    "drawing the dust off toward the right: a cleaner swept band of brighter mustard behind her palm, a faint puff of "
    "dust lifting off the wool. No plate yet; no face. " + PHYS))
s304["camera"] = ("v3 (72.0 to 73.2): INSERT, a crop of the H-01 camera (lower left, his place and the sweater "
                  "shoulder). Join IN: soft cut 6 frames on the comb finishing its stroke; her hand already on the "
                  "wool. c: the wipe 0.0 to 0.45 s (one drawn stroke); c to a at 0.5 (her hands come back with the "
                  "plate, 4 frames); a to b: the plate touches down at 0.8. Very slow push 1.00 to 1.03.")
s304["action"] = ("Hands only, quick: her palm wipes the dust off the sweater's shoulder; then her hands set a plate down "
                  "at his place, in front of the sweater, and square it.")
s304["sound"] = ("A soft brush of palm on wool at 0.1 s; her bangles. Steel on wood: a soft clear clink at 0.8 s (the "
                 "plate she drew back in S2, laid again). Room tone. The bansuri.")

s305 = cuts["S3-05"]
s305["secs"] = 2.4
s305["shot"] = ("The wait, one picture: combed, upright, two plates, the light still gold; the light dies and her back "
                "sinks; it ends on H-01a")
s305["panels"] = [
    P("S3-05a",
      "IN-PLACE EDIT of frames/H-01a.png (attach it as the PLATE: the SAME camera, framing, table, two plates, pots, "
      "phone, sweater shoulder, lamp and room in the same place; her head and body redrawn on the same spot, the same "
      "size). The START of the wait, about an hour before H-01a: LIGHT: the last warm GOLD of the late afternoon still "
      "in the hall behind her (the window light warm on the far wall and the tiles), the lamp on but not yet the only "
      "light. HER: freshly combed, glasses on, the shawl, sitting UPRIGHT, back straight off the chair back, chin up, "
      "both hands folded on the table edge, her head turned a little toward screen RIGHT (toward the door behind her, "
      "listening). FACE (weak hope, 2; Hope row): brows softly up in the middle, upper lids HIGH so the top of the iris "
      "shows, eyes bright and alert, looking just right of camera toward the door side, mouth closed with one corner "
      "lifting a little. Not the Hook's sad face yet. " + DRY + " " + OLD,
      box=[0, 0, 100, 100], end=[2, 2, 96, 96]),
    P("H-01a",
      "REUSED UNCHANGED: the approved H-01a (frame 0 until v3; Option A now opens on H-00a, its closer version). Do "
      "not redraw. The END of the wait: hair freshly combed into the neat low bun, two plates laid (his in front of the "
      "sweater), phone face up beside her plate, the light gone to dusk blue behind her, her back sunk, the face of "
      "round 6 (sad, hopeless: brows up in the middle, heavy lids, eyes down-left on his empty chair, corners down).",
      box=[2, 2, 96, 96], end=[5, 4, 90, 90]),
]
s305["action"] = ("The wait: combed, upright, two plates, listening. The gold light goes blue and her back sinks. It "
                  "ends on the picture the Hook's close opened on (H-01a, of which H-00a is the closer version).")
s305["camera"] = ("v3 (73.2 to 75.6): MEDIUM, the H-01 camera. Join IN: soft cut 6 frames off the plate insert (her "
                  "hand has left it). One continuous slow PUSH toward her face, 1.00 to about 1.12 over the cut (it "
                  "ends as near H-00a's framing as H-01a's 941 px allow). a to H-01a: a slow TIME change 0.9 to 1.7 s "
                  "on the same plate: the light dissolves gold to blue while her body sinks (the motion step draws the "
                  "sink as 2 to 3 in-betweens on the locked plate; never a whole-face dissolve). HOLD H-01a to the "
                  "cut. Join OUT: HARD cut on BELL 1 at 2.4 (into S3-06).")
s305["motion"] = "One blink before the sink. Her line and run are NOT replayed."
s305["sound"] = ("The room; the lane fading; the clock. The bansuri's last note dies with the light (by about 1.9 s), "
                 "half a second of bare room, then BELL 1 at the very end, the Hook's own chime, on the cut.")

s306 = cuts["S3-06"]
s306["camera"] = "v3 (75.6 to 76.0). " + s306["camera"]
s306["panels"][0]["note"] = s306["panels"][0]["note"].replace(
    "attach frames/S0-hall-evening.png and frames/S3-02.png for the state",
    "attach frames/S0-hall-evening.png for the state (S3-02 is dropped in v3)").replace(
    " S5 reuses this exact frame ('the bell box exactly as before').", "")

# ---------------------------------------------------------------- the floor (S3-07, 6.0 s, 76.0 to 82.0)
s307 = cuts["S3-07"]
s307["secs"] = 6.0
s307["shot"] = ("The held frame from the Hook (H-07): the feet set a parcel down and go; her fingers open toward the "
                "light and rest; the strip goes orange, then dark; night")
keep = {"frames/H-07.png", "frames/S3-07f.png", "frames/S3-07g.png"}
s307["panels"] = [p for p in s307["panels"] if p["img"] in keep]
s307["panels"][0]["note"] = s307["panels"][0]["note"].replace("(Replaces the H-04 floor frame and its never-drawn edits "
                                                              "S3-07b to e.)", "(v3: held 6.0 s, was 10.5.)")
s307["panels"].append(P(
    "S3-07j",
    "IN-PLACE EDIT of frames/S3-07g.png (attach it; pixel-identical except the regions named; attach S0-mummy-hurt "
    "view 5 for the wound): NIGHT, some hours later. (1) LIGHT: the hall dark blue; the strip under the door a THIN "
    "cold white street-lamp line, broken by the dark parcel block (x 60 to 77), a faint narrow cold fan that just "
    "reaches her fingertips; the door, wall, key hook and shelf edge sunk in dark blue, shapes readable; the warm lamp "
    "glow from the left behind the camera stays on her shawl, cheek, hand and glasses (the only warm light). (2) THE "
    "WOUND (her forehead above the right eyebrow, about x 40 to 46, y 56 to 59): the bump swollen into a raised "
    "dark-red lump with a purple edge, the skin split in a short line at its top, ONE thin dark-red line DRIED from it "
    "down to the eyebrow; dry, no fresh blood, nothing on the tiles. (3) HER GLASSES (x 44 to 58, y 73 to 79, not "
    "moved): the RIGHT lens now shows a small spider-web crack catching the lamp glow. Her face, eyes, hand, hair, "
    "body, the box by her knees: unchanged from S3-07g. " + DRY + " " + HURT_NIGHT))
s307["camera"] = ("LOW (about 40 cm), the H-07 door-corner camera. Join IN: HARD cut on the bell's second tone with "
                  "the thud (the fall is heard, never re-shown). LOCKED for the whole 6.0 s: no cut, no move. Panel "
                  "changes on the same plate only: H-07 to f at 2.6 s (the feet lift away, the parcel block stays: a "
                  "6-frame change in the strip only; her fingers open 3.0 to 3.6 s as a drawn move of the hand); f to "
                  "g at 3.8 s (fingers rest; the strip warms to orange over 0.8 s); g to j 4.8 to 5.6 s (a slow time "
                  "dissolve: the light dies to night and the thin white street-lamp line, the wound swells and dries "
                  "in its region only, the lens crack shows). Hold j into E1-01 (the same plate goes on: no cut).")
s307["motion"] = ("Stunned: picture at normal speed, sound muffled. Life: the feet shift weight once before they go; a "
                  "loose grey strand by her lips lifts and falls with her breath all through (she is alive); dust "
                  "motes in the light fan until the light dies.")
s307["dialogue"] = ["COURIER (plain, normal), through the shut door, muffled and far, from 0.9 s: Aunty ji? ... Parcel "
                    "bahar rakh diya hai!"]
s307["sound"] = ("Hard in on the THUD (the Hook's own) and straight to muffled, the faint ring in her ears. BELL 2 at "
                 "0.4 s, muffled and far. The courier's line at 0.9. A box set on the mat outside at 2.6 (dull soft "
                 "knock). No footsteps. A scooter starting at 3.0, fading by 5.0. Then near silence, night coming. NO "
                 "MUSIC (14 s of silence begins here and runs to 1:30).")
s307["action"] = ("Hard cut on the ring: the held frame from the Hook, the thud. Through the door the courier calls; "
                  "the feet set a box down and go. A scooter. Her fingers open toward the light and rest. The strip "
                  "goes orange, then dark. The red mark has swollen, a thin dark line dried down to the brow; one lens "
                  "of the glasses in front of her face is cracked.")

# ---------------------------------------------------------------- E1 the call (8.0 s, 82.0 to 90.0)
E101 = cut(
    "E1-01", "E", 1.4,
    "The same floor picture, night: a ringtone far behind us; her half-open eyes move toward it",
    [
        P("E1-01a",
          "Same plate, camera and set as frames/S3-07j.png (attach it; head locked, features only): change ONLY her "
          "eyes and brows. FACE (lost, then hearing, 2): the upper lids still heavy, iris partly visible, but the eyes "
          "have MOVED toward the camera and a little up (the sound is behind us, up the hall), focusing; the inner "
          "brow ends lifting a little. Mouth unchanged, slightly open. " + DRY + " " + HURT_NIGHT),
    ],
    "Night; the strip is the street lamp's thin white. A ringtone, the one from Scene 2, far behind us. Her half-open "
    "eyes move toward it.",
    "LOW, the door-corner camera, LOCKED: the same plate as S3-07j goes on (no join; the cut boundary is only the "
    "scene's start). j to a: feature paste on the registered eyes at 0.5 s (8 frames). Join OUT: HARD cut on the "
    "second ring at 1.4 (into E1-02: 'her eyes, then what she hears'; the ring points to it).",
    "One slow blink before the eyes move (at 0.3 s, a change). The hair strand by her lips with her breath.",
    [],
    "Still NO music. Night room tone. The ringtone of Scene 2 (the simple marimba ring) at 0.0, far and behind us "
    "(the table up the hall), slightly muffled; second ring at 1.4 on the cut.")

E102 = cut(
    "E1-02", "E", 1.8,
    "The table, close, under the lamp she left on: her phone lights and shivers on the wood beside the plates; the "
    "sweater soft at the edge",
    [
        P("E1-02a",
          "INSERT: a long-lens CROP of the H-01 camera on the table middle (attach frames/H-01a.png and crop its x 30 "
          "to 100, y 50 to 90, redrawn at full detail as a 9:16 frame at the table; never a new angle; attach "
          "frames/S2-05.png for the phone in its brown cover). NIGHT: the pendant lamp ON above (she left it on), its "
          "warm pool on the table; beyond the table edge, the dark hall, deep blue, and her EMPTY chair pushed back "
          "(soft, upper middle). On the wood, as H-01a left them: the two steel plates laid and empty, the lidded dal "
          "pot and roti box on the crochet mat, the steel glasses. Her phone (worn brown flip cover, open) lying face "
          "up beside her plate, the screen LIT (a plain soft glow, no readable text or icons), light spilling at its "
          "edges onto the wood, a faint blur of vibration at its edges. At the LEFT edge, large and soft: the mustard "
          "knit shoulder of the sweater on his chair. Nothing important below y 80. Physics: one phone, flat on the "
          "wood. " + NEVER_MIRROR,
          box=[0, 0, 100, 100], end=[3, 3, 94, 94]),
        P("E1-02b",
          "Same crop and plate as E1-02a, pixel-identical except the phone (in-place edit): the phone has crept about "
          "a finger's width (about 1.5% of the frame) toward the table's near edge and turned a few degrees, a faint "
          "shiver blur on its edges, the screen still lit; its glow on the wood moved with it."),
    ],
    "The table, close, under the lamp she left on: her phone in its brown cover lights at the edges and shivers on "
    "the wood beside the laid plates, creeping a finger's width with every ring. At the edge, the sweater.",
    "INSERT, a crop of the H-01 camera (the S2-07 kind of crop). Join IN: HARD cut on the second ring (her eyes, then "
    "what she hears). Slow eased PUSH 1.00 to 1.04. a to b at 0.8 s on the third ring (the creep, 4 frames). Join "
    "OUT: HARD cut at 1.8 on the fourth ring into E1-03.",
    "Life: the phone's buzz shiver on every ring (a 1-pixel tremble in the build); the lamp steady.",
    [],
    "The ringtone close and clear now (the phone in frame), the phone's buzz rattling on the wood at each ring. Nothing "
    "else: no music, the room at night.")

E103 = cut(
    "E1-03", "E", 2.8,
    "SLOW 3: her face on the floor, close: the wound, no glasses; her lips open to call him and no word comes; her "
    "hand lifts an inch toward the sound and comes down",
    [
        P("E1-03a",
          "CLOSE on the H-07 camera: a closer version of H-07 (attach frames/S3-07j.png and crop it at x 26 to 70, y 46 "
          "to 84 as the first ref, redrawn at full detail as a 9:16 frame: the same camera, the same side, never a new "
          "angle, never mirrored; attach S0-mummy-hurt view 5 and S0-mummy-old for the face). Her head lies on its "
          "LEFT cheek on the tile, the top of her head against the wall at the foot of the door frame (wall and frame "
          "soft at the upper left and right), face three-quarter to camera, about 40 to 45% of the frame width, eyes "
          "at about y 40; her RIGHT hand on the tiles in front of her face at the lower right (palm down, fingers "
          "loosely curled, two thin gold bangles), sharp, normal size; the thin cold strip light from the door's gap "
          "grazing the tiles at the right; the warm lamp glow from the left on her cheek. Loose grey strands across her "
          "cheek and the tile. The wound as S3-07j, now plain at this size: the swollen dark-red lump above the right "
          "eyebrow, the short split, the one dried thin line to the brow. No glasses (they are out of frame below). "
          "FACE (pleading, unable to speak, 3; Pleading row): brows up hard and drawn together; eyes half open but "
          "lifted toward the camera (the sound), a thin wet shine on the lower lids only (no tear falling); lips "
          "parted, a breath. Nothing important below y 80 except the hand's fingertips. " + HURT_NIGHT),
        P("E1-03b",
          "Same camera, plate, head and body as E1-03a: change ONLY the mouth and brows (feature paste on the locked "
          "head). The try at his name: lips drawn back a little, teeth almost together on an 'S', the upper lip "
          "trembling; the brows straining higher in the middle. Eyes as a. Talking panel for the broken 'S... Sau...'."),
        P("E1-03c",
          "Same camera, plate and head as E1-03b (in-place edit of her right hand and wrist only, hand-action method; "
          "everything else pixel-identical). KEY of SLOW 3: her RIGHT hand lifted about an inch off the tiles at the "
          "wrist, the fingers opened and trembling, reaching a little TOWARD THE CAMERA (the sound is behind us); the "
          "bangles slid down the wrist; a gap of tile visible under the palm. Hand joined to its forearm on the tiles. "
          "Face as b, the mouth closed again on a breath."),
    ],
    "Her face on the floor, close: the wound, no glasses. Her lips open to call him. No word comes: a breath, a broken "
    "start, a breath. Her hand lifts an inch off the tiles toward the sound, the fingers trembling, and comes down.",
    "CLOSE, the H-07 camera with a longer lens (size about 2.6 times H-07: a clear change, the same side). Join IN: "
    "HARD cut on the fourth ring. LOCKED, a very slow push 1.00 to 1.03. a to b: feature paste at 0.5 s (the try). "
    "SLOW 3, 0.8 to 2.8 s: the hand lifts to key c by 1.8 s and comes down to rest by 2.7 (the motion step: 3 "
    "in-betweens, the hand-action method with one locked plate and limb mattes), played slow. Join OUT: HARD cut at 2.8 "
    "as the ring stops in the middle of a ring.",
    "SLOW 3: the hand in-betweens played slowly, sound a little muffled. Life: her breath moving the strand by her "
    "lips; one blink before the try.",
    ["MUMMY (the try at his name, not a line): short tries at the first syllable, cut off: 'S...' at 0.5 s, a breath, "
     "'Sau...' at 1.1 s, a breath. No moaning, no long vowel."],
    "The ringtone far behind us again (the camera is at the door), a little muffled. Her breath close. Her two tries. "
    "The ring is CUT OFF in the middle of a ring exactly on the cut at 2.8. No music.")

E104 = cut(
    "E1-04", "E", 2.0,
    "From low behind her chair (the camera of her run): the long hall at night, and she far and small on the floor at "
    "the door. Nobody in the house",
    [
        P("E1-04",
          "The H-02a camera (attach frames/H-02a.png as the CAMERA and ROOM ref: the SAME low camera about 15 cm above "
          "the tiles behind HER chair, the same lens and framing; her chair's back leg at the near LEFT, pushed back as "
          "she left it; attach S0-hall-gone-low only for the empty floor where the runner was (IGNORE its decay, dust and "
          "light), and frames/H-07.png for how she lies). In-place edit of H-02a: REMOVE the running figure, the tiles "
          "clean. NIGHT, the evening of the fall, NOTHING gone off yet: "
          "tiles glossy, plant green, curtains as in H-02a. The pendant lamp ON (warm light behind and above the camera "
          "spilling a little on the near tiles), the rest of the hall deep blue; the strip under the far door a thin "
          "cold-white line. FAR and small at the foot of the wall LEFT of the door (where H-07 has her): OLD MUMMY lying "
          "crumpled on her left side, her front toward us, the shawl a dark shape on the tiles, her right arm forward "
          "toward the strip (her figure about 6% of the frame width, readable as a person at phone size), his parcel "
          "tipped by her knees, the stack beside the door. No face reading at this size. " + NEVER_MIRROR + " " + OLD,
          box=[0, 0, 100, 100], end=[1, 1, 98, 98]),
    ],
    "The ring stops in the middle of a ring. From low behind her chair: the long hall, and she far and small on the "
    "floor at the door. Nobody is in the house.",
    "LOW (about 15 cm), the H-02a camera (her run's camera: the place she ran from), LOCKED. Join IN: HARD cut on the "
    "ring cutting off (a sound suddenly stopping). HOLD 2.0, a barely visible push 1.00 to 1.02 easing to a stop (the "
    "picture must be still for E2's dissolves). Join OUT: dissolve 1.0 s on the SAME plate into E2-01 (night to a grey "
    "morning).",
    "Nothing moves but dust in the lamp light near the camera. HOLD 2.0.",
    [],
    "Silence after the cut-off ring: only night room tone and the clock ticking far behind us. No music (the 14 s of "
    "silence ends here).")

# ---------------------------------------------------------------- E2 the days (9.0 s, 90.0 to 99.0)
E201 = cut(
    "E2-01", "E", 2.5,
    "The same locked picture, a grey morning: she sits up against the wall under the chip, a hand at her forehead; she "
    "looks at her fingers and lets the hand fall",
    [
        P("E2-01a",
          "IN-PLACE EDIT of frames/E1-04.png (attach it; the same camera, room, door, shelf, chair leg, every line in "
          "the same place). A GREY MORNING (the next day): flat cool grey daylight through the right-wall window, the "
          "curtains as before; the pendant lamp still ON but pale and weak in the daylight; the strip under the door a "
          "pale grey line. Nothing gone off yet. OLD MUMMY, far and small, now SITTING UP on the tiles with her back "
          "against the wall LEFT of the door, under the chip in the paint, knees drawn up, the shawl round her, hair "
          "loose; her RIGHT hand at her forehead (on the wound), her head bowed a little; his parcel still tipped "
          "beside her; her glasses not on her (a tiny glint on the tiles by her knee). No face reading at this size. "
          + HURT_DAYS_ON),
        P("E2-01b",
          "Same plate as E2-01a, pixel-identical except her right arm and head (in-place edit, tiny): her right hand has "
          "come down from her forehead to in front of her face, palm toward her, fingers spread (she looks at her "
          "fingers), then (in the build) drops to her knee. Head tilted down to the hand."),
    ],
    "Grey morning. She is sitting up against the wall under the chip in the paint, one hand at her forehead. She looks "
    "at her fingers and lets the hand fall. The lamp is still on, pale in the daylight. Nobody has come.",
    "The SAME locked picture as E1-04 (no move, no cut in E2). Join IN: dissolve 1.0 s from E1-04 (night to morning, "
    "time). a to b at 1.6 s (a tiny drawn move of the arm, 6 frames); the hand falls to her knee by 2.2. Join OUT: "
    "dissolve 1.0 s on the same plate into E2-02.",
    "Life: dust in the grey light; the curtain edge breathes once.",
    [],
    "The bansuri RETURNS here, very soft, alone: the phrase it entered on when he left (0:23). Morning room tone, a "
    "crow far off, the lane faint. The clock ticking.")

E202 = cut(
    "E2-02", "E", 2.5,
    "The same picture, another day, flat noon: she stands in the middle of the hall with her back to us, facing "
    "nothing; one slip under the door; the plant dropping its leaves; the lamp dead",
    [
        P("E2-02",
          "IN-PLACE EDIT of frames/E2-01a.png (attach it; same camera, room and lines; attach S0-hall-gone-low for "
          "where things are going). ANOTHER DAY, flat white NOON light, shadowless, cold. The pendant lamp DEAD (bulb "
          "dark). The potted plant on the shelf by the door drooping, dropped leaves on the tiles around it. ONE small "
          "white paper slip (no text) pushed under the shut door. A first film of dust dulling the tiles. His parcel "
          "still tipped at the foot of the wall. OLD MUMMY stands in the MIDDLE of the hall, about halfway to the door "
          "(full figure about 12% of the frame height), her BACK to us, facing the bare wall between the sofa and the "
          "door, facing nothing; arms hanging at her sides, the shawl slipping off one shoulder, hair loose down her "
          "back, the same saree crumpled; ONE worn rubber chappal on her LEFT foot, the right foot bare (sheet view 2). "
          "No face. " + HURT_DAYS_ON),
    ],
    "Another day, flat noon. She stands in the middle of the hall with her back to us, facing nothing, arms hanging, "
    "hair loose down her back, one chappal on. The plant has dropped its leaves. One white slip lies under the door. "
    "The lamp is dead.",
    "The same locked picture. Join IN: dissolve 1.0 s from E2-01b (another day). Join OUT: dissolve 1.0 s into E2-03.",
    "She does not move (the hold is the point); only her hair end stirs once. Dust in the light.",
    [],
    "The bansuri very soft. Noon: a far pressure cooker from a neighbour, a vendor far down the lane, then quiet. The "
    "clock.")

E203 = cut(
    "E2-03", "E", 4.0,
    "The same picture, days later, dusk: she is not in it; the hall gone off; the clock stops; her voice, bright: "
    "'Kitne duble ho gaye ho, beta.'",
    [
        P("S0-hall-gone-low",
          "REUSED UNCHANGED: the place ref S0-hall-gone-low IS this picture (approve it once in Characters and places; "
          "no second drawing). Days later, dusk: nobody; dust, the web from the dead lamp to the fan, the curtain off "
          "one hook, the plant a brown stalk, four slips under the door, his parcel tipped at the foot of the wall, low "
          "gold light through the window (the light of the day he left).",
          box=[0, 0, 100, 100], end=[0, 0, 100, 100]),
    ],
    "Days later, dusk. She is not in the picture. The hall has gone off. The clock that has ticked since Scene 3a "
    "stops. Gold light comes in low through the window. Over this dead picture, her voice, bright, the Scene 1 warmth "
    "back in it.",
    "The same locked picture. Join IN: dissolve 1.0 s from E2-02 (days). HOLD. Join OUT: HARD cut on 'beta' at 4.0 "
    "(into E3-01; the word points to the chair).",
    "Nothing moves but dust in the gold bars. HOLD.",
    ["MUMMY (bright, warm, the Scene 1 voice), off screen, from 2.0 s: Kitne duble ho gaye ho, beta."],
    "The bansuri low. The CLOCK STOPS at 1.5 s (the tick simply does not come). Dusk room tone, birds going home far "
    "off. Her line from 2.0 to about 3.9, close and warm (not far: she is in the house), the cut on 'beta'.")

# ---------------------------------------------------------------- E3 the sweater (18 s incl. black, 99.0 to 118.0)
E301 = cut(
    "E3-01", "E", 1.5,
    "His chair, nobody in it: her hand runs down the sweater's sleeve; the sleeve is flat under her palm",
    [
        P("E3-01a",
          "INSERT: a long-lens CROP of the master/H-01 direction on HIS chair back (attach frames/S0-hall-gone-master.png "
          "and crop it on his chair and sweater, redrawn at full detail as a 9:16 frame; attach frames/S1-03a.png for "
          "how the sweater hangs: shoulders over the top rail, sleeves down the chair back toward us). The mustard "
          "hand-knit cable sweater fills the frame from the top rail (y 10) down the slatted chair back, faded, dusty; "
          "the gold dusk patch lying warm across it. HER RIGHT hand (old, thin, veins, two thin gold bangles, the "
          "maroon elbow-sleeve edge and the shawl's fringe at the top) comes over the top rail from the upper right and "
          "lies on the upper part of the RIGHT sleeve (picture left), palm down, fingers together, gentle. The sleeve is "
          "FLAT under her palm: no arm inside, the knit pressed to the wooden slats. No face. Nothing important below y "
          "80. " + PHYS),
        P("E3-01b",
          "Same crop and plate as E3-01a, pixel-identical except her hand and the sleeve under it (in-place edit, "
          "hand-action method): her palm has run DOWN the sleeve to about the elbow, the sleeve still flat under it, "
          "the cleaner swept band of knit behind her palm where the dust came off."),
    ],
    "Cut on 'beta': his chair, nobody in it. Her hand runs down the sweater's sleeve; the sleeve is flat under her "
    "palm.",
    "INSERT, a crop of the master direction on his chair (the same side as every hall camera: no reverse). Join IN: "
    "HARD cut on 'beta' (the word points to it). a to b: the stroke 0.2 to 1.2 s (GIF move: keys plus 2 in-betweens). "
    "Slow eased push 1.00 to 1.04. Join OUT: cut on action as her hand leaves the sleeve and rises (soft 6 frames into "
    "E3-02; her hands arrive on the shoulders).",
    "Life: dust lifting off the wool behind her palm in the gold light.",
    [],
    "A soft brush of a palm on wool; her bangles (the house's sound coming back). The bansuri low. The room at dusk.")

E302 = cut(
    "E3-02", "E", 5.5,
    "Her face above the sweater's shoulders, close, the happiest since he left: 'Tumne kaha tha na... aake pehnunga.' "
    "SLOW 4: both palms lift and pat the knit shoulders flat: the naap",
    [
        P("E3-02a",
          "CLOSE, standing height, on the hook's line (attach frames/S0-hall-gone-master.png for the room and light and "
          "frames/S1-02a.png for the naap staging: in Scene 1 she stood behind HIM with her hands on his shoulders; now "
          "the sweater takes his place). The sweater on his chair is NEAR and LOW: its knit shoulders across the bottom "
          "of the frame (y 66 to 90, the top rail under them), seen from its front (it faces us, like a son sitting "
          "facing us). OLD MUMMY stands just BEHIND it (on the table side of his chair), facing us, leaning a little "
          "over it: her face at about x 50, y 34, about 30% of the frame width, both her hands resting on the knit "
          "shoulders (her RIGHT hand on the picture-left shoulder, LEFT hand on the picture-right one, fingers spread on "
          "the wool, two thin gold bangles on the right wrist). The shawl over her shoulders. Behind her, soft: the "
          "dusty table with the two plates, her empty chair, the dim hall and far upper RIGHT the shut door; the gold "
          "dusk patch warm on her face and the sweater, the rest cool. FACE (real small smile, warm, 2 to 3; her "
          "happiest since S1): brows relaxed and softly up, the lower lids pushed up with a light eye crinkle, eyes "
          "OPEN and bright (no crescent), looking DOWN at the sweater's collar as if at his face; both mouth corners up, "
          "lips parted mid-word with a soft laugh (talking panel). The wound and glasses must read: the scab, the "
          "bruise on the eyelid, the crooked glasses with the cracked right lens (picture left). " + DRY + " " +
          HURT_DAYS_ON + " " + PHYS,
          box=[0, 0, 100, 100], end=[2, 2, 96, 96]),
        P("E3-02b",
          "Same camera, plate and head as E3-02a (in-place edit of both arms and hands, hand-action method; the face "
          "locked, mouth closed in the smile). KEY 1 of SLOW 4: both palms LIFTED about 10 cm off the knit shoulders, "
          "flat, fingers together, ready to pat; the wool a little raised where her hands left it. Eyes on the "
          "shoulders."),
        P("E3-02c",
          "Same camera, plate and head as E3-02a (in-place edit of arms, hands and the features). KEY 2: both palms "
          "come DOWN flat on the knit shoulders, the wool giving under them (pressed, a soft fold out at each side), "
          "exactly the Scene 1 pat. FACE for the HOLD (the warmest, 3): lips closed in a full soft smile, both corners "
          "up, cheeks lifted, eye crinkle, eyes OPEN, soft, on the collar. " + DRY),
    ],
    "She stands at the chair as she stood behind him in Scene 1. Her face above its shoulders, close: the happiest we "
    "have seen her since he left. She gives his promise back to him. Then both palms lift and come down on the knit "
    "shoulders, and pat them flat, twice: the naap. The wool gives under her hands.",
    "CLOSE, standing eye height on the master/H-01 side (a camera position not used elsewhere in E: the button of the "
    "scene's warm half). Join IN: soft cut 6 frames on action (her hand rises from the sleeve onto the shoulder). Slow "
    "eased PUSH 1.00 to 1.06 toward her face. a: the line 0.1 to 2.5 s. SLOW 4, 2.5 to 4.5 s: a to b (palms lift) by "
    "3.1, b to c (palms down) at 3.6, up and down again for the second pat by 4.4 (the motion step: 3 in-betweens; "
    "Scene 1's pat in-betweens are the guide). HOLD c 1.0 (4.5 to 5.5). Join OUT: soft cut 6 frames into E3-03 (a "
    "little later: the cooler gold and her seated tell the time; a dissolve would double her face, the two faces do not "
    "sit eye on eye).",
    "SLOW 4 played slowly, sound soft. Life: one blink before the pats; the wool settling after each pat.",
    ["MUMMY (soft laugh, warm, the Scene 1 voice), from 0.1 s: [laughs softly] Tumne kaha tha na... aake pehnunga."],
    "Her line close and warm, the pause inside it held. The bansuri's widest phrase BEGINS on the first pat (2.9 s), a "
    "soft tanpura on E joining under it. Two soft pats on wool. The room falls quiet under the music.")

E303 = cut(
    "E3-03", "E", 10.5,
    "The hook's camera: close on her face, listening to 'him', laughing softly; ONE unbroken zoom out to the whole dead "
    "hall; the bell; 'Bajne do, beta. Tum khao.'; black on the second ring",
    [
        P("E3-03a",
          "INNER LAYER (the start). IN-PLACE EDIT of frames/H-00a.png (attach it as the PLATE: the SAME camera, lens "
          "and framing as frame 0 of the reel, her face centre at x 58, y 34, about 40% of the frame width; attach "
          "frames/S0-hall-gone-master.png for the room's state and S0-mummy-hurt for her). A little later the same dusk, "
          "the gold a shade cooler: the warm light now from the low window sun (the lamp is dead), lying on her face and "
          "on the near sweater; the hall behind her dim and dusty. Near LEFT edge: the mustard knit shoulder of the "
          "sweater, now with HER maroon-brown shawl with the cream border laid round its shoulders (x 0 to 16). HER: "
          "seated at her place, NO shawl, forearms bare (sheet view 3), hair loose, the crooked cracked glasses, the "
          "scab and bruise. FACE (listening, happy, 2): brows relaxed and softly up, eyes OPEN and bright, looking just "
          "LEFT of camera at 'him' (the sweater), lips closed, a small warm smile, both corners up, a light eye crinkle. "
          "This must answer frame 0: same camera, same size, hopeless then, happy now. " + DRY + " " + HURT_DAYS_OFF,
          box=[0, 0, 100, 100], end=[0, 0, 100, 100]),
        P("E3-03a2",
          "Same camera, plate and head as E3-03a: change ONLY the eyes, brows and mouth (feature paste on the locked "
          "head). She laughs softly at an answer we do not hear: mouth a little open in a soft laugh, both corners up, "
          "cheeks lifted, lower lids pushed up with an eye crinkle, eyes OPEN (no crescent), still on 'him'. " + DRY),
        P("E3-03b",
          "MIDDLE LAYER: the same camera axis zoomed out 2 times. Draw it as an OUTPAINT of E3-03a at half size: "
          "E3-03a's whole picture occupies exactly the region x 29 to 79, y 17 to 67 of this frame (her face stays at "
          "x 58, y 34: the zoom's fixed point), and everything outside it is new and matches it at the seams. The "
          "framing is now about H-01a's (attach it for the table and the sweater at this size): the table across the "
          "lower third with the two plates (his with dried dal in the katori and a hard dried roti, hers empty), the "
          "dal pot and roti box with lids off, the dark dead phone beside her plate, dust on the wood; the sweater on "
          "his chair at the near LEFT, bigger, her shawl round its shoulders (it reaches the frame edge: a real "
          "foreground object, cut out as its own parallax layer in the build); her bare forearms on the table, her "
          "RIGHT hand on the rim of HIS plate. Behind her the dim dusty hall, the door far upper right. " + HURT_DAYS_OFF +
          " " + PHYS),
        P("E3-03b2",
          "Same as E3-03b, pixel-identical except her right arm, hand and his plate (in-place edit, hand-action "
          "method): she has PUSHED his plate of dried food nearer to his chair (about 10 cm toward the sweater, a short "
          "drag line in the dust on the wood), her hand still on its rim, her shoulders drawn in a little from cold."),
        P("E3-03c",
          "OUTER LAYER (the end): the same camera axis zoomed out 4 times (2 times E3-03b). Draw it as an OUTPAINT of "
          "E3-03b at half size: E3-03b occupies exactly x 29 to 79, y 17 to 67 of this frame (her face still at x 58, y "
          "34, now about 10% of the frame width, small). The WHOLE dead hall from her table, seated eye height just "
          "right of his chair (attach frames/S0-hall-gone-master.png for every object and its state; it is the same "
          "room from the master's side): above, the DEAD pendant lamp and the long cobweb to the ceiling fan; the dusty "
          "tiles, the cane sofa at the left, Papa's small photo, the plant a brown stalk, the curtain off one hook on the "
          "right-wall window, the low gold sun coming through it onto the table, her and the sweater (the only warm "
          "patch); far behind her, small at the end of the long hall: the shut front door, FOUR white slips under it, "
          "his parcel tipped at the foot of the wall left of it, the stack up to the chime box. Near LEFT, large: his "
          "chair and the sweater with her shawl round its shoulders (x 0 to 30, y 40 to 100). She has her back to the "
          "door. Nothing important below y 80 except the near chair. " + HURT_DAYS_OFF + " " + NEVER_MIRROR),
        P("E3-03c2",
          "Same as E3-03c, pixel-identical except her right arm, head and mouth (in-place edit at this small size): on "
          "the bell her head does NOT turn; her RIGHT hand goes out across the table, palm DOWN, toward the sweater, as "
          "if he had started to get up; her face (tiny) still smiling at it, lips mid-word."),
    ],
    "A little later, the gold a shade cooler. She sits at her place across from it: the hook's first picture, the same "
    "camera. Close on her face: she is listening to 'him', nods, laughs softly. The zoom out begins and never stops. "
    "Her hand pushes the plate of dried food nearer to his chair. Her arms are bare; her shawl is round the sweater's "
    "shoulders. She shivers once and keeps smiling. The dead hall opens round them, the door far behind her. The bell. "
    "She does not turn: 'Bajne do, beta. Tum khao.' The bell again: black.",
    "The HOOK'S CAMERA (H-00a's axis, seated eye height just right of his chair). ONE unbroken ZOOM OUT over the three "
    "nested layers (one large drawing made sharp at both ends: a inside b inside c, each registered into the next by "
    "feature alignment; her face at x 58, y 34 is the fixed point the whole way). Scale 4.0 to 1.0 over 10.5 s, eased: "
    "slowest for the first 3 s while her face fills the frame, faster as the hall opens, slowest at the end. Inner "
    "layers blend out as they shrink below 70% of the frame (a by about 4.5 s, b by about 7.0 s), so the bell beat "
    "plays on c alone. The sweater-and-shawl near left is cut out as a foreground layer and slides out a little faster "
    "than the room (parallax, a real foreground). Pose changes: a to a2 (laugh) at 1.5 s (feature paste); b to b2 (the "
    "plate pushed) 3.6 to 4.4 s (drawn move); a shiver 5.5 s (a 2-frame body tremble in the build, no drawing); c to "
    "c2 (hand out palm down) at 7.3 s, the line 7.6 to 9.6. Join IN: soft cut 6 frames from E3-02c (a little later; no dissolve: two different face drawings). "
    "Join OUT: HARD CUT TO BLACK on the second ring at 10.5; black 1.5 s to the end of the reel (1:58.0).",
    "Life: she nods once at 1.2 s (a small chin dip in the build, head locked); her laugh; the shiver; dust in the gold "
    "bars. She never looks at the door.",
    ["MUMMY (warm, unhurried, the Scene 1 voice), at 7.6 s, far with the picture: Bajne do, beta. Tum khao."],
    "Only the room at first (her small laugh at 1.5 s). The bansuri at its widest through the zoom, cresting about 4 s "
    "(1:50) as the hall opens; the volume does not jump; no drum, pulse or hit. Her voice gets far with the picture. "
    "BELL at 7.0 s (1:53), clear, from the door: the music does not react, as she does not. Her line 7.6 to 9.6. BELL "
    "again at 10.5 (1:56.5): BLACK on the ring; the tanpura lets go; the bansuri's long last note alone over the black "
    "(1.5 s). No narrator, no card, no text.")

# ---------------------------------------------------------------- assemble
order = [
    cuts["S0-REF"],
    H00, h01, h02, h05, h06, h07,
    cuts["S1-01"], cuts["S1-02"], cuts["S1-03"], cuts["S1-07"], cuts["S1-08"],
    *[cuts[k] for k in s2_secs],
    S3A1, S3A2, S3A3,
    S3B1, s303, s304, s305, s306, s307,
    E101, E102, E103, E104, E201, E202, E203, E301, E302, E303,
]

note = (
    "Story v3 (STORY-V3.md, approved; Hook option A in HOOK-3S.md; the wall fall in H-FALL-PLAN.md). About 1:58.0: "
    "the cuts sum to 116.5 s and the reel ends on 1.5 s of black. Plain cut list: V3-PLAN.md. Set, states, faces and "
    "join audits: DETAILS.md (the 'Story v3' part is newest and wins). Fixed set for the whole reel: one hall, every "
    "camera on the inner side looking toward the door (his chair near LEFT, her chair facing us, door far upper RIGHT, "
    "window on the right wall); never a reverse, never mirror a drawing. "
    "Hook H (0:00 to 0:05.1): H-00 (new close faces H-00a/b), H-01 (H-01b), H-02 (H-02a), the wall fall H-05, H-06, "
    "H-07 on S0-hall-doorcorner. H-01a is no longer in the Hook: it ends the wait in S3-05. "
    "Scene 1 (0:05.1 to 0:27.5): S1-01, S1-02, S1-03, S1-07, S1-08 (S1-04, S1-05, S1-06 out of the cut list; frames "
    "kept on disk). Scene 2 (0:27.5 to 0:56.5): all approved cuts, gaps tightened. Scene 3a (0:56.5 to 1:06.0, no "
    "words): S3-A1 to S3-A3. Scene 3b (1:06.0 to 1:16.0): S3-B1, S3-03 to S3-06 (S3-01, S3-02 dropped). The floor "
    "(1:16.0 to 1:22.0): S3-07 (H-07, f, g, j). The end E (1:22.0 to 1:58.0): E1 the call (E1-01 to E1-04), E2 the days "
    "(E2-01 to E2-03, one locked picture), E3 the sweater and the zoom out (E3-01 to E3-03). The son is never seen "
    "after S1 and never arrives. Refs (S0-REF) gate every scene that uses them: new in v3 are S0-mummy-hurt, "
    "S0-hall-gone-low (also used as E2-03) and S0-hall-gone-master; S0-hall-doorcorner is still to approve. No music in "
    "the Hook; the bansuri enters at 0:23, is silent 1:16 to 1:30, returns at 1:30, opens at 1:43."
)

new = {k: v for k, v in old.items() if k != "cuts"}
new["note"] = note
new["cuts"] = order
OUT.write_text(json.dumps(new, indent=1, ensure_ascii=False) + "\n")

# report
t = 0.0
for c in order:
    if c.get("refs"):
        continue
    print(f"{c['id']:7s} {t:6.2f} {c['secs']:5.2f}  {' '.join(p['img'][7:-4] for p in c['panels'])}")
    t += c["secs"]
print("total cuts secs", round(t, 2), "+ 1.5 black =", round(t + 1.5, 2))
