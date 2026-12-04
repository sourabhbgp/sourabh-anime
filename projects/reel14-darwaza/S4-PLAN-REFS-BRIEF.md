# Reel 14 Darwaza: scene 4 "Far away": voice cut + shot plan, then its characters and places (Studio), then STOP

Never call the advisor. Time box: 45 minutes. Sourabh: "don't over-engineer". No QA or judge agents. No ElevenLabs
calls (if a take is unusable, stop and report). Another agent draws the scene 2>3 transition on the same board: re-read
`board/konte.json` right before writing and only add your ids.

## Read first
`script-roman.txt` + `SCENES.md` (scene 4), `voice/scenes/s04.txt`, takes in `voice/dialogue-full.wav` + `.json`;
how scene 3 was done: `S3-VOICE-PLAN-BRIEF.md`, `director/PLAN-scene3.md`, `voice/s3/` (same layout); refs:
`REFS-S3-BRIEF.md`, `director/CAST-PLACES.md` (rows for scene 4). Skills: `reel-direction`, `cinematic` (section
"Composition and frame space (9:16)"), then `studio`, `reel-art`, `continuity-check`, `reel-expression`.

## Rules from Sourabh (keep all)
Figure 50 to 70 % of frame height; floor/ceiling <= 25 %; true scale between people and objects; a character going
somewhere is side-on with the goal in frame; abroad is SHOWN, never said; old/lived-in looks real; the lead is never
restyled (costume edits only, gold eye on picture left); slow push/pull on every shot, soft transitions; every script
SEE line gets a frame (write a check table like `board/S2-SCRIPT-CHECK.md`). The scene 3 > 4 join: scene 3 ends on
Mummy 48 at the doorway smiling at the switch while the cab fades; scene 4 opens on the plane over the lane.

## Step 1: voice + plan
Cut scene 4's lines into `voice/s4/` (as `voice/s3/`: make_s4.py, s4.json, scene4-voice.wav, listen.html). His line is
a PHONE voice in her shot and a direct voice at the airport: plan which. Write `director/PLAN-scene4.md` (shot table:
frames, shot size, angle, move, what is seen and heard, the drawings list with ids S4-xxx, and every ref each needs).
Target about 6 to 8 s.

## Step 2: refs into Studio (needs_approval, `"scenes": ["S4"]`)
Only the characters, costumes and places scene 4 needs that are not already approved (check `board/konte.json` S0-REF
and `board/frames/S0-*`). Likely: the sky over our lane with a plane (edit/outpaint of the approved lane or porch
view), the foreign airport outside in snow (new: glass terminal, English-only signs, no brands, no readable words),
Beta 25 in a winter coat (costume edit of `S0-beta25-travel`), Mummy 48 at her seat by the phone in the 48-era hall
(phone of that era: a keypad mobile, as in the hook). One image per ref, at most one fix, look once at full size.
NO scene frames: Sourabh approves every character and place first.

Reply in the pane: the plan path, the voice path, then each ref id + one line. STOP.
