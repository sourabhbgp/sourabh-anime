# Art job: Scene 1 characters and places (2026-12-27)
You are the art agent. Work alone: never call an advisor, start no agents, delete nothing. Draw ONLY the refs below, no scene frames.
Load first: skills `reel-art`, `studio`, `reel-expression`, `continuity-check`; read `studio/CONTRACT.md`. Board: `projects/reel18-ghungroo/board`.
Context: `HOOK-FINAL-LINES.md` (approved) and `director/HOOK-V3.md`; room, saree and foot frame details in `director/HOOK.md` sections 2 and 4. All in `projects/reel18-ghungroo/`.

**Set up:** write `board/konte.json` with one refs cut `S0-REF` holding the four panels below (all gate S1), Studio is on 127.0.0.1:4747, then `node studio/cli.mjs open projects/reel18-ghungroo/board`.
**Fetch from HF** (dataset `sourabhbgp1994/sourabh-anime-media`, single files with hf_hub_download, at the commit in that project's `MEDIA.json`), into `projects/reel18-ghungroo/media/refs/`:
reel16-kitne-aaye `board/frames/S4-mummy.png` and `S1-passage-evening.png`. On the Mac: `projects/thoda-waqt-hi/board/frames/S0-mother-evening.png`.

**Refs**
1. `S0-ghungroo` (kind character, 16:9): a pair of Kathak ghungroo: many small brass bells in close rows, hand-knotted on thick off-white cotton cord, a little worn. Lying on the tile. No leather pad, no velvet.
2. `S0-mummy-dance` (character, 16:9): the SAME approved Mummy, same face, age, hair and green saree with mustard border. Loose end tucked at the waist, pleats a hand above the ankles, bare feet, ghungroo in five close rows on both ankles.
   Two full-body views side by side: standing, right arm opening from chest, eyes closed, small private smile; and crouched low, both hands closed round the bells, eyes open. Clear adult, about 40, 5'2". Home clothes, not a costume: no stage make-up, no heavy jewellery.
3. `S0-mummy-faces` (character, 16:9): her five hook faces, one head size, same angle, face and hair locked: joy (eyes closed, small smile); caught (eyes open, smile stopped, lips parted); shame (looking down, brow inner ends up, mouth closed);
   laughing along (lids full, sad brows, a small closed smile that does not reach the eyes); alone (eyes down and wet, lips pressed). No falling tear, no red, never angry. They must read at phone size.
4. `S0-mummy-room` (place, 9:16): her bedroom at night, nobody in it, same house as the passage: cream wall, pinkish-beige tiles, grey-brown skirting, brown four-panel door at the right edge, wooden double bed at left, low bedside table with a warm lamp.
   Clear floor in front of the bed, big enough to dance. Lived in, not perfect, comfortable, not poor. No photo of a dancer (a later scene reveals it), no keys, no text.
Flat clean TV-anime style, characters and room matching the approved pictures.

**Rules:** never upload a picture that contains a mistake. `scripts/codex_image.py`, 3 in parallel; ghungroo, room and Mummy first, faces after the dance look exists. Self-check at full size for MAJOR faults only: different face or age, wrong hands or fingers, bells missing on one ankle, wrong saree, style mismatch, a face that does not read. Redraw those before they stay in the slot.
When all four are in their slots, write `projects/reel18-ghungroo/board/REFS-NOTES.md` (max 150 words: what was drawn, how many images, anything you are unsure of) and reply only: done.
