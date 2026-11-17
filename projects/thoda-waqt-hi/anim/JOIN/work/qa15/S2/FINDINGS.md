# S2 picture QA (film 35.5 to 65.5 s) — saved by the orchestrator (the agent's write was blocked)

1 blocker, 3 should fix, 6 nice to have. Film time = S2 v12 time + 36.458 (pixel-matched). Orchestrator verified #1 (cuts/dissolve-1331-full.jpg). Issues 1-3 were in v10/v11 designs he passed.

| # | Film time | Shot | Severity | What is wrong | Proof | Fix |
|---|---|---|---|---|---|---|
| 1 | 55.333-55.625 (f1328-1335) | 6 > 7, S2-14b > 16a, 8-frame soft cut | blocker | Both faces double-exposed: two heads of him, two heads and braids of her, three of her hands | cuts/dissolve-1331-full.jpg, cuts/cut7-sh6-sh7-1322-1346.jpg | Hard cut on the touch (14b to f1332, 16a from f1333), eyes open; or push shot 6 to 16a's framing then dissolve features only |
| 2 | 52.958-53.333 (f1271-1280) | 5 > 6, 12b > 14a | should fix | His big face dissolves over the two-shot, covering Mom's small face | cuts/dissolve-1275-full.jpg | Hard cut on the bed creak (12b to f1279) or a 3-frame dissolve |
| 3 | 58.208>58.250 (f1397>1398) | 7, 16a > 16b | should fix | Her right hand jumps near shoulder to far shoulder, left hand lap to his cheek in one frame (diff 24 vs ~1) | cuts/lean-cut-1397-vs-1398.jpg | One in-between on f1396-1397, or redraw 16a's touch on the far shoulder |
| 4 | 45.0-47.5 | 3, eyes close-up | should fix | Brown eye under the right button column; gold eye touches the left 60 px edge | safe/safe-zones.jpg | Start the zoom wider (cam width 38.5) with the eyes at x ~500 |
| 5 | 59.750>59.792 | 7, 16c | nice to have | One-frame hold then double step: scene-cut I-frame (also in the S2 v12 master) | ffprobe pict_type | Re-encode with scenecut=0, CRF 2 lower |
| 6 | 53.3-58.2 | 6, 7 | nice to have | His face in 14a/14b/16a reads stern/numb at phone size | faces/sh7-16a-his-face-2x-1380.jpg | Inner brows up, wet lower lids |
| 7 | 55.6-58.2 | 7, 16a | nice to have | Breath (56.40) and swallow (57.17) over a held drawing; fingers unclasp off screen | cuts/lean-1392-1422.jpg | Shoulder rise / throat paste, or unclasp on screen |
| 8 | 41.4-42.1, 43.97-44.3 | 2 wide | nice to have | Mom's closed mouth faint upturn at 4x | mouths/mom-line-mouth-1004-1072.jpg | Only if 11b is redrawn |
| 9 | 45-49.4, 51.5-53.2 | 3, 5 | nice to have | Fringe strands cross the gold eye | faces/sh3-eyes-1100.jpg | Future plates |
| 10 | 64.07+ | S2 > S3 | nice to have | S3-01 room: warmer walls, different bed and duvet; curtain/pictures/corkboard match | cuts/cut8-S2S3-1532-1574.jpg | S3's call |

Say-see: Mummy "Raat bhar soya nahi?" 42.158-43.971 MATCH (closes in the pause). Non-verbal beats MATCH; sob catches 1-2 frames late (ok); breath/swallow no visible cause (#7). No mouth moves in silence.
Hands 1:1: pass except 16b continuity (#3). Cuts pass: S1>S2, 39.96, door swaps, 44.25, dissolves 44.75/49.21/51.38, 54.54, 58.58-58.75, S2>S3. Fail: 52.96, 55.33, 58.25.
Keep: the match cut; Mom's lip flap; door states; blinks by his rule; heartbreak faces in shots 3, 5, 16c; every frame moves.
