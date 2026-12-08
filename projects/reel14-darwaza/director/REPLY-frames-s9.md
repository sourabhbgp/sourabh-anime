# Scene 9 frames: reply (FRAMES-S9-BRIEF.md)

- Beats: `projects/reel14-darwaza/director/BEATS-scene9.md`
- Sheet: `projects/reel14-darwaza/board/reviews/s9-frames.png` (all 14 in story order, labelled)
- Drawing count: **14** scene frames (the plan's heading says 13, but its table lists these 14 ids), plus the S0-beta45 ref redo.

## What is drawn

All in Studio as `needs_approval` (board `projects/reel14-darwaza/board`). Each got one full-size look.

| Id | What | Look |
|---|---|---|
| S0-beta45 v2 | Ref redo, done first: a bit more grey at the temples and slightly deeper lines, nothing else changed (resumed its own chat, edit_last) | pass |
| S9-01a | Corridor by day, snow at the window (picture left). Beta 45 walks toward us, medium shot: smartphone at his LEFT ear (picture right), laptop under his RIGHT arm, gold eye on picture left, mustard collar and cuffs. Busy, easy face, mouth closed | pass |
| S9-01b, 01c, 01d | Walk cycle as in-place edits of 01a (passing, right contact, passing). Background drift under 2 % of pixels | pass |
| S9-02a | Mummy 68 MCU in the old hall, warm light: bump, white hair in a loose bun, keypad mobile, brightest open-eyed smile, mouth open. Front door shut with the tiny dusty school shoes beside it, soft at picture left | pass (see problems) |
| S9-02b | 02a with a closed wide smile (lip-flap pair). v2 is the one fix | weak (see problems) |
| S9-03a | Shot 1 setup one step closer, a slowing step, smile fading | pass |
| S9-03b | Last slowing step, smile gone, eyes starting to drift | pass |
| S9-03c | Stopped, brows up, eyes in the middle distance, phone still at his ear, laptop still under his arm | pass |
| S9-04a | Close-up, face about 45-50 % of the width, phone at his LEFT ear (picture right), corridor soft behind. Stunned, mouth closed. The marks under his eyes are thin warm-brown, not black (checked at 3x) | pass |
| S9-04b | 04a mouth small open ("...Mummy?") | pass |
| S9-04c | Brows up and drawn together, lips parted, eyes lightly glassy, no tear | pass |
| S9-04d | 04c eyes a little more filled (no tear line), mouth closed | pass |
| S9-05 | Colleague 45 at picture right in profile, hand on the open glass door. Beta 45 standing still at picture left of centre, phone at his ear, laptop under his arm, blank face. Snow at the window behind him. True scale, floor about 15 % | pass |

## What is NOT drawn, and why

- **The four open-mouth versions of 01a to d** (lip flap on "Mummy, two minute hain bas"): the plan lists them as code (a mouth paste), not drawings. No open-mouth source drawing for the walk was made. If the build needs one, it is a small extra mouth sheet.
- **Snow falling, pushes, dissolves, features dissolves in shot 4:** these are code in the plan, not drawings.
- **No review agents and no build,** as the brief says.

## Problems

1. **The approvals could not be recorded in my session.** The safety check blocked two actions: posting the four ref approvals to Studio in Sourabh's name (S0-beta45 v2, S0-colleague45, S0-office-day, S0-mummy68-bump), and writing the "approved by Sourabh in chat, recorded by orchestrator" notes into `konte.json`. Sourabh then approved all refs in Studio himself (refs now 36 of 36, no scene held back). **The `konte.json` notes were never written.** The orchestrator can add them if they are still wanted.
2. **Scene 9 had no cuts in `konte.json`,** so Studio was not holding it back for its refs at all. I added only the cuts S9-01 to S9-05 (one panel per id above), after the last S8 cut. I re-read the file right before writing, wrote tmp + rename, and kept every other entry.
3. **S9-02b also narrows her eyes a little** (lower lids pushed up by the smile). Both tries did it, and the one fix is used. **The build should take only the mouth region from 02b over 02a,** or her eyes will flicker in the lip flap.
4. **S9-02a turns the other way:** she faces three-quarter toward picture RIGHT, not left as the plan says. It still holds together: keypad phone at her RIGHT ear (picture left, near side), bump on her LEFT forehead (picture right of her forehead), face about 35-40 % of the width, eyes about 33 % from the top, shoes by the shut door at picture left. Kept as is.
5. **The plan's left and right for shot 4 contradict each other:** when he faces three-quarter picture left, his LEFT ear is the NEAR side, not the far side. The frames follow the picture positions the plan wants (gold eye picture left, phone picture right, as in S5-03a). In 04a to d his eyes look a little toward picture right, not picture left.
6. **Drift between the walk drawings:** 01b to d change 5 to 10 % of pixels (body and legs) and less than 2 % at the left edge (window). The face shifts slightly between drawings, which is normal for whole-drawing walks. It should be checked in motion at build.

## Calls for Sourabh

- Approve or reject the 14 S9 frames in Studio (all `needs_approval`; S9-02b is at v2).
- S9-02a facing picture right instead of left: keep (my call) or redraw.
- S9-02b: fine with only its mouth used for the lip flap, or wants a redraw.
- **S0-beta45-coat (scene 10)** was made from beta45 v1, before the grey fix. Whether to update it to v2 is the orchestrator's and his call; I did not touch it.

## Codex budget

- Weekly Codex limit **used_percent = 2.0 %** after the last call (S9-03c). The first calls logged 1.0 %; it rose to 2.0 % during wave 2.
- Calls this run: 16 (S0-beta45 v2: 1; scene 9 frames: 14; the S9-02b fix: 1). All succeeded, no throttle.
- Job files: `projects/reel14-darwaza/art/s9/` (`make_jobs.py`, `jobs-*.json`). Log: `board/frames/codex-images.jsonl`.
