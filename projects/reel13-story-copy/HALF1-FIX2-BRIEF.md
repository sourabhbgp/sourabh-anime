# First half fix round 2 (worker brief)

You are a worker agent. Never call the advisor; if stuck, write it and stop. No em-dashes.
Work from `/Users/sourabh/Desktop/sourabh-anime-reel13`. Read `qa/HALF1-V2-VISUAL.md`, `qa/HALF1-V2-TECH.md`, the
round-1 reports `qa/HALF1-FIX1-*.md`, `HANDOFF.md` (keep what worked; change only the listed items).
Images: Codex is OFF (rate-limited). If you need a new image, put a job json into `imgqueue/` named
`p1-fix2-<id>.json` (codex_image.py job format) and wait for its `.done` (a Chrome agent makes it).

Fix, in this order:
1. VISUAL #1: the 380 px hand jump at 74.70-74.73 (S3-06): add in-between reach drawings so the hand travels
   smoothly from the hip to the chest (about 0.3 to 0.4 s more of travel; a searching hand).
2. VISUAL #2 (a regression from round 1): the near fan in S2-04 reads as a big dark slab turning in the wrong plane.
   Make it read like the other fans (a fast soft blur disc in the fan's own plane) or, if that cannot look right,
   put it back to still as in v1 (still is better than wrong).
3. VISUAL #3: hold the end of the touch: his closed eyes and quiet smile under her hand need about 1.0 to 1.5 s
   before the dissolve (take the time from the doorway shot's hold or extend the scene by that much; tell the sound
   side: the music bed and room tone must cover it, no drop).
4. VISUAL #4: the two syllables that read closed ("-hi", "-ein"): use the open shape.
5. TECH #6: the placeholder music's two rests in Scene 3 (68.0-68.5 and 75.5-76.05) sound like the music stops: bridge
   each with a held note or shift the music read so no rest sits there (rebuild `media/half1/HALF1-mix.wav` via
   `sound/half1/build_half1.py`; keep every voice and SFX time; adjust for item 3's longer hold).
6. Every other minor item in both v2 reports you can fix without new images. NOT VISUAL #6 (Scene 2's window shot is
   approved; leave it).
Render Scene 3 v3, Scene 2 v5 (only if item 2 changed it), and `media/half1/HALF1-v3.mp4`; check each fix frame by
frame. Report `qa/HALF1-FIX2.md`. If Sourabh's notes arrive in `qa/HALF1-V2-SOURABH.md` while you work, include them.
Reply with one line: the path and anything not fixed.
