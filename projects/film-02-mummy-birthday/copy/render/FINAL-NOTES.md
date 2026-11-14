# Film 02 copy: finisher notes (2026-11-15, updated ~01:10)

`render/film02-copy-final.mp4` is COMPLETE except the struggle clip (rough-v2): every scene is on approved art. s5k-call and s5k-hurt (recomposed, doorway picture-right) were APPROVED 00:51 and are used.

## Done (fresh renders, all art APPROVED and current)
- s1, s3, s4, s6, b-s7, s8 rebuilt (`to_wide`, b4 `patch.py`, phones `patch.py`) and rendered. First frame of every shot checked; no black edges, subjects in frame.
- Redrawn faces (twirl, ask, falter, odd, give) did not move: phase-correlation shift 0 against the versions the builders measured, so places/origins stand.
- Mouth sets remade from the current faces: s1a-twirl, s1b-ask, s3h-give, s5r-door (mouth0 = the approved face exactly, soft ellipse alpha; 1 to 3 from a ChatGPT grid via `align_mouths.py cut`; door via `b2work/mouths.py cut`). Checked at 200% on sheets and in the s1/s3 renders: on the lips, no seam, same expression. s3h-wave and s1a-beta kept (art older than their mouth sets, unchanged).
- s7a-freeze was redrawn (closer shot): monitor quad (MON_F), desk phone polygon (DESKPH_F), ckb origin [1579,413] and cgl/cred glows re-measured in `new/derived/b4/build.py` and `panel-map.d/b4.json`. s7b-guilt2 quad still fits.
- Join: `tools/join_final.sh` -> `render/film02-copy-final.mp4`, 1920x1080, 4215 frames, audio 140.524 s. Frames either side of all 8 scene starts checked.

## Second pass (s5k-call / s5k-hurt approved)
- s5k-call re-measured in `b2work/anchors.py` (eyes 456,328 / 504,321, face 480,330, mouth crop centre 492,341); mouth set remade (`b2work/mouths.py prep/cut`, crop box 437,286,110): mouth0 = approved face, set checked at 200%, on the lips, no seam.
- `b2work/b2_build.py` rerun (only the call-related values changed), `to_wide` b-s5 + hook-c, `b2_post.py`, b-s5 rendered, `new/derived/b-frame0-comp.png` = frame 0 of the NEW b-s5 render with the old colour fit (+4.1/+1.0/+2.7), then hook-c rendered. Shots checked: first frames, call mouths in hook-c, door mouths in b-s5.
- Re-joined (4215 frames, audio 140.524 s); joins at 417, 2038, 2670 checked.
- Lip sync: audio loudness per frame vs mouth open/closed in the final at 3 moments (hook call 0.2 and 0.67 s, s1 twirl ~20.4 s, b-s5 door ~17.6 s): mouth opens within about 1 to 2 frames of the voice onset and closes in the gaps. (A cross-correlation attempt was too noisy because of music and camera pushes; this was read by eye.)

## Not done / watch
- Phone plates phone-s4, phone-s6, phone-s7 are checker PASS but have no Sourabh APPROVED file; s4, s6, b-s7 use them (brief said to). Approve or redraw.
- Struggle segment is still the rough-v2 clip (AI scene to be replaced, per brief).
- hk-floor tile-line shift (b2) unchanged.

## End card v2 (2026-11-15, BRIEF-endcard.md)
- Plate `new/w/endcard-regret.png` (picked from 3; rejected v1/v2a/v2b in `new/rejected/`), job `new/jobs-endcard.json`. Waiting for Sourabh's APPROVED in `new/sourabh/endcard-regret.txt`. Used in s8 only (b-s7 keeps s7b-guilt2). Monitor shows a drawn dim night scene (game overlay dropped).
- Card: `new/derived/b4/endcard.py` (Fraunces, OFL, `video/assets/fonts/fraunces-var.ttf`), native 1920 px block on the left; same ids and timing.
- s8 rebuild order: `python3 tools/to_wide.py s8`, then patch.py's s8 step (patch.py also re-patches b-s7: if you run it whole, run `to_wide.py b-s7 s8` first AND re-run the phones patch for b-s7), then `python3 new/derived/b4/endcard.py`, then `zsh tools/render.sh s8`, `zsh tools/join_final.sh`.
- Open: the narrator still says "follow karo" under "Subscribe karo" on screen.

## Fix round 2 (fix2, ~01:30)
- S3: cutaway removed by `new/derived/s3fix/patch.py` (run after `to_wide.py s3`): s3h-give one take 0 to 5.40, push 1.00 to 1.07, continuous lip flap; s3h-give has him on his phone (head pasted from a model edit of his crop, her side pixel-identical). APPROVED.
- S6: v3 (eyes from expr-cell mirrored/4-holding-back-hurt, `new/fix/s6eyes/paste_cell.py`) REJECTED "still off"; v1 (bed-sad eyes) rejected as sleepy. Both are in rejected/. Claude took s6a-dark over.
- b-s7's memory flash uses s3h-give too: it shows him on his phone on its next render.
- Re-joined ~01:25 (4215 frames, audio 140.524 s, re-voiced copy-audio.wav of 01:16:58): new S3 in; S6 still has the v3 dark frame that Sourabh rejected. Claude owns s6a-dark now: after it is fixed, `tools/render.sh s6` then `tools/join_final.sh`.
- ~01:45 s6a-dark redraw (c3): room pixel-identical to bed-sad (place unchanged); her face moved about 5 to 10 px, so d0kb/dkkb origins re-measured to [1378,522] in `panel-map.d/b3.json`. s6 rebuilt (`to_wide` + phones `patch.py`) and rendered; b-s7 render only (its html was already patched and current, so it was not rebuilt). All 8 scene files, rough-v2 and copy-audio.wav decode with 0 errors. One join: 4215 frames, audio 140.524 s, 0 decode errors.

## Motion touches (BRIEF-motion.md, ~02:00)
- `new/derived/motion/patch.py` (run LAST after every other patch step): kheer steam (hook-c a/b call+hurt, c grip, d open
  so the steam does not vanish at the cut, f still; b-s5 a/c call, g spoon, j cover under the dome rim), dust motes
  (s1 a calendar, b wide, d beta; s3 d wave, e hands, f hurt; s3 a give skipped: no shafts in the air), monitor flicker
  (b-s5 b/d/e/f/h/k, b-s7 a and c until ELIMINATED 3.66; not h). Not on the S7 kheer. Art untouched.
- One seeded sub-timeline per scene driven by the scene timeline (deterministic seeks, 6 s pre-roll). hook-c's rewind plays
  the steam backwards into the pot and lands on b-s5's frame-0 state.
- Flicker measured 3.5 to 4 % brightness swing near the screen (gunshot pulses were already there). Motes 30 to 40 %,
  normal blend (screen blend vanished on the cream walls). Steam 14 to 35 %, screen blend, clear of her face and hands.
- b-frame0-comp rebuilt from the new b-s5 frame 0 with offsets refit to the encode (R +1.8, G +1.0, B +1.6 against
  this render): hook-c last frame vs b-s5 frame 0 signed mean diff <= 0.3. Redo if b-s5 shot a ever changes.
- Rendered b-s5, hook-c, s1, s3, b-s7; joined 02:00 (4215 frames, 140.524 s). Sheets: `render/motion/<sid>-<shot>.jpg`,
  `look-steam.jpg`, `look-motes.jpg`, `look-flicker.jpg`, `viz-<sid>.jpg`. Pre-render backup: `film02-copy-final-nomotion.mp4`.
- hyperframes check on b-s5 reports 1 error (blurred laptop HUD text "occluded" in shot k): the old HUD, not the overlays.

## Polish round (BRIEF-polish, ~03:00; NOT joined: audio agent owns copy-audio.wav)
- s1a-beta redrawn (looking down at phone): face moved, so box now (350,365,170) in b1.json (`bem` dy 36.8), s1 `dkb` origin [495,482]. Earbud highlight overlay `bbud` hidden (scale ~0): the new art's earbud is clear and the old overlay doubled it. Mouth set remade with `b2work/cut_wide.py` (wide scale search, mouth0 = art face): mouth1 small, mouth2 and 3 = same open-small (bored, no smile).
- s3h-wave redrawn: phase-correlation shift 0 vs the old crop, place unchanged; mouth set remade (cut_wide.py), checked on the render.
- s4 ots: already a true 4-corner matrix3d fit (phones build/patch); quad vs glass checked (screen outside quad 219 px, rest = rounded corners under the front layer). Rebuilt (to_wide + phones patch) and re-rendered.
- s7b-guilt2 redrawn: monitor runs off the right edge, so MON_G in `new/derived/b4/build.py` = (1490,264) (1710,221) (1710,509) (1490,482) (far corners extrapolated from the visible top/bottom slopes); hkb origin [1300,410]. s8 does not use guilt2 (end card plate), so s8 not re-rendered.
- Rebuilt in order: build.py, to_wide s1 s3 b-s7 s8 (s4), s3fix, b4 patch, endcard, phones (b-s7, s4), motion (s1 s3 b-s7). Rendered s1 s3 s4 b-s7; 0 decode errors. Run `zsh tools/join_final.sh` when the audio is final.

- 2026-11-15 03:03: new/derived/phones build.py crashes on the s4 fit (S4 shot 3 has no phone any more): skip s4 in build.py before the next full phones rebuild; S4 and S7 phone patches were not rebuilt after that.
