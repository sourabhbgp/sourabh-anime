# Brief: complete audio for reel 17 (about 17 s)

You are a worker agent. Work alone: start no other agents, never call an advisor; if stuck, report and stop.
Read `PLAN.md` here first (approved script and timing). Load the skills `reel-sound`, `sound-mix`, `sound-ambience`, `sound-sfx-comedy`,
and the Voice section of the `reel` skill. All your files go in `projects/reel17-website/audio/`.

## Voice
- Speaker BETA in `brand/voice/cast.json` (settings from there). Write `script-hi.txt` (Devanagari, English words as people say them) and
  `script-roman.txt`. The words are approved: do not change them.
  1. Arre, aap!  2. Sab poochte hain, ye videos kaise banate ho?  3. Toh maine website bana di. Kahani, awaaz, tasveerein, sab step by step.
  4. Aap bhi bana sakte ho. Link bio mein.
- Tone: a friendly young man interrupted at his desk at night, talking to one person. Line 1 lightly surprised and pleased. Line 2 he quotes
  people, a little amused. Line 3 quietly proud. Line 4 warm, encouraging. One steady tone. Never a salesman, never shouting, no whisper.
  Tone reference, same voice: `~/Desktop/sourabh-website/assets/voice-takes/final/` (greet, make). Read only, write nothing there.
- `scripts/eleven_dialogue.py`, whole script per take. At most 4 full takes and 1000 ElevenLabs credits in total; then stop and report.
  Last word gets cut off without a guard line after it (see the reel skill).
- Check each take with Whisper word by word, and measure pitch and loudness spread against the website takes. Pick one, name a runner-up.

## Film sound and room
- Film clip: Darwaza hook, the fall (final film `film r14p`; hook file `video/hook/hook-short-r1.mp4`, the thud at 1.57 s). Media is on
  Hugging Face: see `projects/reel14-darwaza/MEDIA.json` and `scripts/media.py`. Fetch ONLY the file you need, into `audio/src/`, do not
  pull the project. Save the matching picture clip as `audio/src/fall-clip.mp4`: tell me in the report which 1.5 s you used and
  whether the fall and thud are complete inside it. If it does not read in 1.5 s, say so and name the shortest length that does.
- 0-1.5 full film sound. Then it narrows smoothly to small desk speakers while soft rain on the window and a quiet room come in.
  Key tap: the film stops dead. A short beat of rain only. Soft chair turn, then "Arre, aap!".
- Quiet warm music from about line 2, instrumental, CC BY or public domain from what we already have, well under the voice; the end must join
  back to the start cleanly (it loops). No whoosh, no pops, no hum bed, no footsteps. Free sound sources only; keep `CREDITS.md`.
- He sits centre frame, close: voice dry, near, centred.

## Deliver
- `audio/reel17-audio-r1.wav` (complete mix) and the same as `.mp3`; the mix script; stems; `timing.json` (every line and sound, start and end).
- `audio/listen.html`: one page, one player for the complete audio, the script beside it in Latin letters with times. No samples, no options.
- Measure: loudness and true peak at our targets, voice clear of music and rain on a phone-band check, no clicks at joins or at the loop.
- Keep every script you write quick (about a minute); run independent takes and checks at the same time. Do not skip a check to save time.
- Do not open anything on his screen, do not commit, delete nothing you did not create.
- `audio/REPORT.md`, first 5 lines: verdict, length, take used and credits spent, fall clip answer, worst remaining weakness. No em-dashes.
  No Devanagari in the terminal.
