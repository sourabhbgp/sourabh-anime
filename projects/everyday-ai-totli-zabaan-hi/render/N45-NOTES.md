# Scenes 4 and 5 build notes (make_hf_n45.py, video-n45/)

Build: `build/make_hf_n45.py [--s5-only] [--wav path]`, states `build/make_n45_states.py`. Shot log `build/n45-shots.json`.
Time base: t = film - 49.90. Scene 4 t 0.00 to 47.20, Scene 5 t 47.20 to 61.10 (plan time + 47.20). Same zero as `audio-s4-s5/` (film 49.90 to 111.00, Scene 5 at 97.10).
Scene 1 and 2 scripts and folders are untouched. The method is copied, not imported.

## Decisions (mine, within the plan)
- All joins are centred on the cut time, as C17. N4-11 to N4-12's 1.0 s dissolve runs 44.20 to 45.20, so the smile is at full strength 41.83 to 44.20.
- Frame 0 starts at the 0.95 black of C17's last dip and rises 12 frames. N4-01 starts at the plan's 1.00, not C17's 1.03: the 3 % difference falls under the dark.
- 0.8 s dip out of Scene 4: 46.40 to 47.20 to full black. The hall rises in 9 frames inside N5-01 (the plan names no rise).
- N5-04 to N5-05: dip 14 frames to 40 % as planned; the crossfade under it is 6 frames at the low point, because 14 showed two of him.
- N5-05 beam: nine whole plates stepped on twos (8.22 on), a one-sided lit edge rising from the floor to the bag. A moving wedge left a dark band behind it on the floor.
- N5-07 lettering is baked on the plate (one image, one transform). Start crop 80,69,825 for exact 9:16 (art map 80,70,826 runs off the plate by 2 px).
- N4-01: lamp pool rises last through a local night copy with the pool dimmed 34 %, full night fades in 3.60 to 4.90. Warm tint peaks 2.2, dusk 3.4, opacity-only overlays. Blink at 4.60 (3, 3, 3 frames) uses head-only soft patches from the G and H night plates.
- N4-04 pose changes are 3 frame fades that land on the click frames (9.10, 9.85); releases 9.50, 10.60.
- N4-11 zoom passes through every plan point on a monotone curve, set per frame. Anchor (0.436, 0.51) measured from N4-C-windows. C-B to C-C crossfade is 6 frames, not 10: their heads differ and 10 showed two faces.
- N4-06 anchor x 0.55 keeps charger and plug in frame. Anchors for shots the plan leaves open: N4-01 (0.25, 0.35), N4-03 (0.5, 0.3), N4-04 (0.75, 0.68), feet (0.5, 0.55), N4-12 (0.3, 0.45).
- Tear tiers sit above the sheet A mouths, so patches without the tear cannot wipe it.

## Plan numbers not honoured
- N5-05 push 1.03 (plan 1.05). N5-07 1.04 (plan 1.03). N5-08 1.066 (plan 1.05). All from the art map's reset crops.
- Art facts, Sourabh's call: N5-02 and N5-08 figure 40 and 38 % tall (plan 47), head 5.9 to 6.4 % (plan 6.7 to 7.1); N5-03 door 49 % of height (plan 43); N5-07 sticker 46 % from top (plan 40 to 45). N4-05's eyes stay on the glass line, not past the rail (no R6).
- N5-03: he still fades over 4.00 to 4.33 once his head has left: the plan's named risk. Fix, if he objects, is its section 6 fallback (redraw with less of him).

## Lip flap
Sets: N4-10 from `video-lip/mouths/N4-10-M-call`, N4-11 from N4-11-C-E (on C-E-dry), C-F, C-G. Syllable spans come from the takes' loudness; cry 1 has six bursts in the take, not five, so six shapes (aa x4, ee x2). 'blink' patch at 28.50.
A new set needs: state PNGs + `box.json` in up px in `video-lip/mouths/<set>/`, `states/<take>.json` {"names": [...]}, one MOUTH_LINES row.

## Lint
One warning: composition_file_too_large (the per-frame peak zoom). Harmless.

## D1 (2026-11-05)
`render/n45-pic.mp4` (high, 1833 frames, 61.10 s, with mix-S4S5v1). `render/s1-s5-D1.mp4` = first 1497 frames of s1-test-C17.mp4 + n45-pic, 3330 frames, 111.00 s, audio audio-s4-s5/join-check-S4S5v1.wav (one continuous file, no splice in the AAC). Video re-encoded once, crf 14. `render/n45-s5-draft.mp4` is Scene 5 cut from n45-pic.
Join checked frame by frame, 1484 to 1515: dip down and up is symmetric (mean 7.6, 5.4, 7.6 around frame 1497), no jump. Water in the glass goes under the dip: frame 1497 is C17's plate before and N4-01-day after.
Mouth strips every 2nd frame on N4-10, N4-11 C-E, C-F, C-G: shapes land on the takes' bursts, tear stays through every sheet A patch, no ghost at patch edges.
Level: Scenes 1 and 2 here are the pre-final mix, -17.1 LUFS, not C17's -15.0. Scene 4 and 5 part -20.2, whole -18.2. The balance across the join is right; the whole-film gain pass is still to come.
Feet: v3 plates (head on the pillow). Scene 4's "no torso, head" in the plan is superseded by the redraw.

## D2 (2026-11-05)
`render/s1-s5-D2.mp4`, audio mix-film-D2-final.wav (film 0 to 111; n45-pic carries its slice from 49.90). Plate fixes in `build/make_n45_fix.py` -> `build/n45-fix/` (copies; make_hf_n45 reads them first).
- M1: C-C, F, G, H, I warped once onto C-E-dry (bindi, nose, earring, ear; head outline pinned) with a small colour match; mouth sets F, G take the same warp. Bindi, earring, nose no longer double. Brows are drawn differently, so G to H is 8 frames and H to I 10 (was 20). C-B cannot register (head turned): 3 frames at the low point of a 10 frame dip to 30 %.
- M2: hand change 3 frames. M4: inside of the rim repainted, pocket a tablet's size. M5: pocket empty. M8: N4-04 hall dark with wedge, room floor back to room colour; N4-12 hall a step darker.
- M6: 136 rows of floor added through the floor plane (a faint kink in tile lines at the seam, low in the caption zone); crops 0,130,864 to 25,200,815; bag lifted 22 %; handle at 77 %.
- M3: new N5-03b, start crop 0,0,864. The camera takes all of him out except his front shoe: sneaker tip is at image x 283, the agreed 4.40 crop starts at 237. That shoe and its glow clear with an 8 frame fade 4.02 to 4.29 at the frame edge. Removing it fully needs him 50 px further left or the door at 44 %.
- m6 N4-03 saturation down 24 %. m14 N4-10 has 'open' at each burst's peak.
- Left: M7 tray in FEET (approved redraw, his call), M9 sound (sound agent), m1 m2 dissolves as planned, m5, m7, m8, m9, m10, m12, m13.

## D3 (2026-11-05)
`render/s1-s5-D3.mp4`, same audio. C-B to C-C: no dip. Registration cannot work (her face is drawn turned inside the same outline), so nine whole plates (`make_n45_fix.py morph`, 14 landmarks, head region only), on twos, 22.60 to 23.20 (18 frames, full brightness): features travel while the plates fade, one face at every step; the hand fades out. Tear lines of F, G, H, I pinned to C-E's by a row by row ridge in the same warp.

## D4 (2026-11-05)
`render/s1-s5-D4.mp4`, Scene 4 v5 (17 shots, 46.40 s), Scene 5 at film 96.30, audio mix-film-D4-final.wav. Time base t = film - 49.90, total 60.30.
- N4-14 is O-press1, not O-night and not H-door: the same frame, but her hand has been a fist since the press. Push 1.08 toward the door. N4-15-door's hall darkened to match (n45-fix).
- N4-16: PEAK-tablet, PEAK-dry, set N4-PEAK only; mouth spans in PEAK_MOUTH from the takes; squeeze at film 83.40 to 83.85 on the last bai.
- N4-08: H-start to H-rail is 3 frames, not the plan's 8: the head moves about 200 px with a new outline, so no registration or travel, and 8 frames showed a pale double head.
