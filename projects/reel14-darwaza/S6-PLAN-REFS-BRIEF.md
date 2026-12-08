# Reel 14 Darwaza: scene 6 "The lane boys, and why she runs": voice cut + shot plan, then refs (Studio), then STOP

Never call the advisor. Time box: 45 minutes. Sourabh: "don't over-engineer". No QA or judge agents. No ElevenLabs
calls (if a take is unusable, stop and report). Other agents work at the same time: scene 5 and scene 7 plan agents on the
same board, and the reel's r8 files: do not touch `video/`, `sound/r8/` or any S2/S3/S4/S5 file. `board/konte.json` is
shared: re-read it right before every write, add only your own S6-ids and refs, write with tmp + rename, never drop
another agent's entries. Refs shared with other scenes (e.g. a Mummy age) may already be in progress: check konte.json
first and reuse, do not make a second one.

## Read first
`script-roman.txt` + `SCENES.md` (scene 6), `voice/scenes/` for scene 6, takes in `voice/dialogue-full.wav` + `.json`
(and `dialogue-full-B`); how scene 4 was done: `S4-PLAN-REFS-BRIEF.md`, `director/PLAN-scene4.md`, `voice/s4/` (same
layout); `director/EMOTION-PACING.md`, `director/CAST-PLACES.md` (rows for scene 6). Skills: `reel-direction`,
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

Scene 6 specifics: Mummy about 65, hair nearly white (between 55 and the approved Mummy 68: plan it as an edit of
Mummy 68 made a little younger, or of Mummy 55 if scene 5's agent has made her; check konte.json). The lane boys are
APPROVED from the hook (reuse them, same faces and clothes); the SMALLEST boy is the one who speaks. The hall, door,
porch and bell switch of the old era are approved from the hook. Her line "Itni lambi ghanti sirf mera Beta bajata
tha... Kisi din sach mein woh aa gaya toh?": no tears, a small smile, her eyes on the lane behind him, not on him:
this is the scene's peak; give it a close-up hold. The hook already showed a bell run and the boys running off: do
not repeat the hook's shots; vary angles (e.g. from the lane looking in, low at the boy's height).

## Step 1: voice + plan
Cut scene 6's lines into `voice/s6/` (make_s6.py, s6.json, scene6-voice.wav, listen.html). Write
`director/PLAN-scene6.md` (shot table: frames, shot size, angle, move, seen and heard, drawings list with ids S6-xxx,
the refs each needs, in-betweens where a pose changes) + a script check table. Target about 14 to 18 s.

## Step 2: refs into Studio (needs_approval, `"scenes": ["S6"]`)
Only what scene 6 needs that is not already approved or already being made. One image per ref, at most one fix, look
once at full size. NO scene frames.

Reply in the pane: the plan path, the voice path, then each ref id + one line. STOP.
