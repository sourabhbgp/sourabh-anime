# Reel 14 Darwaza r10: own check (BUILD-R10-BRIEF.md)

`video/r10/darwaza-r10.mp4` (copy `~/Desktop/darwaza-r10.mp4`): 1080x1920, 30 fps, 5568 frames, **185.60 s**, the whole
reel from the hook to the last picture. Build `build_r10.py` (imports `build_r9.py` unchanged up to scene 7's hold). Check
`check_r10.py darwaza-r10` (`check/luma.png`, `check/stats.json`, `check/strip-*.jpg` at 360 px, `check/joins.jpg`,
`check/safezone.png`, log `check.log`). Sound: `sound/s8|s9|s10/mix_sN_r10.py` (shared helpers `sound/r10/lib10.py`),
score `sound/score/build_score_v7.py`, reel `sound/r10/mix_r10.py --s2 6.733333 --s3 18.333333 --s4 46.6 --s5 60.8
--s6 81.466667 --s7 88.666667 --s8 96.6 --s9 112.1 --s10 132.2 --end 185.6`, Whisper `sound/r10/measure_r10.py`
(`whisper-r10.json`). Art: the 61 S8/S9/S10 board frames and the 18 S10 mouth edits (approved 2026-12-08) in
`video/r10/src`, upscaled with `upscale_art.sh`.

## Clock

| Scene | Reel frames | Reel s | What |
|---|---|---|---|
| hook to scene 7 | 0-2897 | 0-96.57 | r9 exactly (same code); r9's 1.0 s to black is gone |
| S7 > S8 | 2898-2918 | 96.60 | 21-frame time dissolve, S7-H3-cu (push running on) > S8-01a (the trunk, no face) |
| scene 8 | 2898-3362 | 96.60-112.07 | s8.json clock (465 f, Tinku v3): trunk 0, face 60, shoes 120, gate 204, boys 234, gate 285, boys back off 345, run 399, hold 417 |
| S8 > S9 | 3363-3392 | 112.10 | 30 frames through the office window's cold light (a dip, see call 1) |
| scene 9 | 3363-3965 | 112.10-132.17 | s9.json clock (603 f): walk 0, her 119, slowing 201, CU 354, the door 558 (HOLD 1.5) |
| S9 > S10 | 3966-3986 | 132.20 | 21-frame match dissolve, S9-05 > S10-01 (his back at the gate) |
| scene 10 | 3966-5567 | 132.20-185.60 | s10.json clock (1602 f): 17 shots as the plan; S10-17 from 5418 (180.6 s) HOLD 4.0, 1.0 s to black |

## Checks

- **Runs of 6+ near-identical frames:** none in the whole reel (the S10-17 hold pushes, so it is not frozen).
- **Luma/warmth:** no 1-4 frame spikes. Biggest in-shot steps are the planned swaps (03i hands off, 06b run, 02b press,
  13b hand slides, 05a > 05b) and the dissolves.
- **ECC on every in-shot swap:** whole-frame ECC < 2 px except where the moving hand or the walk dominates the frame
  (S8 03a > 03i -2.15, walk c > d -3.2, S10 02a > 02b -4.4, 13a > 13b 3.9). ECC on the BACKGROUND only for those and
  the door swaps: all **< 1.3 output px** (03a>03i 0.9, 03i>03b 1.3, 02a>02b 0.4, 13a>13b 0.3, 13b>13c 0.7, walk 0.2,
  06a>06b 1.3, 06b>06c 1.3). Mouth patches 0.02-0.33 px. Features dissolves (S9 04a>c, 04c>d, S10 10a>10b) 0.06 px.
- **Camera log:** one constant push per shot, every shot at 6.00e-4 (S9-4 capped 4.92e-4: 204 frames), max step 0.01e-4;
  S7-cu keeps its r9 push (5.71e-4) through the dissolve out. Holds keep pushing through their dissolve out.
- **Joins:** every cut a single step (around max <= 1.7); dissolves even (max/median 1.1-1.5).
- **Lip flap** (mouth-only patches, gain matched, auto mask = the connected strong change around the open mouth, boxed
  where it ran into the neck or hair: S10-04, S10-11b, S10-15): S8-04 a/o, S8-06a-o, S9-02b's mouth only over 02a (his
  call), S9-04b, S10 04/08/09b/10a/10b/11b/12a/12b/15 a/o. S10-11b has no -o (its -o edit drew no mouth change), so
  two mouths there. The S9 walk had no open-mouth drawings: his "Mummy, two minute hain bas." gets a small open mouth
  painted in code under the closed smile line (measured per walk drawing).
- **Strips** at 360 px of all 30 new shots looked at (`check/strip-S8-*`, `S9-*`, `S10-*`).
- **Safe zone** (`check/safezone.png`): faces left of the buttons and above the caption zone; S10-15 his hair edge only.
- **Loudness** (MP4 after AAC): **-14.1 LUFS, true peak -1.7 dBTP**, LRA 10.6. Video and audio 185.600 s. Master gain
  4.6 dB (r9 4.9: the longer reel; the first 97 s are 0.3 dB quieter than r9). Limiter after the hook: 8.0 dB at
  83.05 s = the scene 6 echo's thud, as r9; glue max 2.5 dB.
- **Whisper** (new lines, mono mix): all >= 0.89 except the sobs (0.50, no words). Phone sim 0.80-1.00. Phone + noise:
  low on short or soft words ("Suno!" 0.00: Whisper hears "Se lo!" even on the CLEAN stem, the take itself; "itna sa"
  0.42; "School ki chhutti" 0.50; others 0.71-1.00).
- **Mix:** bell 16 dB under "Aa gaya!" and 19 dB under "Daantogi nahi?" (ducked, never stopped), cut dead on the cut to
  her face (f530); "Ji... aap kaun?" in silence (lane -9 dB, no music). Music 19-20 dB under her scene 8 lines; the last
  picture's swell peaks at about -18.7 dB RMS, the same height as the scene 3 05c swell (never louder).

## Sound

- Scene 8: very low hall room, the cloth (154630) and two shoe taps (369889) inside; the dusk lane (689356) J-cut in at
  6.3 s with birds settling (562250) and one far scooter (828204) in her hold; "Mera Beta nahi dikha?" off screen a touch
  dull; Tinku 2 dB under her.
- Scene 9: office by day: HVAC (635732, LP 900 Hz) and distant voices with no words (our own takes reversed, 200-900 Hz,
  far); her hall fan and lane under shot 2; ringback, pickup click, call-ended tone, glass-door hush synthesized.
  Phone voices as scene 5.
- Scene 10: the hook's held chime (709948) from the press, through the door outside, clear in the hall, open air after
  the door; the old bolt (715659) and the door's swing; a cab pulling away far in shot 1 (429405); the lane thins under
  "aap kaun" and comes back by the bow; sobs low, their second half very low under the last picture.
- Score v7: v6 to scene 7's hold; seg 5 crossfades over the S7 > S8 dissolve into the track's OPENING again (scene 2's
  memory theme: her mind is back in his school years), rests bridged, P3's attack on her hold, out over the S8 > S9 dip
  (home leaves). No music in scene 9 and scene 10 up to his first sob. Then P4's ma enters LOW on the sob, its rest
  bridged under "Ghar jaiye", and P5 (the alap's strongest phrase, unused until now) is the peak under the lane look
  and the last picture, landing in its own rest as the picture fades.

## Calls I made (for his eye)

1. **S8 > S9 is a dip through cold window light, not a cross dissolve:** S9-01's first frame has his face, so a plain
   dissolve would put her face on his (the rule). 15 frames out to pale blue-white, 15 in. Easy to swap for a plain
   dissolve.
2. **Music in scene 8 = the scene 2 opening phrase again** (a callback, about 90 s after it was last heard), silent
   through scene 9 and the first 38 s of scene 10. One line to remove if he wants scene 8 dry.
3. **No footsteps:** the plan's boys' chappals running off (S8) and her quick slippers (S10-5) are left out (his rule).
4. **S10-11b at f800** (the plan): her "this big" hand comes during "Mera Beta?", not on "itna sa"; it has the only
   mouths in shot 11.
5. **No snow falling** in the S9 window (the plan's code layer): the painted snow is still. Not done in the time box.
6. Mouth patches on the walk are code-drawn (small dark open mouth); look at 3424-3432 at phone size.

## For him to look at

- S10-12a > 12b (4984): 12b is redrawn wider at the neckline and her head sits a little differently: a visible pose
  jump inside the shot (approved frames; a cut-in-the-gap would hide it).
- S8-03a > 03i (3044): the hands lift and the shoes shift ~1 px: fine at phone size to me.
- S10-04 / S10-15 mouths: their masks include the jaw line (the open mouth moves the jaw in the drawing).
- Length 185.6 s at the plans' full slow pace (his call: he cuts later). Scene 10 alone is 53.4 s.
