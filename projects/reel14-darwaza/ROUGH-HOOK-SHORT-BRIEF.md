# Brief: hook ROUGH, 3 to 4 s, harder fall (2026-12-04)

You are a builder. Time box: 45 minutes. No new art, no Codex images, no ElevenLabs. Re-cut what exists.
Load the `reel-qa` skill only for your own quick check at the end. Do not call any advisor.

## Why
Sourabh: the 12 s hook is over-engineered and too long. He wants the hook in 3 to 4 s: the bell rings, she gets up,
step, step, she falls HARD by about second 2.5. The fall must feel harder than v7/v8.

## What to make
`video/hook/hook-short-r1.mp4` (new name, never overwrite) plus its mix `sound/hook/hook-short-r1.wav`, 1080x1920,
30 fps, about 3.5 to 4.0 s. Write the build as a NEW script `video/hook/build_short.py` (copy what you need from
`build.py`; do not change build.py). Mix as `sound/hook/mix_hook_short.py` (start from `mix_hook_v8.py`).
Read first: `video/hook/NOTES.md` (last part), `sound/hook/hook-v8.json`, `director/PLAN-hook-v2.md` (H1 to H5 only).

## Starting timeline (adjust by ear and eye; keep the order)
Drawings are in `board/frames/` (HD versions in `video/hook/src7/*-hd.png`).
1. 0.00 to ~0.55: H1b then H1c (she is ALREADY rising on frame 0; skip seated H1a). Bell's first "ding" on frame 0.
   Her ONE "Aa rahi hoon!" (pick the cleanest single phrase from the `hac-panting` take, part 2 words 2.84-3.66 of
   the reel clock are the excited one), starting about 0.15 to 0.3, lip sync on H1c via the existing mouth pastes.
   It may run on over the steps (off screen).
2. ~0.55 to ~1.25: feet H3a (lift), H3b (land, slipper slap), H3c (catch: dry scuff + rug rumple). About 7 frames each.
3. ~1.25 to ~1.6: THE FALL, 8 to 10 frames total, accelerating: F1, F12, F2. NOT F23 (failed check), NOT the
   F3 hands-and-knees hold, NOT F4's slow collapse: those are what made it soft. Camera follows down-left,
   accelerating, never stopping.
4. ~1.6 to 2.5: HARD CUT ON THE THUD to H5 (forehead on the tile), frame exact. Make the thud heavier: more low end,
   a real body-on-stone weight, louder than v8's (do not clip; bus limiter as in the v8 mix). Keep a decaying jolt
   on the cut (about 5 frames, bigger than v8's, e.g. 12 to 16 px dy plus a 2% z kick, decaying). The bell goes
   muffled and far at the thud (her ears) and KEEPS RINGING.
5. H5 holds to the end (~3.5 to 4.0 s): the muffled bell keeps ringing over her stillness, her winded breath, and the
   muffled giggle through the door (existing stem) near the end so the prank is hinted. Slow 1%/s push.
6. End: a hard cut to black with the bell cut dead on the last frame (it is the hook's question: who rang, will
   anyone come?). No dissolve, no boys outside, no H7/H8/H9, no phone insert (H2).

No music. Keep the existing doorbell recording and room tone. Loudness like v8.

## Self-check (short, then stop)
- The thud is on the cut frame; no black or frozen frames except the last; no pops outside cuts; voice in sync.
- Make a contact strip of every frame of the fall + cut (`video/hook/work/qa-short-r1/`) and look at it.
- Write 10 lines max at the end of `video/hook/NOTES.md` (section "Short rough r1"): timeline as built, what you cut,
  anything that still reads soft.
Then reply in the pane with: the MP4 path, its length, the thud time, and one line on whether the fall reads hard.

## Update (Sourabh, same evening)
Boys outside are optional (P2): only the muffled giggle stays. After the thud the camera slowly ZOOMS OUT on H5
(z ~1.15-1.20 to 1.00, eased). The head hit must read harder: accelerating head drop, cut on the thud, a clearly
visible jolt (18-24 px dy + 3% z, decaying over 5-6 frames), a heavy low thud with a short dull crack on top.
