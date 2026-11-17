# QA fixes, worker qa45 (Scenes 4 and 5), 2026-11-17

New files (old kept): `S4/S4-v5.mp4` + `S4-v5-30fps.mp4` (`build_s4_v5.py`), `S5/S5-v6.mp4` + `S5-v6-30fps.mp4`
(`build_s5_v6.py`). Proof: `qafix-all.html` section qa45 (images in `work/qafix-all/qa45/`), checks in
`work/qafix-all/qa45/checks.json`.

| Item | Status | How | Proof |
|---|---|---|---|
| S19 title readable >= 1.2 s | DONE | `build_s4_v5.py`: words in from S4 4.65, 0.12 s apart, 0.9 s each (ease-in-out); English + rule from 4.90; all >99% at S4 5.75 (film 115.77, target 115.82). Every part >85% from 5.58 to 6.92 = **1.38 s** (24 fps; 1.40 s at 30). Exit 6.85 to 7.22 (cosine), gone at 7.21, before the dissolve centre 7.25, the same end as the approved join exit. Entrance step max 8.0% a frame (24) / 6.4% (30). Scene length unchanged | `S19-N6-title-before-after.jpg` |
| N6 title 15 px left | DONE | Every title layer (both lines, rule, glow, shade band, rule's draw-out centre) moved 15 px left; the English line now ends at about x 936 (was 951; rail 940) | `N6-title-v5-1to1-rail940.png` |
| B10 B's glass in S5-01 | DONE | Codex in-place edit of the hand crop only (`S5/qa45/`, `b01-empty`), fitted (err 3.6) and pasted through one feathered mask on the S5-01 plate for the whole shot: right hand empty, relaxed on his thigh, bracelet kept, five fingers, checked at 1:1 | `B10-codex-crop-before-after-mask.png`, `B10-hand-before-after.jpg` |
| N7 head turn | DONE | Two Codex head drawings on the locked neck/jacket (`him01-t1` small turn, eyes to A; `him01-t2` three-quarter toward A), eyes open, mouth closed: t1 S5 2.00 to 2.125 (3 frames), t2 from 2.125 to the S5-01 > 02 cut, so the turn reads before the cut | `N7-codex-head-turn-before-t1-t2-mask.png`, `N7-headturn-before-after.jpg` |
| N7 mouth on the dips | DONE | `HIM02` chart: the "slight" dips of "kya chal" now held 2 frames each (24 fps chart frames 83-84 and 87-88; v5 had single frames 84, 88 that did not read), mouth still leads the voice | `N7-mouth-before-after.jpg` |
| N8 soft cuts | DONE | `SOFT` 4 frames at 24 (5 at 30) for all three S5 cuts (was 8/30 = 6.4 frames): 2 blended frames per cut instead of 4. The 50% middle frame still shows his face across A's at 5.6 (unavoidable in any soft cut without re-staging; a hard cut would remove it) | `N8-softcut-{2.4,5.6,10.0}-before-after.jpg` |

## Checks

- Lengths unchanged: S4 191 / 239 frames, S5 304 / 381 frames (24 / 30).
- Audio PCM bit-identical to S4 v4 and S5 v5 (both rates): no audio change.
- blackdetect 0.2 s / freezedetect 1.0 s: none in S4 v5 or S5 v6.
- S5 v6's S4 > S5 dissolve draws Scene 4 with `build_s4_v5` (same title, same exit), so the S4 file end (S4 6.90,
  title exit already started at 6.85) continues into the S5 file without a jump.

## For the join rebuild (orchestrator)

`join_s1_s5.py` still points at `S4-v4` / `S5-v5` (lines 102-105) and re-renders the 30 fps S4 > S5 dissolve heads with
`build_s5_v5` (line 234). Switch to `S4-v5` / `S5-v6` and `build_s5_v6`, or the 30 fps join shows the old title and
B's glass under the dissolve. I did not edit the join script.
