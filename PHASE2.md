# Lead phase 2 (branch character/lead-phase2, 2026-10-27): DONE, klein-v3 step 2500 approved and merged

Why now: the YouTube intro needs one locked face across every shot; Sourabh (2026-10-27): klein-v1 "looks little
younger". The intro (branch youtube/01-intro, folder ~/Desktop/sourabh-anime-youtube) is paused until this is done.

## Plan (from docs/STATE.md "Phases", Sourabh's pick of the master)
1. Show Sourabh `brand/characters/lead/master-face-phase2.png` again; he confirms it as THE face (or picks a change).
   Caveats to raise: it reads about 18, so push the jaw slightly older; the fringe strand must never cover the gold eye.
   Locked look: right eye honey gold #EAA81A (picture-left), left eye brown, messy black hair, navy ringer tee with
   mustard collar and cuffs, black shorts, white flip-flops; no glow.
2. Redraw the 36-image face set from it in ChatGPT (11 angles, about 24 expressions, ringer tee; 2x2 grids, about
   10 images), check each image at full size (eyes, teeth, same face, no stickers), Sourabh approves the set.
3. Train klein-v3 on Modal (~$1; setup in ~/Desktop/personal-brand; version folder, never overwrite v1/v2).
4. Test klein-v3 vs klein-v1 on the same prompts and on the intro's face shot S1-02h; Sourabh picks.
5. Back up v3 to HF, merge this branch to main, then the intro redraws its face shots with v3.

## Tools and rules carried from 2026-10-27
- ChatGPT: storyboard, references, design, and fallback only; the local model draws film frames.
- Two Macs: this one (M5, 16 GB) and the M2 Pro worker (sourabhkumar@192.168.1.12, ~/Desktop/sourabh-anime-worker).
- Show every image live on an HTML page as it lands; keep Chrome light (thumbnails); one heavy job at a time.

## Outcome (2026-10-27)
- Master confirmed as is (a "cleaned-up" G0 was rejected: use the confirmed master unchanged).
- 39 faces (v1's 36 slots + 3 talking/determined), 11 ChatGPT images, all checked at full size; Sourabh approved the set.
- klein-v3 from scratch on Modal; v3-2500 picked over klein-v1 (likeness, age 19-20, gold eye at full body).
- Laugh prompts need "both eyes open with visible irises". HF backup waits for a write token.
