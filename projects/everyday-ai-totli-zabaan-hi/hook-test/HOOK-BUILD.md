# Reel eight hook (Scene 1): full build while Sourabh is out (started 2026-11-02 evening)

Sourabh: finish the hook end to end (frames, audio with background sound, animation, render); a reviewer checks the
audio since he is not here to approve it; he reviews the finished hook when back and may interrupt for updates.
Source of truth for picture and timing: `board/konte.json` (e-konte) and `board/cuts.json`. Faces: `board/reviews/expressions-s1.md`.

## Phases (each with its gate; every judging agent runs on Opus)

1. **Board final**: check r5 of the chained hand sequence; fix; all cuts pass. (gate: independent checker READY)
2. **Voice**: MUMMY "Be...ta..." x2 (slurred, weak, effortful, voiced, off screen, far then closer), BETA "Haath kyun
   pakad rahi ho? Bell hai na, bell bajao!" (impatient, careless, loud, NOT angry), BETA soft chuckle at his phone.
   Cast `brand/voice/cast.json`. (gate: Opus voice judge: words heard, emotion right, edges clean)
3. **Sound**: research (Bengaluru residential evening, sick room at home), free SFX (Commons, Kenney, freesound CC0,
   synthesized), the outside-to-inside dive (muffle at the glass), fan, rail and cord, button click, skin slide.
   No music in the hook. Mix per `sound-mix` / `sound-ambience` skills. (gate: Opus sound reviewer + loudness numbers)
4. **Final art**: colour, 9:16, chained method (each frame from the previous approved one; edits for same framing),
   `reel-art` skill; aerial plate tall + depth layers; house front = the aerial's centre house exactly; room frames;
   hand keys; Beta 4 mouths for his line; Mummy face set (S1-08a, S1-08, S1-09). (gate: Opus frame checker incl.
   continuity + expressions + hands at full size)
5. **Animation**: camera descent with parallax and the dive through the glass (one transform, eased, no stop until
   S1-03); hand catch, pull (slight slow motion, keys + in-betweens, on twos), button; lip flap; blinks. No video models,
   no camera shake. (gate: reel-qa)
6. **Render + QA**: 1080x1920, 30 fps, -14 to -15 LUFS; reel-qa frame-by-frame; taste review vs the part 1 pace
   benchmark; fix loop until it passes. Output `hook-test/render/hook-v1.mp4`.

Live page: `hook-test/live.html` (STATUS line updated at every step).
