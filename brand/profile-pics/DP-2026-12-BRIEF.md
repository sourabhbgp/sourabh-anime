# Job: new Instagram profile picture (DP) for @sourabh.anime

You are a worker agent. Never call the advisor. If stuck, write what blocks you in `DP-2026-12-REPORT.md` and stop.
Repo rules: `CLAUDE.md`. Load the `reel-art` and `reel-expression` skills before the first image. Images through
`scripts/codex_image.py` (read its --help; it has a rate guard, keep at most 3 in flight). No browser.
Write only in `brand/profile-pics/dp-2026-12/`. Do not commit. Close nothing of anyone else's.

## Sourabh's ask (2026-12-03)
"A good DP for my Instagram. It should look more like Sourabh, catchy and very attractive."
"Sourabh" = the lead, his anime self (yellow-eyed lead). The current DPs in `brand/profile-pics/` (pfp-*) are the OLD
phase 1 face: that is why it does not look like him now. Use ONLY `brand/characters/lead/` (read its README):
attach `master-face.png` and 1 to 2 fitting `faces/NN.png` to every image, plus `body.png` when shoulders show.
Fixed traits from the README: gold RIGHT eye (on the LEFT of the picture) + brown left eye, both visible; warm brown
skin; jet black messy spiky hair, one strand between the eyes, never over the gold eye; reads 19 to 20; locked
outfit = navy oversized ringer tee with mustard crew collar (NEVER a collared shirt, memory lead-art-locked-outfit).
Never a glow, halo, symbol, sweat drops or fangs (memory no-hero-glow). Same illustrated anime style as the reels.

## What makes a DP work (design to this)
- It is seen as a CIRCLE about 110 px wide in the feed and comments. Head and top of the shoulders only; the face
  fills about 60 % of the circle, eyes in the upper-middle third; nothing important in the corners (circle crop).
- One strong, simple background colour or soft gradient with high contrast to his skin and hair (no busy scenes, no
  text, no logo). The gold eye must read even at 110 px.
- Expression: confident and warm (a slight smirk or easy half smile, eyes to camera), a little cool: attractive and
  friendly, the guy you want to follow. Not shouting, not sad, not a big open laugh.
- Clean bright anime light with clear rim separation from the background (a thin edge light at most).

## Options
Draw 6 options, single image each, square 1:1 (1024 or larger): vary background colour family (e.g. deep teal, warm
mustard/orange that matches his collar, dusk violet, clean sky blue) and expression/head angle (front, slight
three-quarter, slight head tilt). Check every one at full size: both eyes right colour on the right side, the tee
is the ringer tee with mustard collar, hands not in frame (or perfect), face matches master-face.png (jaw, nose, hair).
Redraw any that fails, quietly. Upscale the keepers if they are under 1024.

## Page
`brand/profile-pics/dp-2026-12/index.html`: each option shown three ways side by side: full square, a circle at
320 px, a circle at 110 px (phone size), labelled A to F; also the current IG DP (`pfp-final-dusk-violet.png`) in a
110 px circle at the start for comparison. Serve it: `python3 scripts/serve_listen.py brand/profile-pics/dp-2026-12 8771`
in a background shell that outlives you is NOT needed; just write the page. Report path + one line per option.
