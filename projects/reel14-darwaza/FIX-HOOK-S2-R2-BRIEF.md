# Reel 14 Darwaza: hook ending + transition + scene 2 shot 1 (r2), lean

Never call the advisor. Time box: 60 minutes total. Sourabh: "don't over-engineer". Per drawing: one full-size
look, at most ONE fix. No review agents, no judges. Another agent (s3frames) is drawing scene 3 on the same board:
re-read `board/konte.json` right before writing, only add/replace your ids. Load `studio`, `reel-art`,
`reel-expression`, `continuity-check`; images via `scripts/codex_image.py`.

Sourabh's notes on `video/s2/hook-plus-s2-r1.mp4` (2026-12-04):
1. **End the hook on the floor-face shot** he likes: `S1-H9fa` / `S1-H9fb` / `S1-H9fc` (she lies with her cheek near
   the tile, wet eyes on the shut door, her hand reaching). Add a few seconds after the thud shot.
2. **A proper transition** into scene 2: now the black-then-bell feels too continuous; the jump back in time must read.
3. **Scene 2 shot 1:** he does NOT like Mummy walking straight at the camera. Wants a SIDE view (or another angle)
   where people see she is going TO THE DOOR.

## Part A: art (do first)
1. H9f faces: `reviews/check-hook-v8-art.md` found a thin bright strand from her nose tip to a puddle on the tile
   (x~300-320, y~1090-1130 at 941 wide) that reads as a runny nose. Paint it out on S1-H9fa (keep the tear line on
   the cheek and the wet eyes), then paste that same face patch into fb and fc (face region is identical across the
   three). New Studio versions of the same ids are fine (they are not approved yet). Do not redo the hands.
2. Scene 2 shot 1, side view: `S2-01e` and `S2-01f` (new ids), young hall (`S0-hall-young` state, bright afternoon),
   camera at her chest height, side-on, the FRONT DOOR clearly at the LEFT of the frame (shut, with its latch), she
   hurries from picture right toward it, in profile / three-quarter, half cross, half laughing, wiping her hands on her
   dupatta. `S0-mummy30` exactly. Her figure about 55 to 60 % of the frame height (phone rule: never tiny, never giant).
   - `S2-01e`: mid-stride, about two steps from the door, door at the left third.
   - `S2-01f`: same plate pixel-identical (in-place edit, paste back), she has arrived, her hand on the latch, head
     half turned, laughing.
   Nothing important in the bottom 20 % or the right 13 %. Put all into Studio (needs_approval).

## Part B: build r2 (after A)
Copy `video/hook/build_short.py` and `video/s2/build_s2.py` (+ their mixes); never overwrite r1 files.
1. **Hook r2** `video/hook/hook-short-r2.mp4`: r1 unchanged up to the end of the H5 forehead shot, but cut the H5 hold
   to about 1.6 s after the thud (the pull-out continues), then a hard cut (or 3-frame cut on the bell's muffled ding)
   to **H9f**: fa about 1.0 s, hand slide to fb (hand-region crossfade 6 frames), fc (fingertips lift) and hold about
   1.2 s. Camera: a very slow push toward the door, BUT keep her fingertips at least 40 px inside the frame at every
   frame (the check found the fingertips at x 13 to 24 at 941 wide: set fx so the left crop edge stays at 0, i.e.
   push toward the right side / door top, or no push and a 1 % drift right). Sound under H9f: the bell keeps ringing
   muffled and far for the first ~1 s, then it STOPS (the boys gone; a far giggle fading), her one faint wet breath,
   room tone. About 3 s of H9f total. The hook part (to the fall) stays by second 1.6.
2. **Transition** (the time jump must read): from the H9f hold, a slow push toward the shut door with the image
   softening and warming, then a 1.0 to 1.2 s **dissolve through a soft warm-white bloom** (light blooms from the
   line under the door, grows to near white, then opens on scene 2's first frame, which is graded from bright to
   normal over 0.5 s). Sound: the old room tone thins out, a soft rising shimmer (no music, no whoosh effect, a gentle
   airy swell from a free CC0 source), then the bright bell rings on scene 2's frame 0. No black frame.
3. **Scene 2 r2** `video/s2/scene2-r2.mp4`: shot 1 = S2-01e then S2-01f (HARD CUT between them, not a dissolve),
   push 1.00 to 1.04 toward the door. Also fix r1's known faults: chuckle 3 dB down; the 02a > 02b change as a hard
   cut on "Ungli" (no ghosting dissolve); latch: find a real door latch/bolt CC0 recording if one is quick to get
   (else keep the built one). Everything else as r1.
4. Joined `video/s2/hook-plus-s2-r2.mp4`.

## Self-check, then stop
No black or frozen frames, fingertips inside the frame on every H9f frame, bell stop on S2-03b, loudness like r1.
Max 8 lines added to `video/s2/NOTES.md` ("r2"). Reply in the pane: the joined MP4 path + length, and the Studio ids
of the new drawings.
