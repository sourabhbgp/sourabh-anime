# Reel 14 Darwaza: scene 7 "The fall, her side": voice cut + shot plan, then refs (Studio), then STOP

Never call the advisor. Time box: 45 minutes. Sourabh: "don't over-engineer". No QA or judge agents. No ElevenLabs
calls (if a take is unusable, stop and report). Other agents work at the same time: scene 5 and scene 6 plan agents on the
same board, and the reel's r8 files: do not touch `video/`, `sound/r8/` or any S2/S3/S4/S5 file. `board/konte.json` is
shared: re-read it right before every write, add only your own S7-ids and refs, write with tmp + rename, never drop
another agent's entries. Refs shared with other scenes (e.g. a Mummy age) may already be in progress: check konte.json
first and reuse, do not make a second one.

## Read first
`script-roman.txt` + `SCENES.md` (scene 7), `voice/scenes/` for scene 7, takes in `voice/dialogue-full.wav` + `.json`
(and `dialogue-full-B`); how scene 4 was done: `S4-PLAN-REFS-BRIEF.md`, `director/PLAN-scene4.md`, `voice/s4/` (same
layout); `director/EMOTION-PACING.md`, `director/CAST-PLACES.md` (rows for scene 7). Skills: `reel-direction`,
`cinematic` (section "Composition and frame space (9:16)"), then `studio`, `reel-art`, `continuity-check`,
`reel-expression`.

## Rules from Sourabh (keep all)
Slow emotional pace like Poora / Mummy ka Birthday: holds and music build the feeling, no junk frames. Close-ups for
the emotional beats (her face 40 to 50 % of frame width). Faces LIGHT (glassy, lightly filled eyes, no crying, no red).
Figure 50 to 70 % of frame height elsewhere; floor/ceiling <= 25 %; true scale; abroad is SHOWN, never said (snow at
his office window, English-only signs, no brands, no readable words). The lead is never restyled (costume edits only,
gold eye on picture left, mustard yellow visible in every costume). One constant slow push per shot (the r8 rate,
6e-4/frame); hard cuts where her face changes size; dissolves only for time/place. Every script SEE line gets a frame
(check table like `board/S2-SCRIPT-CHECK.md`). Phone calls: plan which line is direct and which is a phone voice in
the other person's shot (scene 4 did "Mummy! Pahunch gaya!" direct, the rest as phone voice in her shot).
Mother never adds guilt: "Main kahan bhaagi ja rahi hoon" is light and warm, never a dig.
Length: plan at the full slow pace; Sourabh will cut down later.

Scene 7 specifics: Mummy 68 and Mummy 68 with the bump (red swollen bump on her LEFT forehead, no blood) are APPROVED,
and so are the old-era hall, her seat, the door and the floor from the hook. The hook (`director/PLAN-hook-v2.md`, the
approved hook frames S1-H*) already SHOWS the run and the fall; the script says they are NOT shown again. Scene 7 is
her side: the same seat, alone, the long ring starts, her head comes up; CUT to the floor, silence; she lifts her head,
the bump, eyes on the shut door, and she is SMILING. Her line "Beta...? Abhi toh daanta bhi nahi... ungli kyun hata
li?" is hesitant, voiced, puzzled, fond, never whispered. Then HOLD 2.5 on her face: nobody comes. This is a
heartbreak beat: her face must read (glistening eyes, brows up) yet she smiles; light, never crying. Reuse approved
hook frames wherever they fit (the floor-face ending S1-H9f* may be the very same moment: plan how scene 7 meets it
without repeating it, e.g. a new angle or a closer size), and plan only the new drawings it truly needs.

## Step 1: voice + plan
Cut scene 7's line into `voice/s7/` (make_s7.py, s7.json, scene7-voice.wav, listen.html). Write
`director/PLAN-scene7.md` (shot table, drawings list with ids S7-xxx, which hook frames are reused, the refs each
needs) + a script check table. Target about 10 to 14 s.

## Step 2: refs into Studio (needs_approval, `"scenes": ["S7"]`)
Probably none new: if every ref is approved, say so and add none. NO scene frames.

Reply in the pane: the plan path, the voice path, then each ref id + one line (or "no new refs"). STOP.
