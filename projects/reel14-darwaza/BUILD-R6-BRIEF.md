# Reel 14 Darwaza r6: hook to scene 4, all QA fixes, then STOP

Never call the advisor. Time box: 120 minutes. Start from `video/r5/build_r5.py` (+ r4 imports); new names only:
`video/r6/build_r6.py` > `video/r6/hook-s4-r6.mp4`. Art is done (`FIX-R6-ART-BRIEF.md`: use the LATEST Studio versions
of S2S3-b2/b3, S3-02b/02c, S3-03b/03b-m-closed, S3-05a) and sound is done (`sound/r6/CLOCK.md`, `mix_r6.py`: run it
with your final scene offsets). Sourabh approved all fixes and all scene 4 frames (2026-12-05).

## Picture fixes (from `reviews/qa-r5b-visual.md`, read it fully)
- CAMERA (#1): one RATE for every shot, about 3e-4 scale per frame (0.9 %/s), end = 1 + rate x frames, capped 1.04.
  H4 fall and H5 thud stay as approved actions.
- CUTS (Sourabh's yes): hard cuts where her face changes size or on an action on the same plate; soft 0.7 s dissolves
  ONLY for time/place changes (bloom into scene 2, the shoes > sneakers, scene 3 > 4, 1 > 1b). So: #4 b1>b2 hard cut on
  the action; #5 b2>b3 hard cut; #11 03a>03c-cu hard cut ON the slam; #12 03c-cu>03b hard cut at the first syllable of
  "Aaoge"; #17 05a>05b-cu hard cut after "hataunga!"; #14 03b>04f hard cut at his first laugh; 05b-cu>05c-cu stays a
  features dissolve (same face, same size). Decide #10 by the rule (01a>02f, 02f>feet: hard cuts) and list every join.
- Hook: remove r4's +0.7 s floor-face hold (back to the approved length).
- Scene 2 pops (#2, #3): dissolve young Mummy in over 6-8 frames on the same plate; S2-00a-up > S2-00b-up as a 0.7 s
  same-plate dissolve (only the figure changes).
- #6: cut b3 to 01a on the honk (r4 clock 22.98).
- #20: warm/brighten the scene 3 close-ups 8-10 % toward 03b's skin tone. #15, #21, #22, #8: accept.
## Scene 4 (append): `director/PLAN-scene4.md` exactly (shots 1, 1b, 2, 3; frames S4-*; snow particles + breath puffs
in code; plane sprites move slowly; lip flap on 02a/02b; her faces 03c > 03a > 03b with soft features dissolves, no
lip sync). The camera rule and the cut rule above apply. S3 end: 05c-cu > 12-frame... use the 0.7 s dissolve into S4-01a.
End: hold her S4-03b to the plan's end, then 1.0 s dissolve to black with the score tail.
## Check before you stop (`video/r6/CHECK.md`)
Per-frame camera speed plot (one rate), every join stepped (no face-over-face dissolve anywhere), lip flap on every
talking shot, safe zones, loudness -14 LUFS / TP <= -1, Whisper on every line (mix, mono), length. Fix once. Reply:
path, length, join list, 5 lines of checks. STOP.
