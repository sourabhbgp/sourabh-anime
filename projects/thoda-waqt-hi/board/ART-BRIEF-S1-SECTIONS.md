# Scene 1 by sections: one sequence image per section (Sourabh 2026-11-16)

His words: "do not ask to generate full scene 1 in one go, divide scene 1 in small parts, and create them in sections
of sequence; see the direction in the story md." So: Scene 1 is split into the script's own timed parts. Each part
gets ONE sequence image (its frames side by side, in order), made in its own Codex chat, from its own direction text.

Read first: `projects/thoda-waqt-hi/script.md` (ENGLISH VERSION, Scene 1: the direction text of each time block is
the brief for that section, use it nearly word for word), `konte.json` (camera per cut), DETAILS.md (PLACE UPDATE
block first), ART-BRIEF-S1.md (rules, approved refs). Refs: only the approved S0 frames and brand/characters/lead/.

| Section | Script block | Frames, in order (camera per cut in konte.json) | Image |
|---|---|---|---|
| P1 | 0:00 to 0:08, girl: "Mujhe ab tumhare saath nahi rehna. Bhool jao mujhe." | S1-01 (low OTS two-shot), S1-01i1a, S1-01i1b (her hand on the umbrella), S1-02a, S1-02b (OTS MCU on him) | 5 tall panels side by side, 16:9 |
| P2 | 0:08 to 0:18, close on him, lips part, "Tumne kaha tha... kabhi chhodkar nahi jaogi." | S1-03a, S1-03b (CU), S1-03i1 (his dripping hand), S1-03c, S1-03d (CU, the line), S1-03i2 (her umbrella rim from low) | 6 tall panels, 3 x 2, 1:1 |
| P3 | 0:18 to 0:24, stay on his face, her cold line off screen, he goes still | S1-04a (CU slightly high), S1-04ea, S1-04eb (ECU eyes; eb = the one small tear) | 3 tall panels, 16:9 |
| P4 | 0:24 to 0:31, wider: she turns away and leaves (face hidden), he looks after her, breath shakes, gaze drops | S1-05a, S1-05b (wide), S1-05i1 (her boot in the puddle), S1-05ra, S1-05rb (reverse over his shoulder, lane empty), S1-06a, S1-06b (medium, slightly high) | 7 tall panels, 4 + 3, 16:9 |
| P5 | 0:31 to 0:43, the breakdown: onto both knees, hands on thighs, head bowed, fingers grip the cloth, shoulders shake | S1-07a, S1-07b (low wide), S1-07i1 (knee into the puddle), S1-07h (high wide), S1-08a (MCU kneeling), S1-08i1a, S1-08i1b (hands grip), S1-08i2 (drop in the puddle), S1-08b (MCU, match frame) | 9 tall panels, 3 x 3, 1:1 |

Camera revision 2026-11-16 (Sourabh: "the camera is fixed"): every panel has its own size and angle from konte.json
`camera` (C1 to C11 and the inserts, listed in DETAILS.md). Inserts are close details (hands, boot, knee, umbrella,
puddle); draw them as their own small picture, never as a crop of a wider panel. Faces follow FACES-S1.md, its
UPDATE block first: he holds it in until the one small tear on S1-04eb.

Per section prompt: the section's script direction, then each panel described (camera size and angle from konte.json,
what changes from the panel before: pose, face, hands; size, angle, height and lens exactly as konte says), then the fixed rules (place from S0-gate/S0-street, him from
S0-lead-wet + face set, her from S0-girl-back, her face never visible, gold eye on the LEFT of the picture, no falling
rain streaks, reel 8 style, no text). Each cut has its own camera; only panels inside one cut share a setup.

Output: `projects/thoda-waqt-hi/lead-options/frames/SEQ-P1.png` ... `SEQ-P5.png` (board
`projects/thoda-waqt-hi/lead-options`, so they show in Studio's "Character options" board, row "Scene 1 sequences").
The orchestrator adds the konte panels. Draw P1 to P5 in parallel (5 jobs, max-parallel 5), each its own chat (no
resume between sections). Log every chat's session id in `work/s1/SECTIONS.md`.

STOP after the five sequence images land and report. Sourabh approves each section's sequence; only then each panel
is redrawn full size into its frame slot (resuming that section's chat so it stays consistent).
The 8 frames already in the main board (drawn from the whole-scene sheet) are on Hold and will be replaced.
