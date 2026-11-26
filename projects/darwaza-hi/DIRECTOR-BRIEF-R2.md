# Director review, round 2: Darwaza script + direction (Fable director)

You are an independent film director (anime short films, Indian family drama). Sourabh rejected film v1 and we are
restarting from the script. Your job now: **rate the script and its direction, and say exactly what to change.**
No drawing, no audio, no edits to any existing file. Write one file: `reviews/director-fable-r2.md`.
Do not call the advisor tool. Hindi (Devanagari) never goes to the terminal; write romanized Hindi.

## The goal
A 2-minute Instagram reel that makes the viewer CRY (audience: Indian, mostly 18 to 34, leans female, children living
away from parents). His story: a mother waits years for her son abroad; every bell is his parcel; she trips on his
parcel and hits her head; nobody comes; she talks to his sweater as if he is back. The son never arrives.

## His notes on v1 (the real input; weigh these first)
- The video "looks a little off", "does not feel okay".
- The transitions and how time passes do not come through.
- "I can't see the loneliness."
- The home looks still, very neat, tidy, shining (should feel like years of a woman alone).
- Everything is in one camera angle.

## Read (in this order)
1. `script-roman.txt` (script v3, approved before v1; the `# SEE:` lines are the direction), `STORY-V3.md`.
2. `RESTART.md`, `reviews/taste-v3-step2.md` (an earlier independent review of the v1 video).
3. The v1 video `out/darwaza-final-v1.mp4` (2:05): extract frames with ffmpeg into your own scratch folder
   (e.g. one frame per second, plus contact sheets) and LOOK at them. Check his notes against what you see: camera
   angles used, how time passing is shown, how lived-in the house is. `anim/V3/V3-TIMING.md` lists every shot.
4. Rules: `/Users/sourabh/Desktop/sourabh-anime/.claude/skills/reel-script/SKILL.md` and `RUBRIC.md` there,
   `.claude/skills/reel-direction/SKILL.md`. Craft ideas if useful: `~/Desktop/ai-filmmaker/`.

## Hard limits (do not break; flag if the story needs one broken)
Same home and cast as the approved refs (old Mummy ~60, young Mummy ~48, Beta 22); no narrator, no CTA; no
em-dashes; plain spoken Hindi; Mummy calls him "Beta", hides her hurt, never adds guilt; "Sourabh" heard at least once;
tears allowed where the emotion calls; the son never arrives (his ending; you may argue against it with reasons,
as an option, not as a rewrite).

## What to write in `reviews/director-fable-r2.md`
1. **Ratings /10** with one line each: script (story), dialogue, direction (shots/angles/staging), time passing,
   loneliness, "will it make people cry", hook (first 3 s and first 30 s).
2. **Your honest verdict** in 3 to 5 lines: will this make people cry, and if not, the one main reason.
3. **Ranked problems** (most important first), each: what, where (script line or timecode), why it hurts the cry.
   Cover his five notes explicitly.
4. **Fixes**, concrete:
   - Script: lines to change/add/cut (romanized), beats to add/remove. Keep what works.
   - Time passing: a plan for how each jump in years/days reads (what changes in the house, her body, light, season,
     props, the parcel stack), and the transition device for each jump.
   - Loneliness: the specific images and sounds that will SHOW it (not tell it).
   - The house: how it should age scene by scene (what is lived-in, what decays), and what v1 got wrong.
   - Camera: a per-scene angle plan (no two consecutive scenes on the same camera unless it is a deliberate echo),
     where to go close on her face and hold.
5. **Proposed shot list v4** for the whole reel: one row per shot (scene, time, angle/size, what we see, line,
   transition in, hold). Aim for the same length (about 2:00) unless you argue otherwise.
6. **What to keep from v1** exactly as is.

Be blunt. Agreeing by default is the failure Sourabh named. When done, reply with the file path and your ratings line.
