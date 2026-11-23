# Darwaza v3 step 2: Scene 3a, Scene 3b and the floor (builder)

Segment `step2/seg-S3.mov` (+ `seg-S3.json`): shots S3-A1 to S3-07, reel 60.59 to 93.01 (2 s handles), ProRes 422 HQ,
silent. S3-07 carries E1-01 (the same locked floor plate, no cut in step 1), so this segment ends on the hard cut into
E1-02 at 91.01; builder3's E segment starts at E1-02. Built by `build_s3.py` on `../H/seglib.py`; prep `prep_s3.py`;
Codex `jobs-1.json` (14 edits; weekly quota 10%). The frames are read at render time: a redrawn S3-A2a/b/c or S3-07j
is picked up by rerunning prep_s3.py and build_s3.py --seg (the A2 in-betweens were drawn on the round 7 keys).

- Polish r1 cameras (build_v3.py): S3-A1 push 1.00 to 1.22 toward her (was 1.10), S3-A2 1.00 to 1.10 toward her.
- S3-A1: the roti turns inside the hand matte only, 4 frames into 64.19 (step 1 crossfaded the whole plate).
- S3-A2 SLOW 2: a, ab, b (peak), bc1, bc2, c: four real in-betweens on the round 7 keys, each eased in over 6 frames
  and held (slow motion), one figure mask, room S3-A2a.
- S3-A3 (polish r1): holds S3-A3b, the box alone, for the whole shot (her foot at the open door read as her
  leaving). Before: the foot pushes the box in on the scrape (m1 69.95, m2 70.35 where it stops), the door half shut 70.75, shut
  on the latch 70.89; whole edited frames (registered within 0.7 px), so the door's light on the wall leaves with it.
- S3-03: a to b (hope wakes) 76.40, 10 frames; lip sync on 'Kahin... khud toh nahi aa raha?' (4 mouths on S3-03b,
  head locked); phone down and comb up (bc 78.86, c 78.96).
- S3-04: the wipe stroke into c by 79.45; c to a 79.71 (4 frames, as step 1); the plate lowers and touches down 80.01.
- S3-05: one blink (81.00 to 81.13), then the sink as the light dies (s1 81.45, s2 81.80, H-01a 82.11); the gold to
  blue light runs over the room and, as a blurred light ratio (H-01a over S3-05a), over the gold in-betweens.
- S3-07: feet shift weight 84.40 (the Hook's feet edit), feet go on the box 85.66 (strip only), fingers open (half
  86.31, open 86.61, hand only), strip warms 86.79 to 87.59, fingers rest 87.25, light dies to night 87.81 to 88.61,
  E1-01 eyes move 90.11.
- Not done: the hair strand breathing, dust motes, the 2 px bell-box tremble (no shake rule).

## Polish round 2 (POLISH-BRIEF-R2.md, QA 3 and 4)
- S3-A3 is now drawer2's door-ajar frame to S3-A3b, nobody visible: the box (S3-A3b's, cut out against a Codex
  box removal, `prep_s3_r2.py`, `r2/`) slides the last few cm in from where it stands in the ajar frame during the
  scrape 69.69 to 70.59 (eased, 0.85 to 1.0 of its size, the perspective), the door swings shut onto the latch at
  70.89 (5 frames, the streetlight strip narrowing with it), then a very slow push on the box (build_v3 PATHS "box",
  shared with S3-B1 so the same-plate dissolve to the afternoon never doubles).
