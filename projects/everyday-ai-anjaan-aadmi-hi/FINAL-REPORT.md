I built `out/draft-6.mp4`, and all the technical checks pass. Two things didn't go as asked: the K-v3 redraw failed the phone-size review on both tries (I used the closer one), and Papa's blink no longer fits after the cut, so it's shorter and sits in a word gap. Nothing was committed, pushed or posted.

**Checks**
| Check | Result |
|---|---|
| Length | 26.77 s |
| Black frames | 0 |
| `flicker_scan` / `dropout_scan` | 0 / 0 |
| Loudness | -14.0 LUFS, peak -1.9 dBFS |

All seven v15 voice clips sit where `timing.json` says (within 1 ms), and the mouth movement comes from the v15 clips.

**Timing (`build_v3.py`)**
- **Shots 1–7:** back on the v8 frames (200, 224, 243, 262). The shot 3 push now ends at 6.667 s.
- **Mummy's new take:** I measured her word starts from the waveform and moved the cuts to match:
  - Shot 8 cuts in at 10.933, about 2 frames before "Arre" (10.99).
  - Shot 9 cuts in at 11.867 for "Maaf" (11.895).
  - Shot 10 cuts in at 12.800 for "bhaisaab" (12.80).
  - Shot 11 cuts in at 13.667 for "Din" (13.66).
- **Reaction shot (R-v1):** hard cut in at 15.900, right as "na" ends. The paper dip sound plays over his face. Hard cut to Papa at 17.000, about 2 frames before "Aap".
- **Shots 13–17:** everything after this is draft 5 plus 1.32 s, rounded to the nearest frame: 18.800, 21.033, 21.833, 22.400 and 26.133.
- **Blink:** there are only 1.8 frames between the cut and "Aap", so it's now a 3-frame blink in the short pause after "Aap" (17.33 s).

**Papa in shots 15–17**
- **K-v3:** I used both tries, and both failed the phone-size review: the moustache still read heavier and darker, the glasses heavier, and the smile weak. In a side-by-side head comparison at equal size, try 1 was rated closest and acceptable as the same man, so it is `K-v3.png`; try 2 is kept as `K-v3-try2.png`. The smile with both moustache corners up still doesn't clearly read. In the full film review, Papa in shot 12 and shot 16 reads as the same man.
- **K2-v2:** made from F-v1 and K-v3, not K-v2. Try 1 had crossed legs; try 2 passed and is the one used.
- **K-v3 mouths:** made the same way as K-v2's, with the moustache kept as plate pixels. All four passed; the widest one looks a little stretched.

**Review fix (one round)**
- **Fixed:** the paper-lowering wipe at 22.40 s showed a seam and his legs and hands popping on the new plates. The newspaper is now cut out of K2-v2 and slides down over K-v3, and the last snap does the same in reverse. Two re-checks say it now reads as the paper moving, with no seam, doubled paper or background strip.
- **Two flags I didn't act on:**
  - A "wink" in the blink: a pixel check shows both eyes closed in all three frames.
  - Mismatched eyes in the reaction shot: he has gold and brown eyes by design.
- **Still weak (in the art):**
  - Papa's room differs between shots 12–13 and 15–17 (chair throw, lamp, cup).
  - The hero's hand is on his head in shot 10 but down in shots 9 and 11.

The full write-up is in `review/qa-d6.md`, with supporting sheets and reviews in `review/d6/`.