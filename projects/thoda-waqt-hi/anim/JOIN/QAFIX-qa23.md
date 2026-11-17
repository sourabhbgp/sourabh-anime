# QA fixes, Scenes 2 + 3 (worker qa23, 2026-11-17)

Brief: `projects/thoda-waqt-hi/QA-FIX-BRIEF-ALL.md`. Report: `QA-S1-S5.md`. Not committed.

**New versions** (old files kept):
- Scene 2 **v14**: `S2/S2-slideshow-v14.mp4` + `-30fps`, builder `S2/build_slideshow_v14.py` (imports v13, so B4's hard
  cut is kept). Full re-encode (N4). Audio `audio/S2/S2-FINAL-v14.wav` (`mix_s2_v14.py`). Same length as v13.
- Scene 3 **v5e**: `S3/S3-slideshow-v5e.mp4` + `-30fps`, builder `S3/build_slideshow_v5e.py` (imports v5d, so B5 and
  B6 hard cuts are kept). Spliced on v5d: only the changed shots' GOPs re-encoded; audio = v5d's bytes.
- Art: `S2/plates/qa23/`, `S3/plates-qa23/` (Codex in-place edits, only the named region pasted on the locked plate).
  Codex jobs and raw outputs: `JOIN/work/qa23/art/`. Before/after images: `JOIN/work/qa23/ba/`, on
  `JOIN/qafix-all.html` (:8771), section "qa23".
- N2 note for qa1: `JOIN/N2-S1S2-NOTE.md`.

Film time = S2 time + 36.458; S3 time + 64.417.

## Item by item

| Item | Done? | How | Proof |
|---|---|---|---|
| S9 S2 shot 3 eye under the right UI | done | Shot 3 starts at cam width **41** (QA said 38.5: measured, the eye pair is ~900 px wide there and still touched both edges), eye pair centred at x ~500, ends on width 43.5 (zoom 2.30) as before. Eyes inside 66 to 915 px at the start | `ba/S9-eyes-start-strip.jpg`, `S2/work/qa23/s9-safe.jpg` |
| S10 S2 12b > 14a big face over the two-shot | done | Hard cut on the bed creak: first 14a frame at S2 16.86 (f405 at 24, f506 at 30). His lids-shut blink across the change kept (he opens on 14a) | `ba/S10-hard-cut-strip.jpg` |
| S11 her hands jump at 16a > 16b | done | One drawn in-between (S2-16ab-lean-1, from step 2) on the 2 frames before the lean cut (v12 f521-522), then 16b | `ba/S11-inbetween-strip.jpg` |
| A3 "nahi?" -2 dB | done | -2 dB on the voice stem 7.04 to 7.56 (40 ms cosine ramps), v12 chain. Residual vs v12 outside 6.80-7.80: -152 dB (null). Momentary max over the line -8.53 to -9.57 LUFS (the 400 ms meter includes room and "soya") | `audio/S2/mix_s2_v14.py` output |
| N3 his face in S2 shots 6-7 | done | Codex edits of his face crop (14a, 16a): inner brows up, wet glistening lower lids, no running tear. Only the eyes-and-brows ellipse pasted on the locked heads of 14a, its hand in-between, 14b and 16a (head, hair, mouth unchanged). The old lid patches still show for 1-2 frames inside the blinks at the picture changes | `ba/N3-*.jpg` |
| N4 one-frame hitch at 59.75 | done | The whole of v14 encoded with x264 `scenecut=0`, CRF 14 | see "Checks" |
| N2 S2 side of the match cut | done | Shot 1 zooms out from the first frame (no 0.5 s turn round). First and last boxes asserted equal to v13's | `ba/N2-match-cut-strip.jpg`, `N2-S1S2-NOTE.md` |
| S12 S3-01b hand on the bar | done | Codex edit: palm flat against the grille's upright, fingers up, same height. Pasted inside one feathered polygon (hand + forearm), 1 px registered; checked at 2x | `ba/S12-S3-01b-hand.jpg` |
| S13 thali in the caption zone | partly | Shot 3 now 1.05 > 1.09 on the plate's bottom edge: the near rim ~1540 px (was ~1650). Above 1480 is not possible by crop: his head (plate 15.6%) and the rim (81.6%) need 66% of the plate inside 65.6% of the safe screen, i.e. zoom < 1. His head now ~170-220 px, centre top, clear of the top bar's corner icons | `ba/S12-S13-shot2-3-strip.jpg` |
| S15 clink on a still | done | Her hands and the thali come down the last 8 plate px from 5.27, easing in, landing on the clink 5.78 (one layer, translation only) | `ba/S15-settle-strip.jpg` |
| S14 her arms/sari vanish in one frame | done | After the 02ab in-between, her arms and sari (one layer from 02ab) slide out to the right over 6.033 to 6.55, accelerating, smeared over the 1/48 s travel (no stepped copies), over 02b | `ba/S14-slide-strip.jpg` |
| S16 phone glow in the bottom zone | partly | Shot 7 pushes on the plate's bottom edge (1.06 > 1.14): phone and glow ~120 px higher (~1500-1610 px, was ~1630-1730). Fully above 1480 needs the phone repainted higher (not done: the knock cut and the glow layer are placed on it) | `ba/S16-phone-strip.jpg` |
| S17 friend A eyes shut 4.6 s | done | Codex edit of A's face: open bright laughing eyes; the eye ellipse pasted on his locked head in 08a and 08b; the mouth patches (friends/) untouched | `ba/S17-S3-08a-A-eyes.jpg` |
| B9 quilt colour | done | S3-11 = the Codex edit (whole plate; fist kept): grey-white diamond-stitched quilt under the night light. S3-10: the top-left quilt AND the bottom-right quilt (the same quilt, to match S3-11) pasted; face, tear path, flowered pillow untouched (0 px change) | `ba/B9-*.jpg` |
| S18 fist never tightens | done | Codex "tighter" end key + Codex halfway key on the new S3-11; fist region only. ib1 (50% start/mid) 39.833 2 fr > mid 39.917 2 fr > tight from 40.0, held (blanket sound 39.85) | `ba/S18-S3-11-fist.jpg`, `ba/S18-fist-strip.jpg` |
| N5 small smile | done | Codex edit, his lower lids lifted a little (eye crinkle), eyes only, on S3-08b | `ba/N5-S3-08b-smile.jpg` |
| N5 tear 1-2 px | done | Bead 1.4x, highlight radius 2-3 px (was under 1), trail wider and a little brighter | `ba/B9-S3-10-strip.jpg` |
| N5 he shows twice in 07c > 08 | done | That dissolve 0.5 s (was 0.7), same centre | `ba/N5-dissolve-07c-08-strip.jpg` |
| N5 scooter in the caption band | not done | It rides the only road, in the foreground; 150 px higher puts it on the kerb and footpath. It crosses in ~0.7 s | — |

## Checks

Rendered by worker join8 (2026-11-17 ~23:40, render lock held; script `work/join8/check_s2s3.py`, logs `work/join8/`).

| Check | 24 fps | 30 fps |
|---|---|---|
| S2 length v13 / v14 | 674 / 674 frames, 28.083 s | 842 / 842 frames (the builder writes 843, `-shortest` trims to the audio, as v13) |
| S2 audio, PCM: `S2-FINAL-v14.wav` vs v12 outside 6.80-7.80 | -240 dB (null), same length | same file |
| S2 audio, decoded AAC v14 vs v13 | outside 6.80-7.80: -37.5 dB (AAC re-encode noise only; the PCM is null); inside the ride: -16.8 dB (the -2 dB on "nahi?") | the same |
| S3 length v5d / v5e | 1094 / 1094 frames | 1368 / 1368 frames |
| S3 audio | stream md5 identical to v5d (v5d's bytes) | identical |
| blackdetect 0.2 s / freezedetect 1.0 s | none in S2 v14, none in S3 v5e | none, none |
| In the Scenes 1-5 join (`thoda-waqt-S1-S5-qafix.mp4`) | S2 rebuild (ring-out, v14 ride) vs `S2-FINAL-v14.wav` -116.8 dB; S2 live tail vs builder 0.000; S3 head/tail live vs v5e file 2.66 / 3.84 (encode level); A/V sync 0 ms every scene; 0 flash, 0 dropout frames | see `qa-s5-30-qafix.json` |
