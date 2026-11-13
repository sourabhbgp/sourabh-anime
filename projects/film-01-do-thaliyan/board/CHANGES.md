# Board changes

## Round 1 (2026-11-12): Scene 1 from the director plan

- Shots from `director/OPENING-DIRECTOR.md` (full 2:11 version; hook decided after the full story).
- Codex image gen, one chat (session 01a1cfad-8a85-7e92-a8e4-9fcb42522cb0): anchor 2x2 (`chatgpt/anchor.png`), then
  three 3x2 grids (`gridA/B/C.png`, 6 cuts each). 4 images for 18 frames; quota 0%.
- Split for end states: S1-03b (plates set), S1-14b (smile gone), S1-15b (wide with title space).
- Known drift, ignored on a board: roof is tin in some panels and tiles in others.

## Round 2 (2026-11-12): redrawn in Japanese 2D anime style

- Sourabh: the board must be Japanese 2D anime, not realistic pencil. Same cuts, new chat
  (session 01a1cfb5-1ad2-75d1-95cc-9d51c1db4c6e): `anchor-anime.png`, `gridA/B/C-anime.png`. 4 images, quota 0%.
- Round 1 realistic frames moved to `frames-pencil/` (delete once he confirms).
- Known: S1-14 smile is a wide open grin, the plan asks for a small closed-mouth smile.

## Round 3 (2026-11-12): the house stands alone at the edge of the fields

- Sourabh: the house should be isolated on the fields, no other house nearby (as in the earlier version).
- Same chat: `anchor-alone.png` (new place anchor), `gridD-alone.png` redraws S1-06, S1-08, S1-09, S1-13, S1-15b and
  fixes the S1-14 smile (small, closed mouth). 2 images. Replaced frames kept in `frames-r2/` until he confirms.
- Grid panels came out near-square, not 16:9: fine for the board, ask for 16:9 panels next time.
- Close shots (S1-01 to S1-05, S1-07, S1-10 to S1-12, S1-14b, S1-15, S1-03b) show no neighbours, so they stay.

## Round 4 (2026-11-12): her house at the village edge, top views

- Sourabh: fully isolated is wrong, villagers must pass her door. House now stands apart, one field from the village,
  on the path villagers use to the fields. `anchor-edge.png` + `gridE-edge.png`: S1-06, S1-09 (now a bird's-eye top
  view), S1-11, S1-13, S1-15, S1-15b. 2 images.

## Round 5 (2026-11-12): Amma's face and emotion

- Sourabh: her face did not match the approved portrait, and the sadness was missing; emotion is the priority.
- Face plan written first: `reviews/expressions-s1.md` (thought, brows, eyes, mouth, body per cut; loneliness as her
  resting face). Then `amma-face-master.png` (4 faces from her portrait) and `gridF-faces.png`: S1-02, S1-04, S1-05,
  S1-12, S1-14, S1-14b. 2 images.
- Known: S1-04 face reads younger than the master; S1-14/14b show a neighbour's house behind her (breaks the village-edge
  look). Fix in the next round if he agrees.

## Round 6 (2026-11-12): every Amma frame from her face master

- Sourabh: the small, top-view and far frames still had the old sweet grandmother. `gridG-amma.png` (master attached):
  S1-03, S1-04 (older now), S1-13, S1-14, S1-14b (no neighbour house behind), S1-15; `S1-15b-amma.png` single wide.
  2 images. Now every frame where she appears is drawn from `amma-face-master.png` (S1-08 silhouette, S1-11 feet only).

## Round 7 (2026-11-12): the house sits naturally, last on the lane

- Sourabh: the isolation looked staged (one house, one road to the village). Director's `director/PLACE-ISOLATION.md`:
  last house on the lane after a gap (bamboo, straw stack, a padlocked neighbour house), village roofs cut by the frame,
  passers with their backs turned, no map view. Decisions taken: high three-quarter instead of a map top view, tin roof,
  a far cold street light, river kept out of frame.
- `anchor-lane.png` (morning, night, high three-quarter, her view) and `gridH-lane.png`: S1-06, S1-08, S1-09, S1-13,
  S1-15, S1-15b. 2 images. `anchor-edge.png` deleted.
- Known: S1-11 (from round 4) still shows the village across an open field behind the plate; redraw next round.
- Round 7b: S1-11 redrawn on the lane (`S1-11-lane.png`, 1 image); gridE-edge.png deleted (no frame uses it now).

## Round 8 (2026-11-12): e-konte, 104 panels

- Page: `out/ekonte.html` from `konte.json`; panels in `frames-ek/<cut>-<P>.png` (104 files, all 106 slots filled;
  S1-40-P1 and S1-41-P1 reuse S1-38-P3 and S1-26-P1 by path). Prompts: `chatgpt/jobs-ek3.json` (+ `jobs-ek-wave-*.json`).
- **Method changed mid-round (Sourabh).** First try gave every panel its own camera brief (G02, G03, G04, deleted): the
  plate was already on the mat in panel 1 and plates came and went. Now each grid gets the facts (place, which mat is
  whose, plates only on the verandah mats, Amma = face master, kind hand, no tears), the feeling and the beat in order,
  and the model splits the action into the panels itself. Result: objects hold from panel to panel and the action
  flows; the cost is that the split is not always ours (extra or merged panels), so panels are mapped to ids by hand
  and 20 captions in `konte.json` were rewritten to match what was drawn.
- **Parallel (Sourabh).** After the first 7 grids in the old chat (`01a1cfb5-...`, one after another, about 90 s each),
  the rest ran as separate new chats, up to 6 at once, each with `anchor-lane.png`, `amma-face-master.png` and
  `ek2-G02.png` as the style sample: 13 images in about 6 minutes. Style held across chats.
- **Geography rule (Sourabh, S1-01-P3 and S1-02):** the two mats lie right beside her door; with the plates she only
  steps over the threshold and turns to them, never walks out toward the camera. Redrawn as `ek2-G01b.png`
  (S1-01-P3, S1-02-P1 to P3). The other carry and set panels (S1-03, 04, 05, 06, 16, 17) already follow it.
- Other redraws: S1-18-P3 (the night look back showed an EMPTY plate: `ek2-P18.png`), the hand (`ek2-G06r.png`: it came
  from the door side, now from the post and lane side), the milkman grid (`ek2-G12r.png`: a full plate sat on her mat
  in the morning), the morning faces (G14 had other houses behind her and eyes up, not on the plate: replaced by two
  six-state heads, `ek2-GL.png` low face S1-30 and S1-33, `ek2-GF.png` front face S1-38 and S1-40).
- Images: 23 generated, 18 in use (3 old-method grids and 2 failed grids deleted). Codex weekly limit: 1%.
- Known, left as is (rough board): 101 distinct drawings in the 104 files: S1-19-P3 and S1-29-P4 repeat the drawing
  before them (the model drew fewer door states) and S1-22-P1 is the same drawing as S1-15-P2; S1-23 and S1-24 are on the S1-22 floor camera, not the very close one, and the hand hovers over the lota
  more than the roti; a little steam is still drawn late at night in S1-18-P1/P2 and S1-24; S1-11 has no plate
  corner in her view of the lane; S1-04 P1 has the lota on the left of the plate, S1-03 has it at the mat's top corner;
  the padlocked house sits closer behind her in S1-06 and S1-14 than on the anchor; S1-42-P4 has no title lettering
  (no text on the board); bark marks beside the dog (S1-12-P2) and rooster (S1-27).
- Grids and chats:
  - `ek2-G02` 2172x724 88 s, chat `01a1cfb5-1ad2-75d1-95cc-9d51c1db4c6e`
  - `ek2-G03` 2172x724 84 s, chat `01a1cfb5-1ad2-75d1-95cc-9d51c1db4c6e`
  - `ek2-G04` 2172x724 114 s, chat `01a1cfb5-1ad2-75d1-95cc-9d51c1db4c6e`
  - `ek2-G08` 1672x941 75 s, chat `01a1cfb5-1ad2-75d1-95cc-9d51c1db4c6e`
  - `ek2-G09` 1672x941 88 s, chat `01a1cfb5-1ad2-75d1-95cc-9d51c1db4c6e`
  - `ek2-G01` 2172x724 116 s, chat `01a1cfb5-1ad2-75d1-95cc-9d51c1db4c6e`
  - `ek2-G05` 2172x724 123 s, chat `01a1cfb5-1ad2-75d1-95cc-9d51c1db4c6e`
  - `ek2-G07` 2172x724 69 s, chat `01a1d049-1cef-75f0-bf0c-1d2330fb5dfe`
  - `ek2-G06` 2172x724 76 s, chat `01a1d049-1cef-7733-a87e-fbab9c267430`
  - `ek2-G10` 2172x724 87 s, chat `01a1d049-1cef-7ec0-b206-b5f33ec86473`
  - `ek2-G11` 2172x724 89 s, chat `01a1d049-1cef-7470-b7b1-77d97ec96780`
  - `ek2-G12` (failed, deleted) 2172x724 104 s, chat `01a1d049-1cef-71d2-842d-66b9d03a1cfd`
  - `ek2-G13` 1672x941 107 s, chat `01a1d049-1cef-7f53-a2fa-ad5954c05141`
  - `ek2-G14` (failed, deleted) 1672x941 72 s, chat `01a1d04a-2b2a-73a3-b057-26d33fcc9ed2`
  - `ek2-G01b` 1671x941 72 s, chat `01a1d04a-e3cc-76e2-92ab-f8a12c90f89a`
  - `ek2-P18` 1672x941 79 s, chat `01a1d04a-e3cc-7753-880b-320ea1f6c7e5`
  - `ek2-GL` 2172x724 61 s, chat `01a1d04c-3e5e-7121-82de-cb17dc860f4b`
  - `ek2-G06r` 2172x724 70 s, chat `01a1d04c-3e60-78e2-b17f-5825f78ff680`
  - `ek2-GF` 2172x724 83 s, chat `01a1d04c-3e61-76e1-88f0-be60062d8cc6`
  - `ek2-G12r` 2172x724 83 s, chat `01a1d04c-3e60-7881-916b-21384d843e25`

## Round 9 (2026-11-12): Scene 1 rebuilt with the continuity pipeline, 104 panels

- **Why.** Sourabh deleted every Round 8 board image. All panels were redrawn following `director/CONTINUITY-PROCESS.md`
  (sections 1 to 4): stage sheet, state ledger, clean set masters, one camera and one time span per grid, a text
  pre-flight before any image, a six-question post-check after, one redraw round.
- **One source.** `build_prompts.py` holds the stage facts, the ledger, the camera sentences and every grid, and writes
  `STAGE-SHEET.md`, `LEDGER-S1.md`, `GRIDS-V3.md`, the `ledger` object per cut in `konte.json` and the jobs files
  (`chatgpt/jobs-v3-wave0/1/2.json`, `jobs-v3-redraw1/2.json`). Its checks stop the build on a missing state, a second
  time span in a grid, a wrong panel count, more than 4 attachments or an attachment the prompt tells the model to
  ignore. `crop_v3.py` cuts the grids into 16:9 panels by their white gutters (run it with `.venv-parler/bin/python`).
- **Stage decisions (new).** Door: hinged on the side away from the mats, opens inward (open = plain doorway, ajar =
  gap on the mat side). Mats end to end along the wall; each plate at the end nearest the other mat, her seat the door
  end, his empty seat the post end. Lota full on the wall side of his plate at night, empty and moved to the lane side
  in the morning (the change sits on the S1-25 row). No window in the front wall (the approved house painting has one:
  dropped to avoid a second light). Door open from S1-01 until she shuts it in S1-19, bolted from S1-20, opened in S1-29.
- **Set masters (wave 0).** `chatgpt/set-night.png`, `set-morning.png` (2x2 sheets), cropped to `set/`. The overhead
  panel read as mats hanging on a wall (orchestrator): redrawn as single images `set-night-top.png`,
  `set-morning-top.png` (floor from straight above, threshold at the right, step at the bottom), which replaced
  `set/night-top.png` and `set/morning-top.png`. The overhead camera sentence changed with it.
- **Grid plan.** 39 grids (20 in wave 1, 19 in wave 2) for 104 panels; the 16-grid plan of `EKONTE-S1.md` section 8 is
  void (it mixed cameras and times). Layouts: 1 panel = one 16:9 image, 2 or 3 stacked, or 2x2. No 4x2, so panels are
  larger than in Round 8 (about 810 to 1670 px wide).
- **Captions.** Each panel caption in `konte.json` is now the end state its prompt asked for. This replaces the 20
  Round 8 captions that had been rewritten to fit the deleted drawings; `EKONTE-S1.md` is not edited. S1-31 lost her
  toes at the frame edge (the ledger has her in the doorway). No caption needed remapping after drawing: every grid
  came back with the planned panel count.
- **Attachments.** At most 4 per grid: the set master of that camera, the face sheet where her face shows, a wave 1
  panel only where its state carries over (TOP-N1b, FACE-Nb, HAND-N4b, FACE-LOWb, FACE-FRONTb; S1-37-P1 as the
  milkman's reference for ARRIVE, OTS, POV-M), else a prop-free style sample (dog or rooster panel). Ten later-in-time
  and morning grids are NOT chained to their earlier same-camera panel, because that panel shows a state they must
  not have.
- **Pre-flight** (`reviews/preflight-v3.md`): 28 pass, 11 fail, plus G1. Fixed before drawing: a clean face sheet
  `chatgpt/amma-face-clean.png` (the face master's four heads on plain grey; the master's background had a lit house
  beside her) attached everywhere instead of the master; a per-attachment "how to use it" line instead of one fixed
  sentence; LAP without the face sheet; FACE-Na, LATCH and ARRIVE without the lane master; WIDE-N3b without S1-17-P4;
  SIDE-M with a pull-back sentence instead of the fixed-camera one. Re-check: 39 of 39 pass.
- **Post-check** (`reviews/postcheck-v3.md`): 91 of 104 panels pass, 13 fail in 6 grids, all on space (questions 5
  and 6); no plate, lota, steam, door or face fail. Redraws:
  - S1-04 P1 to P3, S1-07 P1 (two mats drawn on the his-mat camera): regrid `v3-P2-N1-r1` with "ONE mat only".
  - S1-20 P1, P2 (mirrored set): flipped left to right locally, no image.
  - S1-21 P1 (house the wrong way round against the gap): `v3-HIGH-r1`, front master attached (its door is open; the
    prompt says shut, and it came out shut).
  - S1-28 P1, P2 (pump and lived-in house inside the gap): `v3-PUMP-r1` failed again, `v3-PUMP-r2` passes my look
    (camera text rewritten: padlocked house in the foreground, pump beyond it; lane master dropped). One attempt more
    than the one-round rule.
  - S1-34 P1, P2 (the gap drawn on the fields side): `v3-ARRIVE-r1`.
  - S1-42 P3, P4 (pump woman near and big): 2-panel regrid `v3-SIDE-Mb-r1` with S1-42-P2 attached; P1 and P2 stay
    from `v3-SIDE-M`.
- **Images and time.** 51 calls: 6 for the set masters and face sheet (one of them a wasted second run of the night
  sheet), 39 grids, 6 redraws. 45 images in use, 5 failed grids deleted (`v3-P2-N1`, `v3-HIGH`, `v3-PUMP`,
  `v3-PUMP-r1`, `v3-ARRIVE`). Wave 1: 20 grids in 276 s; wave 2: 19 grids in 378 s; both at 6 in parallel. First image
  21:16, last 21:55. Codex weekly limit: 1% before, 3% after.
- **Known, left as is (not post-checked after the redraws; for Sourabh's eye):**
  - S1-42 P3, P4 are not a true full wide: Amma is about a third of the picture height, not 15%, and the milkman
    rides his bicycle there instead of walking it.
  - The lota's place differs by camera: wall side in the overhead and floor shots, post side in the side view and
    front wide (night), so the "lota moved" clue does not read in the morning front views (S1-35, S1-36, S1-42).
  - S1-30, S1-33 (low face, morning): dark background with the bulb glowing, so the morning reads only from the brief.
  - S1-22, S1-26: the bulb is drawn on the wall above his mat. S1-18 is framed like the door camera, not the low one.
    S1-29-P2: the ajar leaf looks as if it swings a little outward. S1-01: his mat runs past the post. S1-10: a far
    street light behind her face. S1-21 is lower than roof height. S1-28: the lived-in house has a tiled roof and a
    lit bulb.
  - S1-42-P4 has no title lettering (no text on the board). S1-40-P1 and S1-41-P1 reuse S1-38-P3 and S1-26-P1.
- Grids and chats:
  - `set-night` 1672x941 70 s, chat `01a1d06e-f1c5-7420-9130-62bd343ec3d5`
  - `set-morning` 1672x941 71 s, chat `01a1d070-27ef-71c3-8617-5c7a3f26d1e9`
  - `set-night-top` 1672x941 45 s, chat `01a1d07b-b2f1-7900-a52e-b7193754ac50`
  - `set-morning-top` 1671x941 48 s, chat `01a1d07c-6099-77a0-b610-d57e52cddf42`
  - `amma-face-clean` 1672x941 52 s, chat `01a1d080-6804-7cf2-84bb-cb9649d6433c`
  - `v3-BULB` 1254x1254 63 s, chat `01a1d083-ca78-7521-92fa-90dcdef14d5d`
  - `v3-P2-N1` (failed, deleted) 1674x940 76 s, chat `01a1d083-ca78-7930-a1f1-6289b753242b`
  - `v3-TOP-N1a` 1672x941 85 s, chat `01a1d083-ca78-72b2-a2e8-ecf63f3f11f3`
  - `v3-SIDE-N1` 1672x941 88 s, chat `01a1d083-ca78-7f91-9f3d-792abc27048c`
  - `v3-LOW-N` 1024x1536 91 s, chat `01a1d083-ca78-7180-96ea-2dc3ddacdb4d`
  - `v3-DOOR-N` 1024x1536 96 s, chat `01a1d083-ca78-7871-a06d-ca389d851665`
  - `v3-LAP` 1024x1536 79 s, chat `01a1d084-bf5f-7c53-ad7c-6a33609dde0f`
  - `v3-DOG` 1672x941 58 s, chat `01a1d085-205c-7a41-b77c-74ac3f275885`
  - `v3-FACE-Na` 1672x941 71 s, chat `01a1d084-f418-79c3-b4aa-de7211edc2d7`
  - `v3-POV-N` 1254x1254 73 s, chat `01a1d085-16e6-7b32-bdbb-9ae2b143aa50`
  - `v3-LATCH` 1254x1254 64 s, chat `01a1d085-42b6-7bc1-ba90-8283fa55994f`
  - `v3-WIDE-N3a` 1672x941 88 s, chat `01a1d085-2d7d-7483-a4a9-b885b6c1a872`
  - `v3-ROOSTER` 1674x940 44 s, chat `01a1d086-094f-7b93-b2e8-1992638ac79f`
  - `v3-HIGH` (failed, deleted) 1672x941 63 s, chat `01a1d085-f33d-7301-b52e-948fd72316b5`
  - `v3-HAND-N4a` 1672x941 62 s, chat `01a1d086-0455-7a00-843f-c656b5fcb34d`
  - `v3-PUMP` (failed, deleted) 1254x1254 65 s, chat `01a1d086-33ac-7fc2-963d-484b2e91cb18`
  - `v3-FACE-LOWa` 1672x941 67 s, chat `01a1d086-3bd8-7f40-b355-04c99cff15f3`
  - `v3-V-FACE` 1674x940 54 s, chat `01a1d086-872b-7591-b605-0b76ee582fad`
  - `v3-FACE-FRONTa` 1024x1536 66 s, chat `01a1d086-b4a7-7130-ac4c-9c782ecc50d7`
  - `v3-WHEEL` 1254x1254 71 s, chat `01a1d086-eacc-73c3-9934-c19b02a37372`
  - `v3-P2-N2` 1254x1254 71 s, chat `01a1d088-7df3-74a0-9313-be7babcc3260`
  - `v3-TOP-N1b` 1254x1254 74 s, chat `01a1d088-7df3-7723-b5d5-bad5eba9ed9d`
  - `v3-FACE-Nb` 1024x1536 79 s, chat `01a1d088-7df2-7e42-97f5-134e665a88a3`
  - `v3-TOP-N3` 1254x1254 84 s, chat `01a1d088-7df2-7653-8424-575429979959`
  - `v3-SIDE-N2` 1672x941 86 s, chat `01a1d088-7df2-7a52-b551-fc1e7249beb6`
  - `v3-LOW-N3` 1024x1536 93 s, chat `01a1d088-7df2-7341-bd0a-b431e5dcdcc5`
  - `v3-P2-N4` 1254x1254 70 s, chat `01a1d089-9eef-73a0-a00c-b323119f9849`
  - `v3-WIDE-N3b` 1672x941 86 s, chat `01a1d089-950d-7150-bc66-f85bd44fd1a4`
  - `v3-HAND-N4b` 1672x940 81 s, chat `01a1d089-b1d7-71e3-8bb8-d4ee60dc7ee4`
  - `v3-TOP-M` 1672x941 67 s, chat `01a1d089-ea4b-7ff2-8abe-547ea50d4609`
  - `v3-DOOR-M` 1672x941 90 s, chat `01a1d089-ccb6-78e0-b206-44c71a1fd92b`
  - `v3-HAND-M` 1672x941 61 s, chat `01a1d08a-b1e0-72c1-995d-24b5373f8819`
  - `v3-ARRIVE` (failed, deleted) 1254x1254 80 s, chat `01a1d08a-ee7d-7010-ba70-7b01f73823ba`
  - `v3-FACE-LOWb` 1254x1254 85 s, chat `01a1d08a-e36a-7ca2-89a0-011cd04e6e9b`
  - `v3-OTS` 1254x1254 97 s, chat `01a1d08a-ef7e-77f3-b615-670c7e1d7235`
  - `v3-POV-M` 1254x1254 87 s, chat `01a1d08b-2d16-7ba1-91f7-be24981e3e93`
  - `v3-P2-M` 1024x1536 192 s, chat `01a1d089-c575-7cb1-a964-a8ec8315bd54`
  - `v3-FACE-FRONTb` 1024x1536 74 s, chat `01a1d08b-9fac-7911-8e88-536bea22d1c2`
  - `v3-SIDE-M` 1672x941 139 s, chat `01a1d08c-25ae-7af0-9a2b-bd5be9d04c9a`
  - `v3-PUMP-r1` (failed, deleted) 1254x1254 60 s, chat `01a1d08f-77d5-7c23-be8a-8a592469dba1`
  - `v3-HIGH-r1` 1674x940 64 s, chat `01a1d08f-77d6-7463-b719-3352a2137f38`
  - `v3-P2-N1-r1` 1672x941 75 s, chat `01a1d08f-77d5-7520-9c7d-bf5ba3c50637`
  - `v3-PUMP-r2` 1254x1254 71 s, chat `01a1d091-322b-7a80-9dbe-5d929c774eed`
  - `v3-ARRIVE-r1` 1254x1254 59 s, chat `01a1d092-faec-7621-b90f-7f7e94edeab6`
  - `v3-SIDE-Mb-r1` 1254x1254 98 s, chat `01a1d092-faeb-7330-ba5c-b6eefd03dbb7`

## Round 10 (2026-11-12): body physics

Sourabh found three body errors the continuity check could not see (it had no body question): S1-03 arms not joined
to her body (top shot), S1-18 head turned about 180 degrees (the plan asked for her face from behind), S1-22 a
floating ghost-like hand. Fix in the prompts, not in more checking:
- `build_prompts.py`: BODY block in every prompt; the stranger's hand now has its forearm and sleeve running back to a
  hidden crouching man; S1-03 shows her bun, shoulder and knees at the right edge; S1-18 turns head and shoulders a
  quarter turn, then her whole body turns on the threshold.
- Post-check question 7 (body possible) added to the same single look.
- Redrawn: TOP-N1a, LOW-N3, P2-N4 (3 grids, 90 s parallel, `jobs-v3-body1.json`). The new S1-03 P1 and P2 had a third
  hand under plate 2; fixed by two single-panel edits (`jobs-v3-body1-fix.json`): plate 2 rests on her lap.
- 5 images, quota still 3%.
- Sourabh: the "plate on her lap" edit read as a plate on her shoulder (from straight above her lap is hidden). Redrawn
  P1 and P2 again (`jobs-v3-body1-fix2.json`): one plate in each hand, plate 2 held low over the floor below her knee.
  Lesson: from a top shot, only write what the camera can see from above.

## Round 11 (2026-11-12): floor levels

Sourabh: in door shots the doorway and Amma sank below the verandah floor (S1-29, S1-36, S1-42). Cause: the stage sheet
never said how high the room floor and doorway sit. Added LEVELS to PLACE (room floor = verandah floor, a hand-high
wooden sill, doorway bottom level with the mats, her feet on it when the doorway bottom shows) and widened the DOOR
camera to show the sill. All 104 panels checked by eye for levels: fails were S1-01 P3, S1-18 P1 to P3, S1-29, S1-36,
S1-42 P1 and P2. Redrawn: DOOR-N, DOOR-M, OTS, LOW-N3 grids, S1-42 P1 and P2 single edits (`jobs-v3-level1.json`,
`jobs-v3-level2.json`). 6 images, quota 3%.
- S1-18 P3 is now a cut-in close-up (face about 40%), `jobs-v3-s18close.json`. Post-check question 8 (floor levels) added.
- S1-29 P3 still had her feet hidden behind the sill (Sourabh caught it; my thumbnail check missed it). Fixed by single edit `jobs-v3-level3.json`.

## Round 12 (2026-11-12): puppet figure, checker v4 fails

- Sourabh: S1-03 Amma looked like a puppet (helmet hair, plain saree, smooth body) and changed size between P1/P2
  and P3/P4. Cause: hands-only grids had no hair or saree text and no face sheet, and P1/P2 were separate edits.
  Fix: AMMA_HANDS now describes any part of her (hair, printed saree, folds, same size in every panel) and every grid
  with a part of her attaches the face sheet as FACE_HAIR (hair and saree only). Redrawn whole grids (one image keeps
  her size): TOP-N1a (S1-03), TOP-N1b (S1-05), TOP-N3 (S1-16) (`jobs-v3-puppet1/2.json`). S1-04, S1-09 passed.
- Checker v4 (`reviews/postcheck-v4.md`): 7 fails fixed by single edits (`jobs-v4-check1.json`, `jobs-v4-check2.json`):
  S1-01 P1 to P3 lota added (P3 twice: first edit added a second step), S1-19 P1 P2 feet on sill and leaf inward,
  S1-29 P2 leaf inward, S1-22 P2 arm from the left picture edge.
- The checker missed the puppet figure and the size jump: question 1 now asks for any PART of a person and the same
  size and clothes across one camera.
- Checker v5 (`reviews/postcheck-v5.md`): 6 fails fixed by single edits (`jobs-v5-check1.json`): S1-01 P2 lota place, S1-03 P3 P4 dark blouse (P4 also his plate at the mat end), S1-09 P1 to P3 floral saree border.
- Checker re-check: 5 of 6 passed; S1-01 P2 second fail (edit squashed the house). Redone from the P1 picture (`jobs-v5-check2.json`): framing now matches P1 and P3.
- Sourabh: S1-29 P2 leaf still read as swinging OUT (checker had it only as a note). Redone from P1: leaf flat in the doorway, hand-wide gap at left (`jobs-v5-check3.json`). Lesson for the checker: a door that reads outward is a fail, not a note.
- Method change (Sourabh): after repeated edits failed, both door cuts were redrawn as ONE image from their approved panel 1 (key frame): S1-29 (`jobs-v5-key.json`), S1-01 (`jobs-v5-key2.json`, second try added 'right jamb visible, leaf behind it'). Same framing in every panel, door inward, feet on sill.

- 2026-11-13 (Sourabh): S1-22 P2 removed (the forearm creeping in from the dark read as haunted). S1-22 is now P1 alone,
  the empty hold on his cold plate, 0.0 to 2.5 s; the hand first appears in S1-23. Sound: the near cricket now stops
  and the sleeve cloth now lands at 67.5 s (S1-23) instead of 66.2 s.
- 2026-11-13 (Sourabh: "make it look very premium, like a movie"): title card rebuilt in `video/s1-ek/build_ek.py`.
  From 130.3 s (the theme's second phrase on the wide) a soft dark veil rises from the bottom; "DO THALIYAN" in ivory
  Didot 96 px, centred in the lower third, resolves from a blur while its tracking slowly closes; a hairline draws out
  and "TWO PLATES" (small italic) follows; the picture sinks to black under the title over the last 1.2 s.
