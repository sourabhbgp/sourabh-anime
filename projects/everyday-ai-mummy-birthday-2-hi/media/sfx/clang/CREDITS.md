# Clang sounds (part 2, S1 v13 hook and S6)

## clang2 (2026-10-07, built from real recordings) - USE THESE

`make_clang2.py` layers real recordings (copies in `src/`):

- Kenney "Impact Sounds" 1.0, by Kenney (www.kenney.nl), CC0 (https://creativecommons.org/publicdomain/zero/1.0/),
  https://kenney.nl/assets/impact-sounds . Used: `impactPlate_heavy_000/002`, `impactPlate_medium_000/003`,
  `impactPlate_light_001`, `impactTin_medium_000/003`, `impactMetal_light_001/003`, `impactMetal_medium_000`.
  Licence text: `src/KENNEY-IMPACT-LICENSE.txt`.
- Wikimedia Commons "Metal pot and lid percu.ogg" by stilgar, public domain,
  https://commons.wikimedia.org/wiki/File:Metal_pot_and_lid_percu.ogg . Used: one real lid-on-pot hit (44.08 to 44.98 s).
  (Rejected: "Metal Clanging Noises.ogg" by Camshaft64 is CC BY-SA 4.0, not on our allowed list.)
- No credit line is needed in the caption (CC0 and public domain).

What was done: strike at 0.00 (plate heavy + pot-lid ring + metal medium), 3 bounce hits getting smaller and slightly
higher (0.145, 0.255, 0.335 s), then a spin/rattle of 5 short real hits whose gap shrinks 0.15 s to 5 ms (it speeds up,
fades, ends in a fast buzz) over a ringing tail with an accelerating wah tremolo, a little hard-tile room.

| File | Duration | Peak | Use |
|---|---|---|---|
| `clang2-near.wav` | 1.90 s | -2.0 dBFS | S6, in the hall |
| `clang2-through-door.wav` | 2.05 s | -6.0 dBFS | hook, from her bedroom: low-pass 7 kHz, small room, 4 dB under near |

## Older synthesized version (kept for comparison; the creator heard it as one tone)

All made by `make_clang.py` in this folder (numpy + scipy, fixed seed). No third-party audio was downloaded, so no
caption credit is needed for anything here.

| File | What | Source / licence |
|---|---|---|
| `clang-near.wav` (1.80 s, peak -1.9 dBFS) | Steel dome lid on floor tiles: crack and modal strike (8 inharmonic steel modes, 870 Hz to 13.5 kHz), two quick bounces, a spin/wobble of pings that speed up and fade as the lid settles, short hard-tile reflection. S6 (in the hall). | Synthesized here, our own, no licence |
| `clang-through-door.wav` (2.00 s, peak -8.0 dBFS) | The SAME render as `clang-near.wav`, heard from the bedroom: low-passed (about 5 kHz then 3 kHz blend), high-passed 120 Hz, hall reflections added, peak exactly 6 dB under the near file. The S1 hook. | Derived from the file above, our own |
| `spoon-tink-muffled.wav` (0.25 s, peak -16 dBFS) | Small muffled spoon tink the crash answers: S9 `spoon-clink.wav` low-passed at 2 kHz, 14 dB under the clang's peak. | Our own S9 synthesized clink |
| `footsteps-chappal-2.wav` (0.50 s, peak -22 dBFS) | Two quick chappal slaps inside her room (S6 9.00, 9.18). | Synthesized here, our own |
| `latch-soft.wav` (0.07 s) | Her door latch (S6 9.35). Unchanged copy of `video-p2/s3/sfx/latch-soft.wav`. | Our own (S3 synthesized) |
| `step-slide.wav` (0.18 s) | Slide pad for the tiptoe (S6 1.30, 1.85). Unchanged copy of `video-p2/s2/sfx/step-slide.wav`. | Our own (S2 synthesized) |

The storyboard allowed Kenney CC0 or a Commons lid drop as the strike. A synthesized strike was used instead so the
strike and the spin tail match exactly and nothing needs a licence check. If it sounds too clean, swap the strike for a
CC0 metal hit and keep `make_clang.py`'s tail.
- APPROVED by Sourabh 2026-10-07: clang-near.wav and clang-through-door.wav.
