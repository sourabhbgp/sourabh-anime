# S3-07 handover from the video model (hands only), 2026-11-17

Brief: `projects/thoda-waqt-hi/ANIM-BRIEF-S3-HANDOVER-VIDEO.md`. Nothing in `board/frames/`, the builders or
`faces/` was touched. Nothing committed. Worker "handvid".

## Result

| What | File |
|---|---|
| Side by side, real timing, 26.60 to 28.75, 3 passes, S3 mix: left GIF drawings h01..h10, right video model | `S3-07-handover-s1234-compare.mp4` (1080x960) |
| Same at phone size | `S3-07-handover-s1234-compare-phone.mp4` |
| Runner-up (seed 777, earlier run): same layout | `S3-07-handover-flf41-compare.mp4` / `-phone.mp4` |
| Drawings for the builder (full 940x1672 plates) + timing | `frames/s1234/S3-07v00..v14.png`, `frames/s1234/S3-07c.png` (= board 07c), `frames/s1234/chart.json` |
| Numbers | `work/s1234-checks.json`, glass track `work/glass-s1234.json` (GIF: `work/glass-gif.json`) |
| Stills | `work/s1234-strip.png` (crop per drawing), `work/s1234-hands/NN.png` (hands at 2x plate px, 4x the screen), `work/s1234-hands-all.png`, `work/glass-s1234.png` (tracked glass box per drawing), `work/s1234-mask.png` |

The move: his right hand comes up off his thigh and takes the glass while A's fingers still hold it (first
touch on f662 = 27.583, the finger sound 27.6); A lets go and his hand opens; the boy's left hand comes up and closes
round the glass too; A's hand drops to his own knee; 07c. On twos, f650 to f680 (07c from 28.333), then 07c holds
0.42 s to the dissolve at 28.75.

**07c:** used as the last frame as asked. The board's current 07c is v10 (seq07, 09:08), and that version is not
approved yet in Studio (v9 was).

## Method

1. **Clip** (`prep.py`, `hand_i2v.py` = the walk's script plus optional middle keys and an A100 fallback): plate
   crop x 0..680, y 880..1560 (arms, hands, glass, laps; chins only at the top edge, discarded), scaled to
   960x960, AniSora V3.2, 8 steps, first frame = 07b, last frame = 07c.
2. **Composite** (`composite.py`): colour gain/offset per channel fitted on both ends; a low-frequency residual
   (blur 6) so the first drawing lands on 07b and the last on 07c with no pop; unsharp per drawing up to the
   plate's print detail. ONE fixed soft mask (`work/s1234-mask.png`): the union of where the clip moves over the
   whole move, plus every pixel where 07c is redrawn against 07b. seq07's 07c redrew the whole jacket/arm region,
   not only the hands. Without that, the jacket dapples outside a hands-only mask would have jumped from 07b to
   07c. Outside the mask 07b and 07c now differ only in his eyes, which change inside the existing blink
   (f650 half 07b, f651/652 closed, f653 half 07a lid; HANDOVER-07.md). v00 (f650, before the swap) carries 07b's
   eyes; v01 onward carry 07c's.
3. **Timing:** clip frames 10, 12, ... 40 (16 drawings, every second frame: this seed moves evenly, with no
   big/small pairs), one drawing every 2 frames at 24 fps, anchored so clip frame 22 (his hand closes on the
   glass) is on f662.

## Runs ($2.11 of the $4 cap)

| Run | Clips | Result |
|---|---|---|
| 1 (H100, $0.61) | 25 fr, first = 07b, last = 07c, 3 seeds/scores | fail: 25 frames is too short. The middle is good, but in the last 3 to 4 frames A's arm and his left hand snap or melt into 07c |
| 2 (A100, $0.83; no H100 free for 20 min, so the fallback) | 41 fr: h06 key at 0.45; h06 + h08 keys; first + last only | the keyed clips end on h06, not 07c (unusable); first + last only (s777) works but his left hand is an awkward pointing fist in drawings 7 to 11 = runner-up `flf41` |
| 3 (H100, $0.67) | 41 fr, first + last, seeds 4096, 1234, 777 with a more explicit prompt | **s1234 used** (cleanest hands, most even motion); 4096 good but moves in big/small pairs; the prompt variant has messy hands at 34 to 36 |

## Checks (s1234)

| Check | Result |
|---|---|
| Outside the mask | max abs diff to the underlay 0.0 in every drawing; 07b vs 07c outside the mask = his eyes only (bbox x 185..364, y 753..840) |
| Ends | v00 eyes = 07b exactly, v01 eyes = 07c exactly, last = 07c exactly (0); first clip drawing vs 07b crop 2.95 mean, last vs 07c 3.72 before the residual |
| Glass (tracked: rim + chai template, multi-scale) | one object in one place in every drawing. Steps px: 0.2, 0.1, 1.4, 3.9, 5.2, 5.0, 3.9, 7.1, 13.6, 25.6, 39.5, 34.2, 9.5, 9.2, 9.6. It holds while he takes it, then glides left into his hands. No back-and-forth. **GIF version** for comparison: 0.8 then **162.9, 11.3, 269.8**, 45.4 (the template tracker loses the rim under A's fingers in h06/h07, but the debug sheet `work/glass-gif.png` shows the real jumps between h05, h06 and h07) |
| Hands at 4x (`work/s1234-hands-all.png`, per-drawing files) | his right hand: 5 fingers, right side, wraps the glass from the left; his left hand: rests, then rises as a loose half-fist (drawings 11 to 12), opens round the glass; A's: thumb + fingers on the glass, opens, drops (curled on the knee in v13, open in 07c). No extra hand, no merged fingers seen |
| Flicker in the still part of the mask | 0.9 to 1.4 levels drawing to drawing (3.6 on the first step, 2.6 on the last, where the residual and 07c take over) |
| Sharpness (print detail in the mask) | 12.5 to 15.0 per drawing against the plate's 12.5 (early drawings sharper than the plate, not softer) |
| Change per drawing in the mask | 11.4, 13.5, 14.9, 15.7, 12.7, 11.5, 6.9, 5.7, 11.3, 15.1, 17.2, 16.6, 11.8, 11.5, 12.8: even, with one slower beat at the touch |

## Open (his eye; I cannot watch it play)

- The glass slide ends fast (39 > 34 > 9.5 px): a firm stop in his hands. If it reads abrupt, hold v12 one more
  frame.
- The move runs 0.12 s longer than the GIF chart (07c at 28.33, not 28.21); the hold before the dissolve is 0.42 s.
- His left hand comes up a beat after the right one (natural, but different from the GIF's both-hands-together).
- 07b's eyes are being fixed by someone else. The exported plates read 07b at build time; **re-run the export after
  the new 07b lands** (v00 carries 07b's eyes; everything else needs no change unless 07b's arms change).

## Hook for the S3 builder

Either swap whole plates by `frames/s1234/chart.json` (07b until f650, then v00..v14 every 2 frames, 07c from
f680; hard swaps, under the same push; the lids from `faces/s3_faces.py` must move to the f650..f653 blink from
HANDOVER-07, not the old 27.55 one), or wrap `plate("S3-07b"/"S3-07c")` with `composite.Hand(...).plate_at(t)`
(like the walk's hook), which returns 07b before f650, the drawings, and 07c after.

## Rebuild

```
P=../../../../../.venv-parler/bin/python ; M=~/Desktop/personal-brand/experiments/voice-clone/.venv/bin/modal
$P prep.py ; $M run hand_i2v.py --jobs runs/run3.json
$P composite.py raw/h3-flf-41-s1234.mp4 --tag s1234 --pick 10,12,14,16,18,20,22,24,26,28,30,32,34,36,38,40 \
   --touch-frame 22 --export --compare
$P glassdbg.py s1234 ; $P glassdbg.py gif
```
