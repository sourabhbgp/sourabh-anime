# Brief: Scenes 6+7 v4: Sourabh's round on v3 (worker "build67b", same builder). Never call the advisor. Do not commit.
His notes on `S6S7-v3.mp4`: `anim/S6-S7/NOTES-SOURABH-v2.md` item 27 a-d. Do all of them in ONE round:
a. S6-02 (feet at the door, flip-flop off): now held ~2 s for an instant action: cut it to about 0.75 s.
b. S6-01 walk + gate: END the shot as he reaches the gate and the gate is only a LITTLE open (around the 2 s point of
   the walk clip), then cut to S6-02. Do not show the gate fully open.
c. = b: the full-gate-open stretch (~1 s) is gone.
   Together the scene gets ~2-2.5 s shorter, all inside 0-4 s.
d. S6-04 (hall, his smile after Mother's reply "Yahan hoon, pehle haath dho le", ~7.3-8.4 s): his smile reads EVIL (sly
   half-smirk, narrowed eyes, side glance). Make a warm, open, boyish smile, soft open eyes looking toward her voice:
   a Codex in-place edit of the face crop, FEATURES ONLY (eyes, brows, mouth), head/hair/jacket pixel-identical
   (memories head-locked-features-only, tension-faces-smooth-transitions, eyes-open-laughing). 2 tries max; pick the
   warmest that still looks like him; keep the blink-cut swap as before.
AUDIO (rule: audio first): the approved `audio/S6-S7/S6S7-v5-E1.wav` must lose the same 2-2.5 s inside 0-4 s. Re-cut
it with `mix_s67.py` (END_V=E1): move the S6-02 cues (flip-flop, threshold) to the new times, keep the gate latch on
the new gate frame, and make the music fit with ONE clean splice inside the walk/threshold section (bar-aligned,
chroma-matched, crossfade; no fade, no hard cut mid-phrase); everything after the hall line start identical in sound
to E1 (null test, only shifted). Write `S6S7-v6-E1short.wav` + `timing-v6.json` and a listening page
`audio/S6-S7/listen-v6.html` (:8772, one box, v6 on top, E1 under). Then render the picture on it:
`S6S7-v4.mp4` + `-30fps` + `S5S6-join-v4.mp4`, scripted QA, `REPORT-v4.md`, watch.html. Report in 2 lines.
Then STOP (no full film yet: the orchestrator starts QA + visual test on v4, and Scenes 1-5 are being fixed in parallel).
Use the RENDER LOCK (anim/RENDER.lock). No Modal.
