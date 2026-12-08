# Reel 14 Darwaza: scene 5 "Work, and the calls stop": voice cut + shot plan, then its characters and places (Studio), then STOP

Never call the advisor. Time box: 45 minutes. Sourabh: "don't over-engineer". No QA or judge agents. No ElevenLabs
calls (if a take is unusable, stop and report). A builder is rendering r8 at the same time: do not touch `video/`,
`sound/r8/` or any S2/S3/S4 file. Re-read `board/konte.json` right before writing and only add your own ids.

## Read first
`script-roman.txt` + `SCENES.md` (scene 5), `voice/scenes/` for scene 5, takes in `voice/dialogue-full.wav` + `.json`
(and `dialogue-full-B` if scene 5 is there); how scene 4 was done: `S4-PLAN-REFS-BRIEF.md`, `director/PLAN-scene4.md`,
`voice/s4/` (same layout); `director/EMOTION-PACING.md` (the slow pace he asked for), `director/CAST-PLACES.md`
(rows for scene 5). Skills: `reel-direction`, `cinematic` (section "Composition and frame space (9:16)"), then `studio`,
`reel-art`, `continuity-check`, `reel-expression`.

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
The scene 4 > 5 join: scene 4 ends on Mummy 48's relieved smile at her seat by the phone; scene 5 opens on the SAME
seat, years later (grey in her hair): a time dissolve on the same framing is the natural join; plan it.
The scene ends on the silent phone in her lap, her eyes on the door (HOLD 2.0): that is the scene's pain beat.

## Step 1: voice + plan
Cut scene 5's lines into `voice/s5/` (as `voice/s4/`: make_s5.py, s5.json, scene5-voice.wav, listen.html). Write
`director/PLAN-scene5.md` (shot table: frames, shot size, angle, move, what is seen and heard, drawings list with ids
S5-xxx, every ref each needs, in-betweens where a pose changes). Target about 14 to 18 s.

## Step 2: refs into Studio (needs_approval, `"scenes": ["S5"]`)
Only what scene 5 needs that is not already approved (check `board/konte.json` S0-REF and `board/frames/S0-*`). Likely:
Mummy about 55 (Mummy 48 with grey streaks through the braid, tired eyes, same seat; edit of the approved Mummy 48),
Beta about 30 at work (costume edit of Beta 25: office shirt with his mustard, headset round the neck, tired eyes,
light stubble), the colleague (about 30, abroad, not Indian, silent, shirt, night), his office at night (desk, two
screens, glass door, snow at the window, city lights), her hall at the seat in the 55-era evening light. One image per
ref, at most one fix, look once at full size. NO scene frames: Sourabh approves every character and place first.

Reply in the pane: the plan path, the voice path, then each ref id + one line. STOP.
