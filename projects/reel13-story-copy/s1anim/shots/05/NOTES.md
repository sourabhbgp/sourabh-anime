# Shot 05 (15.47-19.93), base plate S1-05a only

## Fix round 3 (2026-12-02, Sourabh's notes on v3): no turn, no kid boxes
- **No turn.** The bully faces FRONT the whole shot: half mouth 15.47, closed grin 15.60, head-back laugh (the plate
  pose) opens 15.83 on the stem peaks, closed grin 17.03; head comes down level facing front 17.13 (`i0`), then smug
  OPEN eyes on the same closed grin from 17.30 (`p/smug.png` from `raw/smugb.png`: half lids, pupils toward the boy
  at picture left), held to the end with one blink 18.80-18.90 (i0's squeezed eyes). The smug patch is eyes and brows
  only, cut against `raw/ref-i0.png`, so his head cannot shift. Every bully patch is head only: his body and legs are
  the plate's in every drawing. The turn drawings (i1a to t5a, j1 to j3, T, Td3) are out of the timeline.
- **No background kid reactions**: the kb1/kb2 bobs are removed, the kids are the plate in every frame (frame scan of
  the preview: nothing changes outside the bully's head and the boy's hand).
- Kept from v3: lid, the boy's eyes down and his bite 17.40-18.03, his blink 19.30.
- Weak: the head-back laugh to level head at 17.13 is one drawing change (as in v3).
- The "turn" and "background kids" sections below are history.

Agent B. Fix round 2 (2026-12-02). Every dNN.png = plate 05a with feathered patches; outside the mattes the pixels
equal the plate (checked, max diff 0). Tools: `s1anim/tools-b/` (specs.py, build.py, comp.py, make05v3.py,
kids05.py, make_jobs9/10.py).

## Sourabh's note: the turn (fixed)
- The turn is now a **natural partial turn of the whole body**: ONE key (`raw/Ta.png`): hips twist on the bench,
  chest about 45 to 60 degrees toward the aisle, head in profile looking back over his left shoulder with a closed
  grin, right forearm and watch still on the desk, left hand on his thigh, and **knees and feet swung toward the
  aisle** under the desk. No upper body turned over forward legs.
- In-betweens toward that key, each drawn with plate + key as references (`raw/i0a`, `j1a`, `j2a`, `j3a`): head comes
  down level 17.13, then 17.30, 17.47, 17.63, key 17.80; head angle steps front, 3/4, near profile, profile, profile
  back; legs swing a bit more in each. Same body and head size (checked side by side); shirt gain-matched to the
  plate's white (gains 0.98 to 1.05).
- **Tight figure matte, no background jump**: `raw/cleanbg.png` (05a without the bully, legs too) is used ONLY inside
  the plate's own bully silhouette; each drawing's bully is cut against that clean plate (all big pieces, so the legs
  under the desk come too; the hair against the dark board gets a lower threshold). Everything else is the plate. A
  frame-by-frame scan of the preview finds no background change in any frame.
- The tiffin stack is always the plate's own pixels (no light rim around it now).
- After the key the shoulders shake twice with the class laugh (whole figure 3 px down 18.03 and 18.33, one piece).

## Other fixes
- Laugh: closed grin 15.60, mouth opens on 15.83, wide on the stem peaks (15.97, 16.20, 16.43, 16.67, 16.90), half
  between, closed grin at 17.03.
- **Background kids react**: 3 kids (two behind, one at the right) bob 1 to 4 px with the laugh, 15.97 to 18.17,
  each kid's own hand-drawn silhouette shifted inside itself (`kids05.py`); wall, board and desks never move.
  The old Codex kids drawing (k1, which redrew the whole background) is dropped.
- **The boy's eyes are down** on his food in every drawing; his blink is redrawn on that face (19.30-19.40).
- **The lid** lies flat at the front-left corner of his desk, left of the tin, every drawing.
- Kept: the boy's bite 17.40-18.03 (hand to mouth, bite, piece at his chest).

## Weak
- At the right frame edge his left hand rests on his knee beside the desk end, with a grey wedge of shorts over the
  desk corner (Codex drew it that way in every turn drawing); reads as hand on knee.
- The turn holds 5 frames per drawing (about 6 drawings a second).
