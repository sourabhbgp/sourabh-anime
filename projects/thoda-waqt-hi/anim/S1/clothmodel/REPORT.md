# Cloth-model pilot: her hair and skirt from a video model (Scene 1, shots 2 and 5), 2026-11-16

Brief: `projects/thoda-waqt-hi/ANIM-BRIEF-S1-CLOTH-MODEL.md`. v4 is untouched; nothing here is committed.

## Result

| Shot | Compare (left v4 as is, right the model's hair + skirt, 3 passes, v4's sound) | Phone size |
|---|---|---|
| 2, S1-01 (1.50 to 4.20 s) | `S1-01-compare.mp4` | `S1-01-compare-phone.mp4` |
| 5, S1-03ha (9.25 to 11.50 s) | `S1-03ha-compare.mp4` | `S1-03ha-compare-phone.mp4` |

Right side alone: `work/final-<plate>-right.mp4`. Stills: `work/final-<plate>-calm-peak.png`, `-strip.png`, `-close6.png`,
`-seam2x.png`, `-phone3.png`, `-changed.png`, `-diffmap.png`; numbers in `work/final-<plate>-checks.json`.

## The setting that worked

- **Model:** Index-AniSora V3.2 (Wan 2.2 A14B base, 8 steps, guide 1.0, shift 5.0) on a Modal H100, `cloth_i2v.py`
  (several clips in one container).
- **First frame = last frame = the plate** (33 frames, 2.06 s). This is what makes the cloth small and weighted: it
  swings out and has to come home. Without the last frame the same prompt billows like a dry skirt in a storm
  (runs 1 and 2a), whatever the words or the motion score say.
- **A crop, not the whole plate:** 648x1152 plate px scaled up to 720x1280 for the skirt, 432x768 for the hair alone
  (`prep.py`). The model then works above plate resolution and comes back down sharp: print sharpness inside the cloth
  22.4 to 23.3 against the plate's 22.4 (S1-03ha), 23.8 to 26.0 against 24.0 (S1-01); no unsharp or 0.16 at most.
- **Hair needs its own clip.** In the full crop the hair did not move at all (0 px); in the tight hair crop the loose
  strands and tips move (up to about 20 to 25 px on screen, the mass 4 to 9 px).
- **Soft mask of hair and skirt only** (`masks.py`, grown 10 to 34 px toward the free ends). Outside it every pixel is the
  plate's: right minus left outside the hair/skirt box is 2.9 to 3.2 levels, which is the two encodes.
- **Even drawings.** The model's motion comes in groups (S1-01 skirt: three moves then a hold; the other two clips:
  big step, small step). Shown raw it stutters. Fixed by picking frames: S1-01 skirt drops every fourth frame and plays
  12 drawings a second (on twos); hair and S1-03ha skirt take every second frame at 8 a second (on threes). All at the
  model's own speed.
- Then v4's own rain rings, drips, rain and camera push go on top (`composite.py` hooks `B.animated_plate`, the same
  way v4 pastes the mouth).

Travel on the 1080 frame: S1-01 skirt hem about 22 to 28 px (median of the skirt 11), S1-03ha hem about 20 to 28 px
(the waist stays: median 3). Seam on the mask's soft edge at most 4.8 (S1-03ha), 3.7 (S1-01 skirt), 4.6 (hair) levels.

## Judgement (from frames and measurements; I cannot watch it play)

| Question | S1-01 | S1-03ha |
|---|---|---|
| Reads on a phone | skirt yes; hair only just | yes |
| Weighted, not a wave or jelly | yes: waist pinned, hem swings out and back, folds redraw | yes |
| Boiling / print flicker | flowers keep their place from drawing to drawing; still cloth changes 1.3 to 2.9 levels a frame | same |
| Seam at the mask | none after the mask was widened (a pale ghost of the plate's edge showed before) | none |
| Sharpness equal to the plate | yes | yes |

Pass on every measured point. Open: it is the sway of a damp skirt in a steady breeze, not a soaked one hanging
dead (the model does not obey "soaked"); the hair in S1-01 is small; and both shots end before the cloth is back
home (the join covers it). Whether it "feels drawn" in motion is Sourabh's eye.

## Runs and cost (Modal estimate: container seconds x H100 + memory rate)

| Run | Clips | What changed | Cost | Verdict |
|---|---|---|---|---|
| 1 | 2 (41 fr) | image-to-video, "light gust", motion score 3.0 | $0.50 | fail: big dry billow, leaves the mask, softens after frame 20 |
| 2a | 2 (33 fr) | calmer prompt, motion score 1.5 | part of $0.75 | fail: still billows (prompt and score barely matter) |
| 2b | 2 (33 fr) | 2a + last frame = first frame | part of $0.75 | **used for both skirts**; hair in S1-01 static |
| 3a/3b | 2 (33 fr) | hair-only crop, last = first, motion score 2.0 / 3.0 | $0.42 | 3b **used for the hair**; a and b are nearly the same |

Total **$1.67** of the $6 cap. One used clip costs about $0.19 when four share a container (72 s load, 120 to 130 s
a clip), $0.26 to $0.30 alone.

## Rebuild

```
M=~/Desktop/personal-brand/experiments/voice-clone/.venv/bin/modal ; P=../../../../../.venv-parler/bin/python
$P prep.py ; $M run cloth_i2v.py --jobs runs/run2.json ; $M run cloth_i2v.py --jobs runs/run3.json
$P composite.py S1-01 --layer raw/r2b-S1-01.mp4:S1-01:skirt:drop4:12 --layer raw/r3b-S1-01-hair.mp4:S1-01-hair:hair:every2:8 --tag final
$P composite.py S1-03ha --layer raw/r2b-S1-03ha.mp4:S1-03ha:skirt:every2:8 --tag final
$P travel.py S1-01 raw/r2b-S1-01.mp4 S1-01 skirt      # travel in screen px
```
