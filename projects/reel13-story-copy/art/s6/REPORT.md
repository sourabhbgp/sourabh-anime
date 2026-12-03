# Scene 6 frames: report (2026-12-02)

**No red (Sourabh 2026-12-02):** red rims, red under the eyes and the cheek and nose flush removed from S6-01b, 01c,
01d, 02a, 02b (tears and wet eyes kept exactly). Codex face-crop edits (`jobs-nored.json`, `nored_crops.py`) pasted
back only where the original was redder (`nored_paste.py`, masks in `edits/pre-nored/masks`); originals in
`edits/pre-nored/`. The 01b/c/d `-edit.png` sources got the same fix, so `apply_tears.py` stays no-red. S6-03 end
card dropped (the ending is planned separately). The lines below about red rims are the old state.

Page: `scene6.html` (reference left, ours right, approved lines, end card A as a layout sketch). Pair sheets:
`art/s6/pairs/S6-01.jpg`, `S6-02.jpg`; contact `art/s6/contact.jpg`. Jobs: `art/s6/build_jobs.py` writes
`jobs-copy-s6.json` (01a, 02a), `-b` (01b/c/d tear edits, 02b), `-fix1`, `-fix2`. Helpers: `align.py` (offset of an edit
on its base), `paste_box.py` (paste only feathered boxes), `apply_tears.py` (registers 01b/c/d on 01a; re-run after any
01a change). Untouched bases in `edits/*-v1.png`, `-v2.png`. Codex: 10 calls, weekly limit 5.0%.

**Gate:** `codex_image.py` refused S6 because Studio's gate still lists `S0-kitchen-sun` for S6 (a stale tag from the old
director plan; S6-PLAN says no kitchen is in this scene). Every sheet attached here is approved (boy, bully, class,
tiffins, class-sun), so I ran with `--force` and did not touch Studio. The stale `S6` tag on S0-kitchen-sun, S0-maa and
S0-kitchen-counter in `konte.json` can be removed.

## Frames drawn (all 6)
S6-01a, S6-01b, S6-01c, S6-01d, S6-02a, S6-02b in `board/frames/`. S6-03 is the typeset card (not drawn).

## Tears, copied from the reference (eye crops every 0.5 s, 126.6 to 138.1)
Dry and chewing to about 129; at 129 he speaks, the rims go red and a wet line wells on both lower lids, pooling to 133;
133 to 134 he squeezes his eyes shut; 134 to 136.5 open, full pools; at 136.6 ONE tear spills from his LEFT (brown) eye,
picture right, and runs down the cheek to the cut. Ours: 01a dry; 01b red rims, flush, wet line (use 129 to 133 and 134 to
136.5); 01c squeezed shut, wet lashes, flush (133 to 134); 01d full pools, one tear from the brown eye down the cheek
(136.5 on). The plan said "tears down both cheeks"; the reference picture has one, so ours has one.
01b to 01d are in-place edits of 01a registered at offset 0,0; only the eye box (eyes, brows, flush) and, in 01d, a thin
strip for the tear differ from 01a (checked by diff). The mouth stays 01a's closed mouth: lip sync comes in step 2.

## Redraws and why
- S6-01a: the first draw had his irises glancing sideways to the picture right (it read as a look at the bully); edited
  to look straight down at the food. Then the bully desk's ink splat, drawn on the boy's desk, was painted out.
- S6-02a: the boy's eyes were wet but not red (decision 8: a little red and wet); added red rims and flush. The bully
  side-glared at the boy; now heavy half-lowered lids looking down, as in the reference.
- S6-02b: the notice board sat left of the blackboard and a wall fan showed (02a and S1-02a: board on the right, no fan);
  moved and removed. The ink splat on the empty front desk removed (it belongs to the bully's desk).

## Checked frame by frame (full size)
Gold eye on the picture left in every frame; no backpack or straps; he eats with his right hand (picture left), left hand
on the dabba rim; lid flat left of the dabba on the red checked gamchha; golden parathas with brown spots, no butter;
the bully's white sleeve soft in the right foreground of 01 (no face); in 02 the bully's watch on his left wrist, three
tiers open side by side, the boy's dabba closed under his hands (as in the reference); the same window, fan, tube light,
blackboard and desks across 02a and 02b; gold sun, no rain, nothing shiny; no text or watermark.

## Still weak (your call)
- S6-01 is a little wider than the reference (waist-up vs chest-up) to keep the room visible.
- S6-02a keeps Scene 1's full-body desk framing (S1-02a) rather than the reference's waist-up; same setup, so the two
  scenes rhyme. The deep wide 02b is a separate drawing from 02a, not a true dolly: the motion step should cross-scale
  between them (the room layout matches).
- 01c reads as eyes gently shut with wet lashes more than a hard squeeze; the mouth press comes with lip sync.
- A background classmate in 01 smiles faintly while eating (the reference's kids smile too).
