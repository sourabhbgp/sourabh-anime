# Scene 3 v5: full build (worker v5build, 2026-11-17)

`S3-slideshow-v5.mp4` (24 fps, 1094 frames) and `S3-slideshow-v5-30fps.mp4` (1368 frames), 1080x1920, H.264 + AAC
48 kHz; audio `audio/S3/S3-FINAL-music.wav` unchanged (-18.7 LUFS, peak -1.6 dBFS, the same as v4). Builder
`build_slideshow_v5.py` (+ `layers_s3.py` V5 on, faces patch). Clock = v4. Plates: S3-07a v5, 07b v4, **07c v8** (the
hand fix written 13:55); all three still wait for his OK in Studio.

## What is in v5
| # | What | Where |
|---|---|---|
| 1 | **His walk** (AniSora walkA3, approved): clean plate + matte, `walk/composite.Walk`, hooked in `render_plate` for S3-06 (19.6 to 22.6). The v5 layers go on top: the passing scooter in the near lane and the falling leaves in front of him, birds on the sky. The leaf light and the 19.6 light sweep keep his WALKING figure out (`layers_s3.DYN_EXCL06`, set per frame from the walk matte). `--no-walk` = v4's held stride | S3-06 |
| 2 | **New S3-07 layers**: people masks (him, A, B) for the leaf light, now on the stall front, the trunk and the ground strip (`STALL07`); sun flicker on the tarp (`TARP07` re-measured, `TARP_07` on); steam on the glass (A's hand, then both hands) and on the kettle; S3-07 back in the 28.75 sweep (people out); no parallax | S3-07a/b/c |
| 3 | **A's lip flap** 23.15 to 26.33 (`faces/lipsync/statesA.json` from `scripts/lipflap.py` on the voice stem, max 4 open frames). Four mouths made from A's OWN drawn mouth (`faces/v5-07/make_mouths_A.py`: the opening squeezed per column; closed = one smooth ink line along his upper lip). Closed in every silent frame of the shot (A's drawn mouth is open) | S3-07a/b/c |
| 4 | **His blinks on the new frames**: one closed drawing (Codex) shared by a, b, c, pasted over the whole eye band where the plates differ, so the closed frame is the same picture on all three (max diff 2.5 levels); a half lid per plate (Codex, 07c redone on v8). a>b HARD at 26.20 inside a blink (f627 H, 628 C / 629 C, 630 H); b>c HARD at **27.55** (was 27.45) inside a blink (f660 H, 661 C / c 661 C, 662 C, 663 H): the hand is on the glass from 27.583, on the finger sound 27.6; c holds 1.2 s clean to the dissolve. Old 07 lids/crops void (overwritten) | S3-07 |
| 5 | **New push on 07**: full frame to 1.12 toward the glass between them (1.6%/s) | S3-07 |
| 6 | S3-01b v5 lips kept | S3-01b |
| 7 | **S3-12 tail** (orchestrator): the pull-back runs to 1.00 at 45.95 (1.01 at 45.6, profile `settle_tail`), no rest under the Scene 4 dissolve | S3-12 |
| 8 | Bug fixed: the 41.25 sweep crashed (S3-12 is 941x1671, S3-11 941x1672: the sweep mask cache is now keyed by size) | layers_s3.py |

## Technical QA (reel-qa section 1 and 2, both files)
- ffprobe right; durations 45.58 / 45.60. blackdetect: none. freezedetect (1 s): none. flicker_scan: 0. dropout_scan: 0.
- Contact sheets 2 fps (`work/v5b/qa/contact-*.jpg`): every shot in place, no blank or doubled frame.
- **Mouths** (`work/v5b/qa/A-mouth-24.png`, every frame 22.95 to 26.55): closed in the pauses (to 23.12, 23.66 to
  24.12, from 26.16), open only on syllables, never more than 4 open frames; one mouth style. Closed line was
  stair-stepped with a light row under it on the first render: fixed (smooth anti-aliased line), re-rendered.
- **Blinks** (`blink-2620-*.png`, `blink-2755-24/30.png`): every swap frame is shut at 24 and 30 fps; no open eye of
  the old drawing over the new one.
- **Walk** (`walk-24.png`, `06-check.png`): enters from the left edge after the dissolve, behind the parked scooter,
  the rider passes in front, lands on the plate stride at 22.6; no box edges from the light layers on him.
- **Joins**: 19.6 dissolve (S3-05 > 06), 22.6 soft cut (06 > 07a), 29.1 dissolve (07c > 08a): clean, no pops.

## Open (for the orchestrator / Sourabh)
1. **SFX with no picture (major):** the mix still has the glass sliding along the plank at 22.9 (`mix_s3.py`
   `glass_slide`, -22 dB). In the new staging the glass is already in A's hand: nothing slides. Audio was to stay
   unchanged, so not touched. Fix: drop it, or swap in a soft glass lift/tap under A's hand.
2. **Continuity 06 > 07 (check):** in the S3-06 wide A has empty hands (on his knees); 0.2 s later in 07a he holds
   the tea glass. Same moment, new angle. Options: accept (he could have it off-picture), or a small plate edit of
   S3-06 giving A a glass.
3. **The 07b > 07c hand:** a hard swap on the blink (no in-between): his hand jumps from the knee to the glass in one
   frame. A clean cut on the action; an in-between of the hand only is the next step if it reads as a jump.
4. Studio: S3-07a/b/c (07c v8) still "needs_approval". If 07c changes again: re-crop
   (`faces/v5-07/crops`), one Codex half edit (`faces/v5-07/jobs-c8.json`), `align_lids_07.py`, `build_lids_07.py`,
   then re-render (2 x about 2.5 min). If A's mouth or the eyes move in a/b, the same.
5. Scene 4's join preview (`anim/S4`) still calls this builder with `--v4`; its comment about S3-12 resting is now
   out of date (the camera continues to 45.95).
