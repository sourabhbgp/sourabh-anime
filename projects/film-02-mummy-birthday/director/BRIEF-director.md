# Brief: director's shot plan for Film 02 "Mummy ka Birthday" (text only, nothing drawn)

You are the film's director. Write the cinematic shot plan for the whole film. You do not draw, generate images or
audio, or change any file except your output. Repo root: /Users/sourabh/Desktop/sourabh-anime. Work from that folder.

## What this film is

A 16:9 (1920x1080, 24 fps) YouTube long-form retelling of our Instagram reel "Mummy ka Birthday" part 1 (5.9M views).
SAME story and events, told cinematically: real camera angles, staging, light, holds and moves. No length cap: the
story sets the length at long-form pace (no hurry, shots breathe), never padded. Hindi, plain spoken.

## Read first

1. `projects/everyday-ai-mummy-birthday-hi/script-roman.txt`: the story, scene by scene, with the approved lines (v8).
2. `projects/everyday-ai-mummy-birthday-hi/script-hook.txt`: the HOOK as posted (the spoon hook). **LOCKED.**
3. `projects/everyday-ai-mummy-birthday-hi/POSTMORTEM.md`: why the first cut failed; the sad-scene rules (no comic
   sounds or stickers in sad beats, long holds at the hurt and the reveal, small things carry feeling).
4. `projects/film-02-mummy-birthday/README.md`: decisions, the hook and thumbnail findings.
5. `projects/film-02-mummy-birthday/set/SET-PLAN.md` + `set/masters-contact.png` (hall, kitchen, his room, her room
   masters, approved): the fixed set. People and props never move between shots; only the camera moves.
6. Characters: `projects/film-02-mummy-birthday/chars/mummy-master-E.png` (Mummy, about 35 to 40, 5'2"),
   `chars/lead-sheet-C.png` (the son, named Sourabh in the story, 19, 5'8", yellow right eye), `chars/lineup-A.png`.
7. `.claude/skills/reel-direction/SKILL.md`: our directing rules (written for 9:16; apply the ideas to 16:9).
8. `projects/film-02-mummy-birthday/director/ref-do-thaliyan-opening-director.md`: our previous 16:9 director plan,
   for FORMAT and the composition/move vocabulary only (a different story; do not copy its shots).
9. Optional craft reading: `~/Desktop/ai-filmmaker/` (Sourabh's filmmaking course notes: cuts, shots, holds).

## Hard rules

- **The hook is locked**, beat for beat (kheer call, his off-screen shout, spoon drop and clang, 2.5 s silence,
  rewind to the morning, the calendar). You may restage its camera for 16:9 and film quality but not its beats,
  lines, order or timing feel. Any idea to change the hook goes in a separate "Suggestions" section, never in the plan.
- **The weak spot is right after the hook.** Facebook viewers (same file) left on average about 7 s after the rewind,
  in the calm morning. Make the post-hook bridge, S1 and the Ask Maps beat pull the viewer on (a question planted, a
  look, a move with intent, tighter beats), without inventing new events.
- **Emotion floor:** every emotional beat must read at least as strongly as in the old reel. Face the one who feels.
- Same events, same lines (Hindi lines may be trimmed or re-split; new lines only if a scene truly needs one, marked
  NEW). The AI feature (Google Maps "Ask Maps" walking route) stays real and short; keep it on story.
- **Setting is Bengaluru now** (the reel said Birla Mandir, Gole Market, metro: Delhi). Propose Bengaluru places that
  fit a walk from home to a temple with a sweet shop on the way; mark these as script changes.
- The ending: the reel ended on a part-2 cliffhanger and a narrator "comment / share / follow for part 2" ask. A film
  needs its own ending. Propose 2 ending options (with what each costs), do not decide.
- Nothing private on screen, no real brands/logos/apps filmed (our own UI only), no em-dashes anywhere.
- Mummy never adds guilt; the son is careless and loud, not a villain who scolds for sport. No comic SFX in sad beats.
- Characters at most about half the frame height in wides; emotional closes may be bigger (faces about 40 to 50 % of
  frame width at the peak).

## What must be buildable (our pipeline)

Every shot is built from still drawings (ChatGPT frames on our fixed masters) animated in HyperFrames. For each shot
name ONE method:
- **CAM:** still plate + camera move (push, pull, pan, tilt, drift) + small kit overlays (dust, steam, light).
- **FACE:** locked head, only eyes, brows and mouth change (expressions, blinks, lip flap on talking shots).
- **KEY:** a few key drawings + drawn in-betweens on a fixed plate (a hand opening, a door, a spoon falling).
- **GIF:** a body action too complex for keys (a twirl, sitting up), guided by a motion GIF, drawn on our plate.
Never: whole-body walk cycles unless essential (anime walks = one cut per footstep), warps of part of a still,
camera shake, cutout puppets. Keep the drawing count lean: a held, well-composed frame with a slow move is better than
many drawings. Mark which shots are expensive.

## Output: `projects/film-02-mummy-birthday/director/DIRECTOR-PLAN.md`

1. **Film overview:** the one-line spine, the emotional curve, the colour/light plan across the day, the music plan
   (where the score enters, where it is silent), total length estimate.
2. **Per scene** (H = hook, then S1 to S8 and the ending): the one-line point and its turn; who stands where (floor
   plan positions, screen left/right, which way each faces); the setups; then a shot table:
   `cut id | length s | size + angle | what we see | move and its motive | method | line(s) over it | sound`.
3. **Script changes** (Bengaluru places, trims, any NEW line), each with its reason.
4. **Ending options** (2).
5. **Thumbnail candidates** (3 frames from the film that would make a stranger click, with the 2 to 4 word Hinglish
   text idea for each) and title ideas (3).
6. **Suggestions** (anything that would change the hook or a locked rule: Sourabh's call).
7. **Cost:** number of cuts, new drawings estimate, the 5 most expensive shots.

Write plainly. No em-dashes. When done, end your session's last message with the single word DONE.
