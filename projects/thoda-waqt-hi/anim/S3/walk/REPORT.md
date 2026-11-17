# Walk pilot: his walk in S3-06 from the video model (Scene 3), 2026-11-17

Brief: `projects/thoda-waqt-hi/ANIM-BRIEF-S3-WALK.md`. Nothing in `board/frames/`, `layers_s3.py` or the builders was
touched; v4 is rebuilt in memory with a hook (like the S1 cloth pilot). Nothing committed.

## Result

| What | File |
|---|---|
| Side by side (left v4 as is, right the walk), 19.0 to 23.0, 3 passes, v4's sound | `S3-06-walk-walkA3-compare.mp4` (2160x1920) |
| Same at phone size | `S3-06-walk-walkA3-compare-phone.mp4` (2 x 404x720) |
| Right side alone | `work/walkA3-right.mp4` |
| Stills | `work/walkA3-strip.png` (figure per drawing, plate px), `work/walkA3-screen-strip.png`, `work/walkA3-zoom.png` (screen, full size), `work/walkA3-entry.png`, `work/A3-feet.png` (foot track) |
| Numbers | `work/walkA3-checks.json` (+ `A1/A2/A3-checks.json` for the three raw clips) |

He walks in from the left edge of the picture just after the dissolve (from 19.6), behind the parked scooter, three
steps along the pavement in front of the bench, head down, hands in pockets, and lands exactly on the plate's stride at
22.6 (the soft cut to S3-07a, his sitting). The friends, stall, tree, scooter and road are the plate's own pixels.

## A call I made against the brief's wording

The brief says first frame = the plate and walk 3 to 4 steps right. From the plate pose, 3 steps right (about 145 px a
step at his size) would put him over the red-shirt friend and past his seat (S3-07a has him at the bench's left end,
the friend on his right). v4's note also says "he walks in from the left". So I turned it around: **first frame = the
clean plate, last frame = the plate** (first-last-frame). He enters, walks, and ends on the drawn pose.

## Method

1. **Clean plate** (`clean.py`): Codex painted him out (`in/S3-06-clean-a.png`), then a fix in the same chat removed
   two ghost leg outlines and an invented middle bench leg (`clean-a2`). Only his area is taken from it: a difference mask
   plus a drawn leg polygon (his skin is the pavement's colour, so the difference alone missed his back calf), grown
   10 px, soft. Outside that mask the clean plate is the plate exactly (max diff 0). Seam ring 4.0 levels. -> `in/S3-06-clean.png`
2. **Clip** (`prep.py`, `walk_i2v.py` = the cloth script unchanged): a 640x640 plate crop (x 0 to 640, y 690 to 1330)
   scaled to 960x960, AniSora V3.2, 8 steps, one container, 3 variants:

   | Clip | Frames | Seed / motion score | Verdict |
   |---|---|---|---|
   | w1-flf-57-s4096 (A1) | 57 (3.5 s) | 4096 / 3 | reject: stands half visible at the edge ~10 frames, then walks |
   | w1-flf-57-s777 (A2) | 57 | 777 / 3 | good, slower entry; spare |
   | **w1-flf-49-s4096-m4 (A3)** | 49 (3.0 s) | 4096 / 4 | **used**: steady walk, 19.6 to 22.6 |

   Cost **$0.95** (724 s container, 75 s load, 190 to 240 s a clip). Cap was $5.
3. **Composite** (`composite.py`): colour matched per channel from frame 0 (= the clean plate; 4.0 levels after);
   matte per drawing = difference to the model's own frame 0 in a corridor left of the friends (x < 398), cleaned and
   filled; the clean plate's scooter on top (he passes behind it); a soft contact shadow under the feet; each drawing
   sharpened to the plate figure's fine detail (k 0.24 to 0.83). Then v4's own leaf shadows, steam, faces patch,
   dissolve and push go on top.
4. **Re-timing**: the model moves in pairs (big step, small step: 12/5, 13/5 px). Every second frame at 8 drawings a
   second (on threes) gives even steps: 10, 17, 18, 20, 19, 17, 12, 15, 15 px, easing in at the edge and out at the stop.

## Checks

| Check | Result |
|---|---|
| Foot sliding | none seen: in the foot track each planted foot stays at one x (first plant x 85 for ~19 frames, second x 190 to 230 for ~22 frames), then the front foot swings to the plate's x 330 |
| Outfit | kept in every drawing: open denim jacket, mustard cuffs, navy tee, black shorts, white flip-flops, his spiky hair, head down |
| Melting limbs | none at full size; the legs while half hidden at the scooter (20.6 to 20.9) are thin and partly hidden, worth his eye |
| Sharpness | figure print sharpness 31 to 33 against the plate figure's 33 (raw clip 20 to 28) |
| Seam | 2.8 to 3.8 levels on the matte edge once he is in; 6 to 9 in the first frames at the picture edge (a sliver of him) |
| Everything else | outside his area = the plate exactly (max diff 0.00002) |
| Lands on the plate | last drawing vs the plate's figure: 9.1 levels mean |

## Open (Sourabh's eye; I cannot watch it play)

- Whether three steps on threes reads as a calm sad walk or slightly stepped at phone size.
- The first 0.3 s after the dissolve he is a sliver at the left edge; if that feels like popping in, start the clip
  0.2 s earlier under the dissolve.
- Not done here (others' jobs): the scooter rider, falling leaves, the friends' talking. When this is approved, the
  hook in `composite.py` `render()` is what the builder needs (wrap `plate("S3-06")` with `Walk.plate_at(t)`).

## Rebuild

```
P=../../../../../.venv-parler/bin/python ; M=~/Desktop/personal-brand/experiments/voice-clone/.venv/bin/modal
$P -c "import sys; sys.argv=['x','a2']; import clean; clean.main(); clean.finish()"
$P prep.py ; $M run walk_i2v.py --jobs runs/run1.json
$P composite.py raw/w1-flf-49-s4096-m4.mp4 --tag walkA3 --t0 19.6 --t1 22.6 --pick every2 --render
```
