# Build r13: his r12 notes + every drawing and sound fix since r12, then STOP

Worker agent: never call the advisor. Time box 3 h. 16 GB Mac: render ONE scene at a time. New names only:
`video/r13/build_r13.py` (from `video/r12/build_r12.py`), `video/r13/darwaza-r13.mp4`; sound from `sound/r13/` (the
sound agent's mix_r13.py and processed voice stems); never overwrite r12.
Read: `video/r12/CHECK.md` (what is still open), `reviews/blind-r12/judge1.md`, `judge2.md`, `sound/r13/CHECK.md`,
`sound/r13/PERSPECTIVE.md`, `sound/r13/NEW-TAKES.md` (if any line length changed), the art replies/sheets
`board/reviews/r13-art.png` (ART-R13-BRIEF.md items) and `board/reviews/r13-art-b.png` (ART-R13B-BRIEF.md), all
drawings in `video/r13/art/`. Rules: `BUILD-R12-BRIEF.md` (all still hold).

## Sourabh's r12 notes (2026-12-08), all must be in
1. **Restore the flight**: people must know he went ABROAD, not to another city. Bring back scene 4's plane and the
   snowy foreign airport (r10 had them: `video/r10/build_r10.py`, S4-01-plane, S4-01b-jet / sky, S4-02a-c), about 4 to 6 s:
   the plane in the sky, then him at the snowy airport saying "Mummy! Pahunch gaya!" DIRECT (as r10, lip flap), then
   her relief on the chair with "Aur haan, khaana bhi kha liya!" as phone voice (as r11/r12). Keep it alive (snow
   falling at the airport, the plane moving). If length must come back, trim other set-up, never an emotional hold.
2. **Beta 30 exhausted** in scene 5: use art13b's new S5 frames (every frame of him).
3. **The S9 corridor walk** was "completely off" (a cut-out with a halo, floating): use art13b's walk cycle drawn on the
   corridor plate (S9-01w1..w8 on twos, then the stop drawings). No cut-outs, no scaling of a person.
4. **Sound perspective** (voices far when he walks away to the cab, from inside the hall on the porch, the lane, etc.):
   use sound13's processed stems and mix; new ElevenLabs takes are in (re-time lip flap to any new take).
5. Every art13 drawing (sob face in the pallu wipe, eyes down the lane, head lift from the floor, her mouths on
   "School ki chhutti", the two-shot arm, the cab wave, the trolley tug, the boys' in-betweens, grey streaks, the
   switch): put each in where qa-visual asked.
6. The blind r12 judges' notes: fix what is code; list what needs art.
Goal (his words): every QA at 7.5 or more. After you, independent QA and blind judges run again.

## Check (yours), as r12's CHECK.md
Optical-flow still stretches, every transition and new swap frame by frame at 2x, edges of every pasted region (no
halo), lip flap at phone size on every moved/new line, Whisper, -14 LUFS / -1 dBTP. `video/r13/CHECK.md` with the
item table (done / how / not done why). Copy to `~/Desktop/darwaza-r13.mp4`. Reply: path, length, counts, what he
should look at. STOP.

## Sourabh's rule for hard motion (2026-12-08)
"If a motion is hard to create, think of a different angle: change the staging instead of forcing the move." The S9
walk may come as a STANDING re-stage (art13b's reply says which). Same everywhere: if a move still reads off after
your one try, choose a cut, an angle or a still-and-alive staging (face change, light, snow) over a bad move.
