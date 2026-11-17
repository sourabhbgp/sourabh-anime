# Brief: Scene 1 +1 second before the match cut (worker "s1plus", Opus). Never call the advisor. Do not commit.

Sourabh (2026-11-17): "Scene 1 needs 1 more second before it moves to Scene 2, with a slow zoom push."
Read `anim/S1/` (the v10 builder and its report/README; find the builder that made `S1-motion-v10.mp4`),
`audio/S1/extend_cut_s1.py` (how the cut was moved 34.67 > 36.42 last time: rain kept to the new cut, the cry/music
untouched), `anim/JOIN/join_s1_s5.py` + `JOINS.md`, `LEARNINGS.md` (the match cut: push into his hair, cut at the same
framing, Scene 2 zooms out).
1. **S1 v11:** the LAST shot (his face/hair push before the match cut) lasts 1.0 s longer. Keep the push's END framing
   exactly (the match cut must still match Scene 2's first frame); make the push slower and smooth so it fills the extra
   second (no hold, no speed jump). Everything before that shot unchanged. Audio: extend the same way as
   `extend_cut_s1.py` did (rain at full level to the new cut 37.42, its thinning tail after; voices, cry, breath
   untouched in time; the scratch music only for the scene file). Output `S1-motion-v11.mp4` (+30fps), a no-licensed-music
   stem set for the join, `REPORT-v11.md`.
2. **Re-join:** `join_s1_s5.py` with S1 v11 (every later time +1.0 s), new `thoda-waqt-S1-S5.mp4` (+30fps) and also a
   `thoda-waqt-S1-S4.mp4` (+30fps) for Edits; update `JOINS.md` and `watch.html`; QA the S1 > S2 match cut frame by frame
   and its sound.
Report in 4 lines (new cut time, new lengths). One render at a time.
