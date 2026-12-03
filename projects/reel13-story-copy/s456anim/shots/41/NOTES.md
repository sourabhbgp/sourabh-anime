# 41 S4-01 two-shot: the bully's line, the boy's hesitation, the lid crack (0.0-8.2), Agent C
Built by `work-c/b41.py` (all drawings and seq.json); quick preview `work-c/prev.py 41` -> `work-c/prev-41.mp4`.
**Base = S4-01b for every drawing.** 01b and 01c are pixel-identical outside the boy's hands and lid, but 01a is a
redraw of the whole frame (the boy's head, hair and body sit a few px differently), so switching plates would jump.
Outside the mattes every drawing equals 01b (asserted, max diff 1 outside the feathered zones).

## What moves
- **Bully, talking face (0.0-4.23):** 01a's face (eyes on the boy, cocky brows) pasted onto the 01b head as a
  registered feature patch (eyes, brows, nose, mouth, cheeks; `work-c/p/Fa.png`), head and hair stay 01b's. Mouth set
  on that face (Codex face-crop edits, one lower-face zone that fully replaces the 01a grin): closed smug smile,
  slight, aa (lower lip dropped, dark inside, no tongue), ee. No "o" in this line.
- **Face change INSIDE a blink:** 01a-face half 4.167, closed 4.233, 01b-face closed 4.30, 01b plate (side-eye smirk)
  4.367. Smug slow blink on 01b: half 6.267, closed 6.333, half 6.467, open 6.567. Mouth is 01b's smirk from 4.30.
- **Boy (head locked on 01b, only eyes and brows change):** calm look e0 (brows level, looking at the tin) from the
  start; blink half 2.167, closed 2.233, half 2.333, open 2.433; eyes drop to the plate's worried look: mid 4.733
  (brows a little up), plate 4.833. Gold eye on the picture left in every drawing. Dry, no red.
- **Boy's fingers (GIF method):** one Codex guide sheet (01b to 01c, 6 frames, `work-c/raw/bh-guide.png`), then each
  drawing an in-place edit of the 01b hand crop posed from a guide cell: ib2 4.9 (fingers slide forward, tips at the rim; ib1 was drawn but
  dropped: same pose as ib2 and a redrawn shirt texture), edge 5.4 (fingers curled over the rim, lid closed), STILL 5.4-7.3, tight 7.3 (grip harder),
  crack 7.4 (thin gap), 01c's own hands and lid 7.5 held to the cut. Diff mattes inside the hands/lid zone only.

## Lip chart: L1 bully "Chal, dekhte hain aaj ka..." onset 0.84 (offsets from the onset; seq entries carry "line", "rel")
| rel | shape | sound |
|---|---|---|
| -0.040 | slight | Ch |
| +0.027 | aa | -a- (Chal) |
| +0.293 | slight | -l |
| +0.460 | closed | pause |
| +0.693 | slight | d |
| +0.760 | ee | -e- (de) |
| +0.860 | slight | kh |
| +0.927 | ee | -te |
| +1.060 | slight | t / glottal |
| +1.160 | aa | hai |
| +1.393 | ee | -n |
| +1.493 | slight | n |
| +1.593 | closed | pause |
| +2.000 | aa | aaaj (drawn out, held 0.39 s) |
| +2.393 | slight | j |
| +2.493 | closed | k |
| +2.560 | aa | -a (ka, small) |
| +2.727 | slight | breath tail |
| +2.960 | closed | smug smile, held |
Re-time: shift every "L1" entry by the new onset; the blink/face change (4.167-4.367) should stay at least 0.3 s
after the line's end; the hand and lid events follow the sound plan (scrape 7.5), not the line.

## Images
Codex drawings plus 8 made in Chrome/ChatGPT (`imgqueue/agentC-*.json`). ChatGPT returns its own size and framing,
so `cw.uncrop_fit` finds scale and offset against the plate before the zone paste (plain resize put the tin 10 px
low and wider: rejected).

## Weak
- The aa mouth is wide (as wide as the plate's grin): reads loud and smug, which fits the bully, but it is the
  largest mouth in the reel.
- The 01a-face closed eyes are happy arcs, the 01b-face closed eyes curve down: the change sits inside the closed
  frames (2 frames each), so it reads as the smile settling.
- crack (thin gap) to 01c (the plate's wide gap, hands higher) is a big step in 3 frames, on the lid scrape.
- The boy's "mid" drawing opens his eyes a touch wider before they drop to the worried plate look (reads as a small
  realisation beat).
