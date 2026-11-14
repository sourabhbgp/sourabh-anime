# Block A notes (hook, S1, S2): rebuild v2 for rough-v2 (2026-11-14)

26 cuts on `audio/timeline.json` v5, every one at its exact frame count (ffprobe-checked), 1920x1080, 24 fps, crf 14,
no audio, in `video/cuts/<CUT>/out.mp4`. Built by `video/cuts/H1/build_A.py <CUT> | all` (run with
`.venv-parler/bin/python`; the whole block takes about 90 s). It imports `video/lib/motion.py`: the one camera
(`cam_keys` + `view`: eased, residual drift, linear entry/exit on hard cuts, H7 into S1-01 one move), the screen
light (`scrl`), bloom, adapt, haze, the auto streak. Start, middle and end of every cut looked at; every swap frame,
paste edge and lip-flap run looked at 1:1.

**Rules held.** Only the changed region of a registered -b/-c state is pasted, or her whole figure / the whole frame
is swapped HARD where everything about her changes (all pairs measured registered, shift 0). Two face drawings never
dissolve. Every state change sits on its sound event from timeline.json (latch, bangle, breath, door click, bell,
her breath out). No shake. Phone screens: only the drawn phones (no HTML screen in this block).
**Hook locked:** drawings, lip flap and the approved camera only; no new motion-design overlay (each needs Sourabh's yes).
**Lip flap:** `video/cuts/H1/mouths_A.py` fits each mouth sheet to the face (scale seeded from the eye spacing,
the sheet's background keyed so only its face lands); states from `video/cuts/H1/voice-states-v5.json`
(`scripts/lipflap.py` on `audio/stems/voice.wav`, which matches the v5 mix), gated by the speaker's line in/out.
**Blinks:** none: block A has no closed-eye state for any held face (S2-10's closed eyes are its own beat).
**Not used (need a matte or a new drawing):** RACK and planes (S1-02, S1-03, S2-06), WEDGE (S2-04), DAPPLE, the
stir KEY (H1), twirl in-betweens (S1-03), door leaf states (S1-02, S2-04), walk and step GIFs (S2-08, S2-09).

cut | frames | built from | method | status
---|---|---|---|---
H1 | 66 | H1, H1-mouths, H2 face | lip flap on her call (f0 to f59); her eyes, brows and mouth from H2 HARD on the shout (f60); push 1.00 to 1.04 easing in, still moving at the cut; steam | OK. CHECK-1 1: a corridor shows through the kitchen arch (fix on H1, then re-paste H2). CHECK-1 27: pallu untucked (Sourabh's call). A tiny dimple-like mark at the right mouth corner on closed mouths
H2 | 36 | H1 plate + H2 eyes, brows, mouth | the H1 plate with the H2 face throughout (H1's milk kept: CHECK-1 2 solved by the paste); faster push 1.04 to 1.10 easing out | OK. CHECK-1 4: pink blush on the hurt face (in the pasted region)
H3a | 47 | H3a | near-locked 1.00 to 1.02, steam over the milk | OK
H3b | 23 | H3b + SPOON sprite | open empty hand; the one ladle (sprite) falls from the fingers in slow motion | OK
H3c | 30 | H3c + SPOON sprite | the ladle drifts down and lands where H4's drawn ladle lies, 1 % drift | OK. CHECK-1 5: her feet mid-floor, far from the stove (placement, low priority)
H4 | 25 | H3c + sprite, then H4 | bounces at 0, +0.42, +0.80 s, then 7 f dissolve into the drawn ladle and milk drops (a prop, not a face; the two floors differ slightly in their reflections) | OK. CHECK-1 5 as H3c
H5 | 35 | H5 | pull 1.04 to 1.00, faint steam | OK
H6 | 48 | H5, H4, H3c, H3b, H3a, H1+H2 face, H1 | the rewind (as locked) on the new drawings, the ladle flying back up | OK
H7 | 24 | S1-01 | first 24 f of the one pull and pan (zoom 2.4 on the calendar heart) | OK. CHECK-1 6: handbag missing on her chair in S1-01
S1-01 | 62 | S1-01 | the same move to the sofa, dust in the window shaft | OK. CHECK-1 6 (bag)
S1-02 | 73 | S1-02 + S1-02-b (door and her only) | her door opens on the latch (f41, 8 f masked crossfade of the door region; his head and feet stay); phone light breathing on his face; silk bloom pulse 0.10 to 0.18 to 0.12 over 16 f; drift right 4 % | OK
S1-03 | 89 | S1-03, S1-03-b, S1-03-mouths | lip flap on 'Beta! Dekho na... kaisi lag rahi hoon?'; HARD cut to the settled S1-03-b at f68; his near head and phone held soft; bloom 0.14; rise 1.00 to 1.06 | OK (no twirl in-betweens drawn)
S1-04 | 36 | S1-04, S1-04-mouths | lip flap on 'Haan haan... theek lag rahi ho' (closed and half from the sheet; open = his drawn mouth: the sheet's open cells did not register); SCRL breathe from the phone; drift down his body | OK
S1-05 | 72 | S1-05 + S1-05-b face | held smile, then the odd face pasted HARD at f40; near-locked | OK. CHECK-1 7: the wrong door frame behind her
S1-06 | 46 | S1-06, S1-06-b, S1-06-b-mouths | the purse lifted (f7 sound); HARD swap of her figure to S1-06-b on the bangle (f11); lip flap on 'Beta,' (profile mouths); dust; drift left | ISSUE: the dining chair jumps about 140 px at the swap (S1-06-b moved it; CHECK-1 8). CHECK-1 9: short-handled bag (other frames: long-strap flap bag)
S1-07 | 43 | S1-07 | SCRL flicker on his cheek, flashes on both game hits; push into his ear | OK
S1-08 | 55 | S1-08 + S1-08-b features | the breath (f34), then the resigned eyes, brows and mouth HARD at f36, shifted 12 px up into register (S1-08-b's face is drawn lower: without it a double bindi); the drift bends left in the last second | OK
S2-01 | 60 | S1-01 + S2-01 figure | her figure pasted on the hall plate; pan left from him to her, ending moving | OK. CHECK-1 10 (RED, Sourabh): her LEFT hand on the latch. CHECK-1 6 (bag on the chair plate)
S2-02 | 60 | S2-02 + S2-02-b face | eyes lift, pasted HARD at f30 (bindi inside the patch); near-locked | OK. CHECK-1 11: shoe rack on the wrong side of the palm
S2-04 | 48 | S1-01 + S2-04 door and shadow | the ajar door and her shadow close onto S1-01 (8 f, a door, not a face), shut on the click (f12); pull 1.08 to 1.00 | OK
S2-06 | 48 | S2-06 | ADAPT out into the sun (+0.45 stop, bloom 0.30, settles in 14 f); slow push | OK (rack and helmet plane need mattes)
S2-07 | 48 | S2-07, S2-07-b, S2-AUTO | the auto crosses right to left in 11 f around f30 (fully off frame before and after); her arm-lowering state swapped HARD on f30, the one frame its solid rear block covers her completely; warm dust band (haze) after | OK. SOUND: the foley pass pans LEFT to RIGHT (peak about 44.0 s); the drawings have it come from screen RIGHT (her look): flip the pass's pan in the mix
S2-08 | 48 | S2-08 | haze over the far road only, bloom 0.16, slow drift back | OK (one mid-step drawing, no walk cycle, as the S2 plan says)
S2-09 | 48 | S2-09, S2-09-b | one step higher, HARD swap at f22; tilt up ending at about 55 px/s, carried into S2-05 | OK
S2-05 | 60 | S2-05, -b, -c | reach, the pull just before the ring (f24), the hand lowering with the bell swung (f34): HARD swaps; tilt carried from S2-09; bloom on the brass pulses on the ring | OK. CHECK-1 12: the handbag is missing in all three
S2-10 | 84 | S2-10, -b, -c | tired, eyes closed (breath out f11); hand to the hair at f46 (the bangles); the smile on and her hand to the door at f62 (the theme): HARD swaps; bloom lifts 0.08 to 0.12; faint push | OK. CHECK-1 13: in S2-10-b her LEFT hand tucks the strand and a pair of bangles floats by the box bag

## Handles and joins

`video/lib/handles.py S1-08 S2-01` written on the new clips (every handle frame looked at), so the planned XD 8 f
S1-08 into S2-01 now blends moving frames. The other block A joins are hard cuts, except BLEACH S2-05 into S2-10
(done in the assembly, needs no handles).

## Open, for Sourabh or the drawer

- CHECK-1 frame fixes that touch this block: 1, 4, 5, 6, 7, 8, 9, 10 (RED), 11, 12, 13, 27. Re-run `build_A.py` on
  the touched cuts when they land (masks and paste positions are in the builder; a redraw that moves a face needs its
  offset re-measured, as S1-08-b).
- The S2-07 auto pass pans the wrong way in the mix (see the row).
- `video/cuts/S2-03/out.mp4` is left over from v1 (S2-03 is not in v5).
