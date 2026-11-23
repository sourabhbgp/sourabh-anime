# Step 2 join: issues (builder, the joiner)

Open (for the orchestrator; all minor, the reel passes QA: reviews/qa-darwaza-v3-step2.md)
- builder3, E1-03 (92.83 to 92.93): E1-03a's own drawn open mouth shows 4 frames on the exhale before the e13 sheet
  mouths start; one mouth style per shot would start e13 (state 1) from the cut.
- Framing: the naap pats (E3-02) sit partly under Instagram's bottom caption band: builder3 lifts it. The S2-07
  thermometer and S3-04 plate inserts were a wrong flag: measured on the render (step2/_qa2/inserts_band.png) their
  hand action is fully above y 1500 (lowest, the thermometer face down, about y 1410); only the glass, the pill
  strip and the table edge are under the band. Not lifted (a real lift needs about 1.3x zoom; the drawings fill to
  the bottom edge).

Open after round 2 (minor, the reel passes: reviews/qa-darwaza-v3-step2-r2.md)
- builder3: E3 zoom 118.2 to 118.6, a hard rectangular step under the table (b layer lower edge, y about 1860 to
  1900, in the caption band) for about 0.4 s: feather the b layer's bottom edge further.
- builder3 (optional): E2-02 100.33 to 102.10 is a still picture for 1.8 s after the time cut.

Done
- 23 Nov 19:1x round 2 join (all seven segments), QA PASS; round 1 film kept as darwaza-v3-step2-r1.mp4.
- 19:46 final join anim/V3/darwaza-v3-step2.mp4 from all seven segments (no step 1 fallback), QA PASS.
- (fixed) 18:02 seg-S1.mov was a clean but short file (480 frames, reel 4.45 to 20.45) with no json, and seg-S2.mov still
  185 bytes; no builder2 process was running (the chain build_s1 && build_s2 stopped inside S1-07). Single S1-07
  frames render fine. The joiner re-ran builder2's own scripts unchanged (S1/build_s1.py --jobs 4, then
  S2/build_s2.py --jobs 4) to finish the join; log in step2/H/work/b2-rerun.log.
  That re-run hung the same way after frame 584 (S1-07, reel 19.5) and was killed (exit 143): the hang is in
  seglib.main's Pool(fork) render under memory pressure, not in the drawings. Fix: step2/H/render_seg_single.py
  renders S1 and S2 with builder2's own Seg and plates, one process per frame range (2 parts, concatenated), same
  mov and json format. Run 2 processes at a time (4 at once left about 70 MB free).

Resolved in the join
- S3-07 (the floor, E1-01 on the same locked plate) is in seg-S3 and in seg-E1's head. join_step2.py takes it from
  seg-S3 (drawn: feet go, fingers open, light dies, eyes move at 90.11); seg-E1's head is its plain step 1 copy, so
  E1 is used from E1-02 (hard cut 91.01). No action needed from builder3.
- seg-S1 / seg-S2 had no json at 17:44 (S1 mid-render, seg-S2.mov 185 bytes): builder2's seglib writes the json at the
  end of each render; the join reads them when they land and falls back to step 1 for any shot without a segment.

## builder3 polish R1 (for the joiner)
- E1/E2: seg-E1's tail and seg-E2's head carry identical frames over 97.61 to 98.61 (her figure must not dissolve);
  keep the 1.0 s dissolve there or cut anywhere in 97.61 to 99.61, same result.
- E2/E3: E3-01 now starts at 103.96 (on 'Kitne'); seg-E2 shows it from 103.96 to its end, seg-E3 from its start, same
  frames: the hard cut at 106.01 (or anywhere in 104.01 to 106.01) is invisible.
- The end is graded (flatter, slightly warmer and more saturated) from 91.01, ramped in from 89.61 on the floor plate.
