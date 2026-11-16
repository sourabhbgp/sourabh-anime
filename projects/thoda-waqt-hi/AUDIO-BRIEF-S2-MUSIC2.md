# Brief: Scene 2 music, round 2 (Sourabh's notes 2026-11-17)

Worker. Never call the advisor. Do not commit. Load `reel-sound`, `sound-mix`. Base: approved Scene 2 audio
(`audio/S2/mix_s2.py`, `stems-A`, `timing.json`); voices and room sound unchanged.

## His notes
1. Scene 1's music ring-out runs too long into the morning. The morning should have NO music: the Scene 1 track ends
   at the cut with at most about 1 s of tail after it (a quick, smooth fade, no click), then only drizzle and room.
2. He does not like M1, M2, M3 (Trio, Bittersweet, Helena's Lament). Use the SAME song as Scene 1 (the Snehithane
   reprise) but a DIFFERENT part of it, not the main part Scene 1 used.
   - The file `audio/S1/music-06-ref-snehithane-PRIVATE.wav` is 41.67 s; Scene 1 used 0 to 28.68 s
     (`audio/S1/music-plans/06-ref-snehithane-PRIVATE.json`). Look at 28.68 to 41.67 (and any quieter passage
     inside 0 to 28.68 that is NOT the main melody heard in Scene 1): is it usable music (no voices, no reel sounds)?
     Listen-proxy by analysis (spectrum, onsets, voice detection) and report what is there.
   - Place it so it enters softly on his head lift (his_turn 8.36) at the earliest, stays low under her and the
     silence, a small swell on head_to_shoulder (24.46), under his catches with the same ducking as Scene 1, and is
     still playing at the end (30.76). If the unused part is too short, loop or extend it only if the seam is
     inaudible; otherwise propose where it fits best and say what is missing.
   - If NO usable other part exists in this file, stop and report: the orchestrator will ask Sourabh for the full
     track. Do not download anything.
3. Output `audio/S2/S2-FINAL-R2.wav/.mp3` (+ a no-music-after-the-cut version `S2-FINAL-R2-nomusic.wav`), on
   `audio/S2/listen.html`. Same gates as before. Report in 3 lines, stop.
