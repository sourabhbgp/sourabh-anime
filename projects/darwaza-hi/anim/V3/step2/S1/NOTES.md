# Darwaza v3 step 2, Scene 1 (builder2): seg-S1.mov

Segment: reel 4.45 to 32.55 (scene 6.45 to 30.55, 2 s handles), 843 frames, silent, ProRes 422 HQ. Build:
`build_s1.py` (run `../../../H/py build_s1.py`), on `../seglib.py` (step 1's shots, joins and cameras imported from
`anim/V3/build_v3.py` unchanged). S1-01 stays as step 1. Codex: `../jobs-b1.json` (5 images for S1).

## What is reused
The approved S1 step 2 (`anim/S1/build_step2.py`, `STEP2-NOTES.md`): its drawings, mattes, face patches and walk fit
are imported as they are (the S1 board frames are the same files they were made on). S1-04, S1-05, S1-06 are gone.
Only the schedules are new, each tied to a v3b beat:
- **Lip sync** on the v3b voice stem (`../make_states.py`, `../states.json`): S1b on her (m02a), S1c on him (b02b,
  the laugh keeps lipflap's pulses, "o" on Mummy and kaun), S1e on her in the doorway (m07a/m07b eyes-open faces).
- **S1-02:** naap pats on 10.997 and 12.282 (contact on the sound), the 7-frame time skip to low1 from 13.00, low2,
  S1-02b one frame before the lift 13.44.
- **S1-03:** the sweater drops on the chair 17.14; his hand lifts off 19.88 (end of her hurt hold), the 4-frame
  sweater settle, her small smile from 20.13.
- **S1-08:** the door gap closes over 10 frames, shut on 27.95.

## S1-07 re-timed and SLOW 1
- His walk 20.57 to 21.90 (W1 W2 W3 W2 on 6s along the old path), R1 and R2 on 21.90, the wave over his shoulder
  22.10 to 23.60, then held; his layer fades 24.75 to 25.15 (the car door), as step 1.
- Her: 07a, Mab on his turn, then she WAVES through her line: 07b, wv1 (out), 07b, wv2 (in), on 5s, with the
  eyes-open laughing face and lip sync pasted on top (head locked).
- **SLOW 1 (25.75 to 27.55):** the wave slows (holds 5, 6, 7, 8 frames), the hand comes lower (wv3, at her ear,
  8 frames), down to shoulder height (Mbc, 8 frames) and hangs there; her smile fades into a wistful look (hang,
  eyes open, looking after the car) from 27.13 to the cut. All real drawings, no blends.
- **The taxi pulls away:** `edits/07c-nocar.png` (Codex: the lane without the car) is the plate; the car is cut out
  of 07c by the difference and eases away from 25.55 along the kerb (up and right, slightly smaller), gone off the
  right edge by about 27.2, during the pull back. Before 25.55 every pixel is 07c's.
- New drawings: `edits/wv1..3.png`, `edits/hang.png` (in-place edits of the 07b and Mbc crops), pasted only where
  they differ from 07b inside her arm zone, never over her face (the patch goes there).

## Known and accepted
- The two step 1 time skips stay (S1-02 a to b, his fade at the car door).
- During the fast wave the hand drawings swap on 5s (a cartoon wave), slowing only in SLOW 1.
