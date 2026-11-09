# Brief: Scene 1 light, version 3 (creator scored v2 5/10)

Work in /Users/sourabh/Desktop/sourabh-anime. P = projects/everyday-ai-totli-zabaan-hi. Write only under `P/build/s1-light-v3/`, `P/render/s1-light/`, `P/audio-s1-light/` (new files only, L3 names) and `P/board/chatgpt/s1-light/v3/`. Never edit existing files; never git commit. Load `.claude/skills/reel-expression/SKILL.md` and `.claude/skills/reel-art/SKILL.md` first.

## What exists
- v2: `P/render/s1-light/S1L-v2.mp4` (watch it; contact `S1L-v2-contact.png`), its builder `P/build/s1-light/make_s1l2.py` (+ crane2.py, prep_v2.py, reg.py, headreg.py) and shot table `S1L-v2-shots.json`. Reuse the crane, the master M1/M2 lip flap, his close C1/C2, the insert (K-10 set), the plates and the code wherever sound.
- Plan: `P/board/s1-light/DIRECTOR-ANGLES.md` (angles and shot order stay).
- Frames: `P/board/chatgpt/s1-light/` (S-G0, S-G1, S-G2, S-G3, S-H1, S-H2, L-D1, ib/ grids, pat/ layers), `P/board/chatgpt/s1-light/v2/` (outM, walk, pat-*).
- Audio builder: `P/audio-s1-light/build_cues_L2.py` (+ mix_s1test.py, timing_L2.py). Run as documented in its header.
- The proven smooth empty-bed pat from the lab: `lab/gif-test/REPORT.md` Test C, `lab/gif-test/C-gifmotion.mp4`, `C-frames/`, `C-mask.png`, `src/c_comp.py`, `render_c.py`, plate `lab/gif-test/K-12p1.png` (the old Scene 1 close of her hand patting the empty bed beside her).

## The creator's notes on v2 (all must be fixed)
1. HEAD MOVEMENT IS NOT SMOOTH: in the eye lift, hope drain and eyes opening, her head jumps between drawings ("like a bulb blinking on and off in different positions"). Fix: her HEAD IS LOCKED in every shot. Use ONE base drawing per shot for head, hair, body; change ONLY eyes, eyelids, brows and mouth, by pasting a small feathered region (eyes+brows, mouth) from each expression drawing, registered on the facial features (eye corners, nose, bindi) so the features sit exactly on the base face. Between expression states use gentle dissolves of these small regions (6 to 10 frames), never a whole-head swap. Hair, head outline and body never change inside a shot.
2. BLINKS: add natural blinks (half, closed, half: 1, 2, 1 frames) on her held faces: at least one in the eyes-down hold, one before she lifts her eyes, one in the long hurt hold after the flinch. The flinch itself is the hard blink. Draw blink states as in-place Codex edits of the base drawing (eyes half closed, eyes closed; change ONLY the eyelids), via `python3 scripts/codex_image.py --jobs <json> --max-parallel 4` (budget open, quality first; stop if used_percent reaches 98).
3. HANDS LOOK OFF: hand movement is not important in this scene; keep hands steady and clean. In shot G keep the pat but simple and stable: use only the 2 or 3 cleanest pat layers (rest, small lift, contact), small lift, no boil, contacts on the pat sounds; if any layer shows a broken or shifting hand, drop it.
4. HIS WALK-OUT: no walk animation needed. One or two drawings only (e.g. him by the bed turning to go, then him at the door / gone), with a dissolve; the door sound stays.
5. TIME FOR HER FEELINGS: add pauses so every expression lands (the creator: "give time to show the feelings", "add few pauses"). Re-time the AUDIO first as `build_cues_L3.py` -> `mix-S1-L3.wav` + `timing-L3.json` (copy L2's builder; change only gaps; same takes, same sounds, same mixer):
   - after his first line: her eyes-down hold about 2.2 s (with a blink) before the eye lift; the lift itself about 0.9 s; about 0.4 s of the tiny hope before her first "Be..";
   - his cut-in after her second "bai" stays as in L2;
   - after "...aa raha!": the flinch, then her hurt held about 2.0 s (with a blink) before "Kuch chahiye toh...";
   - after he is gone: the ending pat shot (point 6) about 3.5 to 4 s; the music enters softly as he goes, as in L2.
   Scene length target about 26 to 28 s.
6. END THE SCENE WITH THE PATTING, AS BEFORE: the last shot is the close of her hand patting the empty bed beside her (the old Scene 1 ending; the lab Test C GIF-method pat on K-12p1 is the smooth version the creator liked). Reuse Test C's drawings and compositing (smooth, room rock still). Check the plate at full size against the new Scene 1: her sleeve/nightdress (short sleeve, lavender with white flowers), the button in her hand or on the bed as continuity needs (after the insert she holds the button: if the Test C hand has no button, either show the button resting on the bed beside her hand or redraw the plate as a Codex in-place edit adding it; your call, keep it consistent), and the light. Pat sounds land on its contacts. End: hold briefly after the last pat, fade/dissolve out (Scene 4 follows).
7. PROPER POSES and expressions: check every face at phone size against the reel-expression skill (eyes down = ashamed, tiny hope, hope draining, flinch, hurt). Fix any expression that reads wrong with an in-place Codex edit.

## Keep
The crane (seam fixed in v2), his lines and lip flap, the hard cut on "RA-", the insert framing, the shot order and angles.

## Checks (yourself, before reporting)
Frame by frame at full size around every expression change and blink: the head outline and hair must not move at all inside a shot (measure: diff outside the eye/mouth masks = 0 within each shot except camera moves); no ghosts; mouth strips; the pat hand at full size in every drawing used; flash scan; joins. Contact sheet every 0.25 s.

## Deliver
`P/render/s1-light/S1L-v3.mp4` (audio mix-S1-L3.wav), contact sheet, and a short report: shot table (start, end, drawings, move), the new pauses, blinks added, what was reused, checks, anything weak.
