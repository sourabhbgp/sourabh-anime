# Reel 14 Darwaza, scene 8 frames: reply (2026-12-08)

- Beats: `director/BEATS-scene8.md`
- Sheet: `board/reviews/s8-frames.png` (all 17 drawings in story order, labelled)
- Drawing count: **17**, all in Studio as `needs_approval` (S8-01 to S8-06 cuts added to `board/konte.json`)

## What is drawn (17)

| Id | What | How |
|---|---|---|
| S8-01a | Insert, high three-quarter into the open trunk: her old hands fold back the cream floral cloth, the dusty shoes showing; saree knees at the bottom, no face | new frame |
| S8-01i | In-between: cloth halfway back, hands moving to the shoes | edit of 01a (01a + 01b as refs) |
| S8-01b | Cloth flat open, her fingers closed round the shoes, lifted a little | edit of 01a |
| S8-02 | Close-up, kneeling: shoes held under her chin at picture left, bright fond smile, bump on her LEFT forehead in view, hall wall and window (violet dusk) behind | new frame |
| S8-03a | Scene 2 shoes camera (S2-04b), old era at dusk, door open, porch lamp on: her hands set the shoes down side by side, toes to the door | edit of 03b (hands added) |
| S8-03i | In-between: hands let go and lift away | edit of 03a (03a + 03b as refs) |
| S8-03b | The shoes alone, side by side, toes to the door | new frame + one fix (see Problems) |
| S8-04 | Close-up at her open iron gate, porch lamp behind: kind smile, mouth closed, eyes down the lane at picture right, hand on the gate, bump in view | new frame |
| S8-04-a | Mouth "aa" | Codex mouth edit, only a feathered mouth box pasted on the locked S8-04 plate (box 392,676 to 604,816) |
| S8-04-o | Mouth "oh" | same method, same box |
| S8-05a | Three boys walking by toward picture left, mid-step, ringleader's head turning to her | edit of 05b |
| S8-05i | In-between: stopping, turning to her | edit of 05b (05a + 05b as refs) |
| S8-05b | Medium-wide three-shot in the lane (her compound wall and house behind, gate edge at picture left): stopped, turned to her, wary | new frame (the plate for shots 5 and 6) |
| S8-06i | Backing off a step, ringleader's nervous grin starting | edit of 05b |
| S8-06a | Ringleader wide nervous eyes, closed nervous grin, hand up; the others behind him | edit of 05b |
| S8-06a-o | Ringleader's mouth open (laugh / talking) | mouth edit, feathered box pasted on the locked 06a (box 425,630 to 565,725) |
| S8-06b | They run to picture right down the lane, the smallest last, glancing back | edit of 05b (S1-H8 as ref) |

Refs used: S0-trunk-open, S0-shoes-dusty, S0-mummy68-bump (face crop `art/s8/mummy68-bump-face.png`), S0-hall-old,
S0-door-inside-old, S0-porch-old, S0-laneboys, S2-04b, S1-H6a, S1-H8. Jobs: `art/s8/jobs-b1.json` to `jobs-b5.json`,
`jobs-b3a.json`; raw edits and paste tool in `art/s8/`.
Each drawing got one full-size look (the 360 px check was not run separately): hands whole (five fingers), faces light (no tears, no red under
the eyes), bump on her LEFT forehead in 02 and 04, the same three boys as the hook, one lane background through shots 5 and 6.

## What is NOT drawn, and why

- Nothing in the plan's "Drawings" list is missing.
- S7-H3-cu (the dissolve in) is reused as the plan says, not redrawn.
- No humming (his call: skip it).
- No independent checker was run (the brief says no review agents); the continuity gate is the orchestrator's call.

## Voice (done)

- One ElevenLabs Text to Dialogue take, Tinku (LANEBOY, `casts/hb-tinku.json`, eleven_v4, stability 0.0), 3 variants
  of "Pagal Dadi!" in one call: `voice/takes/s08-tinku-a` (scene `voice/scenes/s08-tinku.txt`), split into
  `voice/beats/s08-tinku-a/`.
- Picked **v3**: short nervous half laugh then the line, fast, 1.67 s; Whisper "hun hun paagal daadee"; pitch median
  226 Hz (p10-p90 132-430). v1 garbled ("pah pahaag kar do do"), v2 slow with a "Pagal... Dadi" pause (3.0 s).
- `voice/s8/cut_s8.py` now takes the boy line from v3 (Mummy's line unchanged); `make_s8.py` rerun:
  `scene8-voice.wav`, `s8-cut.json`, `s8.json` remade; `listen.html` updated (Tinku row, new times).
- **The scene clock changed** (the line is 0.8 s shorter than the Riya stand-in): "Pagal Dadi!" f350-398, the run
  f399, shot 7 hold f417-465; **scene length 15.5 s = 465 frames** (was 16.31 s / 489). Written into the voice table
  of `director/PLAN-scene8.md`; the konte S8-04 and S8-06 notes use the new frames. s8.json is the source.

## Problems

1. **Recording his ref approvals was blocked.** The brief asked me to record S0-trunk-open and S0-shoes-dusty as
   approved. The tool guard refused both a Studio verdict (POST as "sourabh") and the konte.json note. I asked
   Sourabh; he pressed Approve on both in Studio himself, which opened the S8 gate. **The konte.json notes of those
   two refs do NOT yet carry "approved by Sourabh in chat, recorded by orchestrator"**: the orchestrator can add it.
2. **S8-03b first draw had the toes to the camera** (plan: toes to the door). One fix (edit, shoe region pasted back
   onto the same plate), now toes to the door, heels to us. 03a and 03i were drawn on the fixed plate.
3. **S8-06a-o first paste missed the mouth** (box too high); re-pasted with the right box. Not a new image.
4. The Codex mouth edits smoothed her age lines around the mouth; only a tight feathered mouth box was pasted, so the
   eyes, cheeks and head stay pixel-locked. A slightly smoother patch at the mouth corners in 04-a/04-o; not visible
   at phone size to me.
5. Small deviations to judge: S8-04's face is about 38 % of the frame width (plan 42-46 %); the boys in 05b/06 stand
   about 70 % of the frame height (plan 55-65 %); 06i and 06a are close in pose (06i is the step between 05b and 06a).

## Calls for Sourabh

- Approve or reject the 17 drawings in Studio (sheet `board/reviews/s8-frames.png`).
- Listen to the Tinku "Pagal Dadi!" (v3) on `voice/s8/listen.html`; v1 and v2 are in `voice/beats/s08-tinku-a/` if
  he wants another.
- OK the new scene length 15.5 s (465 frames) from the shorter line.
- S0-mummy68-bump still shows `needs_approval` in Studio (it gates scene 7, not scene 8).

## Codex budget

Weekly Codex limit used: **2.0 %** after the last call (codex-images.jsonl `used_percent`). 18 image calls this
session: 17 drawings + 1 fix (S8-03b). Floor 98 % not near.
