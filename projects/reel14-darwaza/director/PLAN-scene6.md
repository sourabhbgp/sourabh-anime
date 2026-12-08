# Reel 14 Darwaza, scene 6 plan r3 "The hook's day, from outside" (lean)

**r3 APPROVED by Sourabh in chat 2026-12-05 (s6-frames-r3.png), recorded by orchestrator. Porch-steps clash ACCEPTED for now: fix at the end only if it shows.**

**r3 (Sourabh, 2026-12-05 12:55): no new outside frames.** Scene 6 = a fast echo of the current hook ending on its end
frame S1-H9fa, then the OLD long hook v7c's approved outside shots H6 > H7 > H8 exactly as built (timing, sound,
camera, voice and mouths), then scene 7 cuts back to S1-H9fa (the same floor place). An overlap: the hook is a small
part of this scene. Mummy 68. Beats: `director/BEATS-scene6.md`. Sheet: `board/reviews/s6-frames-r3.png`.
Sound layout: `voice/s6/scene6-voice-r3.wav` + `s6-r3.json` (`make_s6_r3.py`).

**Unused:** r1 (S6-01, 03a/b, 05, 06*, 07*, 08*) and r2 (S6-02, S6-04a/b/c/d) frames are rejected in Studio ("do not
redraw") and off konte. Both r1 lines stay commented out in `script-roman.txt`. The hook's giggle through the door
STAYS (it is the J-cut into v7c's laughing boys).

**Length: 7.20 s = 216 frames at 30 fps.**

## Shots (scene clock, 30 fps)

| # | Frames (s) | Source | Seen | Move | Heard |
|---|---|---|---|---|---|
| E | 0-86 (0.00-2.90) | current short hook, `video/hook/build_short_r3.py`, its shots as built | S1-H1b 0, H1c 5 ("aa rahi hoon!"), H3a 17, H3b 24, H3c 31, H4F1 38, F12 42, F2 45; **S1-H5 47** on the THUD (jolt); HARD CUT to **S1-H9fa-w 63-86** (her on the floor, face view, door at picture left; the hook's H9F camera, pinned top-left) | the hook's own | `hook-short-r2.wav` 0-2.90: bell, her line, slap, catch, gasp, THUD, the muffled bell, the giggle through the door from 2.70 |
| H6 | 87-163 (2.90-5.43) | `hook-v7c.mp4` frames 147-223 (v7c row H6, `PLAN-hook-v2.md`) | S1-H6a/b laugh bob (v7c swaps), H6c (the turn on "bhaag") from v7c 198; the ringer's mouth pastes | pull 1.05 to 1.00 | the SNAP on the cut (v7c 4.90): the bell loud through the door, laughter, "Aa rahi hai! Bhaag, bhaag!" |
| H7 | 164-185 (5.47-6.17) | v7c frames 224-245 | S1-H7a press 164, H7b LIFT 166 (the bell stops dead), smear 170, H7c 171-173, H7-plate 175- | 1.00 to 1.01 | the bell STOPS DEAD on the lift; near silence |
| H8 | 186-215 (6.20-7.17) | v7c frames 246-275 (soft cut in, v7c 244-247) | H8-clean + the boys from S1-H8-stride/pass, running down the lane, the smallest last | pull 1.12 to 1.06 | chappals receding, the lane |
| > S7 | 216 | scene 7 | HARD CUT back to S1-H9fa (the same floor place) | | v7c cut the outside dead into silence here |

Build note: v7c's build is in git (`a1439bc`, `video/hook/build.py` then; today's `build.py` is v8). Take the v7c
frames 147-275 straight from `video/hook/hook-v7c.mp4` (1080x1920, 30 fps), or rebuild them from `a1439bc`.

## Continuity check (v7c outside vs the current hook and scene 7)

- **Light, time, lamp, door: MATCH.** v7c H6/H7/H8 are dusk (violet-pink sky), the porch lamp ON, the door shut; the
  hook is dusk (violet window), and H9fa's warm line of light under the door says the lamp is on, the door shut.
- **CLASH 1, the house front: STEPS.** v7c's porch (`S0-porch-old`, H6, H8-clean) has about four steps up to a
  raised door behind a gate; scenes 2 and 3 (S3-03b) have a FLAT doorstep on flat paving (the r1 continuity fix of
  today). Same house, two fronts. ACCEPTED by Sourabh 2026-12-05: fix at the end only if it shows.
- **CLASH 2, the switch plate count:** H8-clean also shows a second plate on the gate pillar; S3-03b has only the one
  beside the door. Minor, far.
- **The ringer:** in v7c he is the red-shirt boy (the smallest, blue, runs last); scene 7 and later must not name
  the small blue boy as the ringer.
- **The bell clock:** in the hook the bell stops 2.6 s after the thud (heard from her floor); in v7c it stops 3.5 s
  after its thud. Each section keeps its own sound, so it does not show inside scene 6; scene 7 opens after the stop.

## Every SEE line -> its frame

| Script SEE (r2 text still fits) | Frame(s) |
|---|---|
| a short echo of the hook inside (the long ring, she hurries, she trips, she lies there) | E: S1-H1b to S1-H9fa |
| CUT OUTSIDE: the boys at her switch, laughing | H6 (S1-H6a/b) |
| they turn and run; the bell stops | H6c, H7a-c, H7-plate, H8 |
| scene 7 continues on her on the floor | cut to S1-H9fa |

## Refs and drawings

All approved, nothing new: the hook's S1-H* frames; v7c's S1-H6a/b/c, S1-H7a/b/c, S1-H7-plate, S1-H8-stride,
S1-H8-pass, `video/hook/drawings/H8-clean.png`; `S0-porch-old`, `S0-laneboys`.
