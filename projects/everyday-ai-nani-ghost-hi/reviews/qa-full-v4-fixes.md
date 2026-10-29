# full-v4: QA fixes folded (2026-10-29 next session)

Reports: qa-full-v4-A.md (0-52 s), -B.md (45-115 s), -C.md (110 s-end + whole-reel tech).

## Fixed
- A1 (major) S3->S4 dissolve laid Nani's portrait over Beta: now dissolves THROUGH a warm window-light veil (peak 0.88).
- A2 pushes accelerated into the held frame: smoothstep ease in and out (both pushes).
- A3 S5 held-breath mouth patch carried a lighter skin oval (Beta, N5g): render_s5v10.py grades the mouth patch to the
  skin ring around the lips (as the eyes in v9).
- A4 the morning flute ducked under room sound too (lost on a phone): M1/M5 now duck only on the loud voice lines.
- B1 S4 cricket bridge came in 12 dB hot in one sample (tick): level-matched to S4's end + 60 ms fade in.
- B2 call music now cuts on the phone drop (84.50), not in the quiet gap after.
- B3 Mummy's "Phone rakho..." line 3 dB down so the slams and the hit stay the loudest moments.
- C1 Nani's lips readable and still in the CTA close-up: the lips sink into the hair's shadow (feathered, lips only).
- C3/C4 FOLLOW pill reached Instagram's caption zone; SHARE touched the card: pills 0.82x, y 1195/1310/1425.
- C7 the black beat before S9 (digital near-zero) and the 0.55 s before Nani's CTA swell: -66 dBFS dark room tone.
- Loudness: +0.9 dB global before the -1.5 dBFS limiter: less -14.4 LUFS, more -14.7; AAC -1.1 dBTP.

## Not changed (reason)
- C2 Nani's mouth in the S9 snap close-up is a dark gap inside the hair; moving it would be a part warp (forbidden);
  it reads as shadow under the hair.
- A5 the diya ends at 76% of the width: the push is anchored ON the flame (no drift); true centring needs a 2.4x zoom.
- Lip-flap nitpicks of 1-2 frames (B: S6 "Kaun?" k, Mummy "Kal", "Haan" double open, Hello slips; C5 "Nani" one shape;
  C6 eyes open in one frame on waking): unchanged since v3d, which he approved; Sourabh: lip sync matters less than
  patch seams. Listed for him.
- B: the silent grimace (drawn fear expression), MORE's music over the steps/peeks (his auditioned levels), the diya
  flame frozen inside the 0.6 s fade-out.
