# Fable brief: the whole reel again as 4 sequence sheets (one per scene)

Do not call the advisor. You lead this: director and art in one. Load `reel-direction`, `reel-expression`,
`reel-art`, `continuity-check`. Read `FEELING.md`, `STORY.md`, `SHOTS.md`, look at `reference/contact-2fps.jpg` and
`reviews/PAIR-ref-vs-ours.jpg`. Refs: `board/frames/S0-boy-barber.png`, `brand/characters/chhota-sourabh/master.png`,
`board/frames/S0-barber-B.png`, `board/frames/S0-barber.png`, `board/frames/S0-brush.png`, shop views
`board/frames/S0-shop-*.png` (max 5 refs per image call: stack refs into one image if needed).

## Sourabh, 2026-11-27 (after many failed frames)
"Get the sequence again. Divide it into multiple scenes, 2 to 4, each scene its own sequence."
And the reason the frames failed: **the angle.** "Why is the boy sitting that way? The boy should sit facing the
front." The side profile and the head turned 90 degrees were wrong; the brush off in a corner or beside him forced his
eyes sideways and the look never read.

## The staging rule for every panel (from the reference: the customer faces the camera, the brush is in front of him)
- The boy sits normally in the chair **facing the front, toward the camera** (the camera is where the mirror is). No
  profile, no big head turns.
- **The brush stands in front of him**, at the bottom centre of the frame on the counter, between him and the camera,
  at real small size (white dome no wider than an adult palm, short red handle). So his look DOWN and FORWARD lands
  on it. His eyes open, irises visible.
- The barber stands behind/beside him, whole, face visible (option B: grey slicked hair, grey handlebar moustache,
  stern, pale blue check shirt, napkin, steel kada + red thread on his LEFT wrist), busy, never looking at the boy.
  When he takes or returns the brush he reaches to the counter in front of the boy, moving his body, a normal arm.
- No smiles from the brush onward. The brush never touches the boy. His hands stay under the cape. Cut hair on his
  face in every panel. Gold eye on the picture-left. Eyes filled with water at the end, nothing falling.

## The scenes (adjust if you have a better split; 4 sheets, 6 panels each, 2x3, panel numbers only, no other text)
1. **Irritation**: the haircut, hair falls on his face, cross-eyed, blows, lips sealed (keep the spirit of the
   approved opening frames S1-01a to S1-01e), then his eyes go down to the brush in front of him.
2. **Hope**: eyes held on the brush, quiet hope; he looks up at the barber (fear and hope); the barber's stern face,
   busy, not noticing; his eyes go back to the brush.
3. **The betrayal**: the barber puts the scissors down and takes the brush from in front of him; the boy's eyes go
   wide with hope; the barber dusts his OWN forearm; the boy stunned; the brush goes back on the counter in front of
   him.
4. **The ending**: brimming eyes, looking down at the brush; the hurt side look up at the barber; eyes down again;
   the next snip (loop to the start).

## Check every panel before you report (this is where we failed)
For each panel ask: (a) does the boy face the front and sit naturally? (b) what exactly is he looking at? (c) is the
brush at real size and where it should be? (d) cut hair on his face? Also run a blind check on each sheet:
`codex exec -m gpt-6-astra -s read-only --skip-git-repo-check --ephemeral -i <sheet.png> -o <out.txt> "For each
numbered panel, one line: what exactly is the small boy looking at, which way does he face, and does anything look
physically wrong or oddly sized?" </dev/null`. Redo any sheet that fails (up to 2 tries).

Save as `board/sequences/SEQ2-1-irritation.png` ... `SEQ2-4-ending.png` and the blind-check answers next to them.
Then build `board/sequences/SEQ2-all.jpg` (the 4 sheets in a row). Do not touch `board/frames/` or `konte.json`.
Stop and report with one line. Time box about 40 minutes.
