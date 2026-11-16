# Director brief: Thoda Waqt Scene 2 (next morning with Mother), story to sequences

You are the director (worker agent). Never call the advisor; if stuck, report and stop. Do not commit. Plan and write
files only; you do NOT generate images (an art agent draws from your plan).

## The process (the one that worked on Scene 1; `projects/thoda-waqt-hi/LEARNINGS.md`, read it all)

1. **Story first.** Scene 2 in `projects/thoda-waqt-hi/script.md` (Hindi and English, about 0:43 to 1:07, 24 s;
   Sourabh's final script). Fine-tune the story beats only if needed (say what and why; his lines stay word for word;
   any change to a line is a proposal for him, not a change).
2. **Split it into small parts** (the script's timed blocks, or finer): `board/S2-PLAN.md` in plain lines.
3. **Characters and places he must approve FIRST** (hard rule, Studio gate): list every character and place Scene 2
   uses that is not yet an approved ref (Mother: her look for THIS film; his bedroom in morning light; him in the
   morning: damp clothes, hair). Write the ref slots into the existing refs cut `S0-REF` of
   `projects/thoda-waqt-hi/board/konte.json` with `"scenes": ["S2"]` (format: `studio/CONTRACT.md`, "Characters and
   places"); each with a full note for the art agent. Existing refs to reuse: `brand/characters/` (Mummy sheets:
   `mummy-saree-sheet.png`, `mummy-young-sheet.png`, `mummy-beta-sheet.png`; the home: `home-location-sheet.png`),
   `brand/characters/lead/` (phase 2 only). Mother must look the right age for a son of about 20 to 22 and be a clear
   adult (memory: adult characters in art); same style as Scene 1 (reel 8 style, rich illustrated anime, natural
   colours, one style for characters and places).
4. **Sections and sequences:** the konte for Scene 2 (cuts `S2-..`, panels with `img: frames/S2-xx.png`) in
   `board/konte.json` appended after Scene 1 (do not touch Scene 1 cuts or refs other than adding S2 refs), plus
   `board/S2-SECTIONS.md`: Scene 2 split into its blocks, ONE sequence image per block (4 to 9 panels), each with the
   panel list the art agent draws as one sequence sheet. Sourabh approves the sequences, then full-size frames are
   made from the cells.
5. Update `board/DETAILS.md` with a Scene 2 section (floor plan of the bedroom, where the bed, door and window are,
   the line, light: cool soft morning, wardrobe continuity from Scene 1: same clothes still damp).

## Lessons from Scene 1's animation step (Sourabh, 2026-11-16): plan for them NOW

- **Fewer, longer shots.** His first cut of Scene 1 (23 shots in 37 s, some under 1 s) "pained the eye". Aim for
  shots of 3 s or more; about 5 to 8 shots for 24 s. A steady camera makes more feeling than many angles.
- **Inserts only when they carry an action** (a close-up that only moves our eye adds nothing).
- **Stillness in shock and grief:** the body barely moves; eyes and small things carry it. No startled jolts.
- **Smooth joins:** plan where dissolves go; avoid pose changes that need a dissolve on a moving body.
- **The match cut from Scene 1:** the last frame of Scene 1 is his bowed head (`DETAILS.md`, "The LAST frame";
  version A's final frame is `board/frames/S1-08c.png` with the heavier face edit `s1-recut/frames/S1-08c2.png`).
  Scene 2's first frame copies head position, size and angle.
- Keep him strong (memory: the lead is strong, never weak; he holds it in), Mother never adds guilt (memory), her
  emotion real, no filler.
- Read the `reel-direction` skill (load it) and `docs/research/aiden-guo-ai-anime-2026-11-16.md`.

## Report

Under 12 lines: story changes proposed (if any), the refs to approve (names), the shot count and section count,
the files written. Then stop. The orchestrator shows Sourabh the plan before any drawing.
