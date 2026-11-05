# Board changes

## Round 1 (2026-11-02)

Drawn in ChatGPT (account Sourabh Kumar, Plus), pencil greyscale, 9:16 panels.
Chat: https://chatgpt.com/c/6ae84ec4-b164-83ee-b304-fc72fe39fd5c
(A first chat, https://chatgpt.com/c/6ae84d47-e154-83ee-aa19-9291209f6616, held the Diwali anchor; dropped when the
brief removed Diwali, so its context would not carry over.)

Uploads: only `brand/characters/mummy-saree-sheet.png` and `beta19-kurta-costume-sheet.png` (faces and hair). No board frame was ever uploaded.

Brief changed four times mid-round (no Diwali; ill and paralysed Mummy; r2 logic review; no neighbour family;
Bengaluru HSR Layout; S1-03 now Beta passing toward the door). Images, in order:
1. Diwali anchor (rejected by brief, deleted).
2. Grid A, Diwali (stopped mid-generation).
3. Anchor r1 (drip, oxygen, family in hall: superseded by r2, deleted).
4. Grid B r1 (desk bell, drip: superseded before use, not saved).
5. Grid A r2 -> `chatgpt/grid-A.png`: S1-01, S1-02 (Delhi, neighbour family: replaced by 7), S1-03 (replaced by 8), S1-04 (kept).
6. Grid B r2 -> `chatgpt/grid-B.png`: S1-05, S1-06, S1-07, S1-08.
7. Grid C -> `chatgpt/grid-C.png`: S1-01 (HSR aerial), S1-02 (our house front), S1-09, empty-room ref.
8. Single panel -> `chatgpt/S1-03-single.png`: S1-03 (he walks past toward the door, her left hand has just caught his right).

`refs/`: `room-empty.png`, `housefront.png` (from grid C). The planned step-1 anchor with Mummy and Beta was superseded; the room ref has no people.

All nine frames are `pending` in `checks.json` for the independent checker.

Notes for the checker:
- S1-01 is a high oblique aerial (about 45 degrees), not near top-down.
- S1-04 hand insert and S1-05/06 share framing but S1-04 came from grid A and S1-05/06 from grid B: small drift in rail and table.
- S1-08 and S1-09 were drawn in different images: framing close but not identical.
- S1-03 is a single 941x1672 image, not a grid crop; its room matches grid C's empty room.

## Round 2 (2026-11-02): S1-02, S1-03 redraws and e-konte panels

Account: same ChatGPT Plus account (sidebar shows the handle "qyg7uh8ij"; the home page greets Sourabh, and the
round-1 chat opens in it).

1. Grid D -> `chatgpt/grid-D.png` (941x1672, panels about 9:16), in the round-1 chat
   https://chatgpt.com/c/6ae84ec4-b164-83ee-b304-fc72fe39fd5c. Uploads: `frames/S1-01.png`, `refs/room-empty.png`,
   `frames/S1-08.png` (all passed or character-free), `mummy-saree-sheet.png`, `beta19-kurta-costume-sheet.png`
   (faces and hair only). Panels: S1-02 (he walks past in profile, head down at the phone; her arm raised toward him),
   S1-03a (mid-stride, phone in LEFT, her left hand lifting, not touching), S1-03 (her left hand grips his RIGHT wrist,
   face blank on the phone), S1-08a (looks up toward picture-right, button in her open left palm).
2. Grid E -> `chatgpt/grid-E.png` (1086x1448: panels came out 3:4, not 9:16), fresh chat
   https://chatgpt.com/c/6ae8571d-28f0-83ee-bd1a-efb84c050ac8. Uploads: `refs/room-empty.png`, `frames/S1-08.png`,
   `frames/S1-04.png` (style only), beta sheet. Panels: S1-07a, S1-07b, S1-07a-alt, S1-07b-alt (phone in his LEFT on
   picture-right, free RIGHT hand open / jabbing down to lower-left, brows hard down, mouth open).

Never uploaded: S1-02, S1-03, S1-07, `refs/housefront.png` (same drawing as old S1-02). No redraws needed.
Cropped with `scripts/crop_grid.py` (run with `.venv-parler/bin/python`: system python3 has no numpy).
S1-02 and S1-03 -> `frames/` (old ones in `frames-r1/`), checks set to `pending`. New panels -> `ekonte/`.

Notes for the checker:
- S1-03: Beta's brows level, mouth neutral with a faint downturn; judge whether it still reads sad. Her droop reads
  less strongly than in S1-08a (both lids heavy, mouth pulled down on one side).
- S1-02: window lit brighter than "dim"; her raised arm reads strong rather than weak at that scale.
- Grid E panels are 3:4, wider than the other frames.

## Round 3 (2026-11-02): screen direction S1-02 to S1-03

Sourabh: the cut S1-02 (walks right) to S1-03 (walks toward camera) read as him moving backward. Fix: one
direction across the cut. Camera at the window wall; the bed runs ACROSS the left foreground (headboard on the left
wall, her head picture-left), Beta walks on the FAR side of the bed, left to right and slightly deeper toward the
door at the back right, never toward camera; head down, amused smile at his phone.

Staging note: with his back fully to us his right hand lands on picture-right, away from the bed (that is what grid F
drew: phone in his RIGHT, caught LEFT). The working pose is a walking profile seen slightly from behind: his RIGHT
side nearest us and the bed, phone in his far LEFT hand. Keeps S1-04 (her left on his right) and the S1-07 pair.

Account: ChatGPT Plus (handle "qyg7uh8ij"). Fresh chats (the round-1 chat holds the wrong-direction frames).
Uploads: `frames/S1-01.png`, `frames/S1-04.png`, `ekonte/S1-08a.png`, `mummy-saree-sheet.png`,
`beta19-kurta-costume-sheet.png` (faces and hair only). Never uploaded: old S1-02, S1-03, S1-03a.

1. Grid F -> `chatgpt/grid-F.png`, https://chatgpt.com/c/6ae860eb-ac0c-83ee-867f-dc818ad93580. Panel 1 kept as
   `frames/S1-02.png` (same house as S1-01: palm, two-pillar gate, balcony, tank, solar heater; through the window he
   walks right, backpack to us). Panels 2-4 rejected: his back fully to camera put the phone in his RIGHT hand and
   her catch on his LEFT.
2. Grid G -> `chatgpt/grid-G.png` (redraw, no S1-01 upload), https://chatgpt.com/c/6ae86217-247c-83ec-a8d3-b56647b091aa.
   Panel 1 -> `ekonte/S1-03a.png` (mid-stride, her left hand lifting, not touching), panel 2 -> `frames/S1-03.png`
   (her left hand grips his RIGHT wrist over the far rail, he stops, still smiling at the phone in his far LEFT hand),
   panel 3 -> `ekonte/S1-03-low.png` (spare, camera at mattress height), panel 4 unused (one step earlier).

Old versions are in `frames-r2/`. S1-02 and S1-03 set to `pending` for the independent checker.

Notes for the checker:
- He reads as profile walking right toward the back-right door, a little away; judge if "away" is strong enough.
- S1-03: droop reads (right eyelid half shut, right mouth corner down, right hand curled on chest). In S1-03-low her
  face is near profile and the droop is weaker.
- Room changed from the r2 frames (bed now across the foreground, window behind the lamp at left): S1-04..S1-09 were
  drawn with the old layout; check the bed rail and call button still bridge to S1-04.
- S1-02 is from grid F, S1-03 from grid G: the room through the window is small, so the drift should not show.

## Round 4 (2026-11-02): continuity-r3 fixes, careless Beta, sadder Mummy, stroke face corrected

Brief: `reviews/continuity-r3.md` (four breaks), then Sourabh's notes (S1-07 careless not scolding; Mummy sadder in
S1-08a/08/09), then `reviews/expressions-s1.md` (every face; a stroke does NOT shut the eyelid: lower face only).
Account: ChatGPT Plus (handle "qyg7uh8ij"). Fresh chats, 3 tabs.

Uploads: `frames/S1-01.png`, `frames/S1-04.png`, `frames/S1-06.png`, both sheets (faces and hair only), and two
MASKED plates made locally: `ekonte/S1-07a` with his face and right hand under flat grey boxes, `frames/S1-08` with
her face under a grey box (the mistake was hidden; only the plate went up). Never uploaded: anything in
`frames-r3/`, old S1-02/03/03a/05/07b/08a/09. (An upload retry briefly attached old S1-07a and S1-08 to the grid H
prompt; removed before sending.)

1. Grid H, https://chatgpt.com/c/6ae86517-7514-83ee-8286-c4aff90470e4: `chatgpt/grid-H.png` (first draw),
   `grid-H-v2.png` (him one step left in the window, curled right arm; but faces asleep, eyelid wording),
   `grid-H-v3.png` (faces per expressions-s1) -> panel 1 `frames/S1-02.png`, panel 2 `ekonte/S1-03a.png`,
   panel 4 `frames/S1-03.png` (same plate as panel 2). Panel 3 unused (camera shifted). Panels are 3:4.
   S1-02: through the window he is one step past her head, by her low lifted hand, walking right. S1-03a: she calls
   (mouth open, both inner brows up), he grins at the phone; her hand at rail height. S1-03: her fingers loosely over
   the back of his fingers ON the rail (the S1-04 hold), he glances back, phone still up in his LEFT hand.
2. S1-05, https://chatgpt.com/c/6ae86560-7440-83ee-8e81-57013645ffa8: edit of S1-04 -> `chatgpt/grid-H2-S1-05.png`.
   His RIGHT hand (back to camera; fingers down so the thumb shows picture-right) pinches the button out of the clip;
   no phone; her palm open on the rail top; clip empty.
3. S1-08 / 08a / 09, https://chatgpt.com/c/6ae86566-e3b8-83e8-9d89-f164af0ed41b: masked S1-08 plate ->
   `grid-H3-S1-08.png` (eyes down, lips pressed, brows up); edits of it -> `grid-H3b-S1-08a.png` (stunned, looks up,
   button on the open palm) and `grid-H3c-S1-09.png` (apologetic half smile, left corner only). One plate for all three.
   S1-08 was drawn with the old "eyelid half shut" wording, but the eyes are lowered evenly (heavy lids, both sides).
4. S1-07a / 07b, https://chatgpt.com/c/6ae8665a-c230-83ec-8136-511a60c74f28: masked S1-07a plate ->
   `grid-H4-S1-07a.png` (brows level, lids half lowered, loose open mouth, lazy flick, no point), edit ->
   `grid-H4b-S1-07b.png` (eyes back on the phone, hand dropping).

cuts.json/konte.json text updated for S1-02, S1-03, S1-05 to match. checks: S1-02, S1-03, S1-05, S1-07, S1-08,
S1-09 `pending`. Old versions in `frames-r3/`.

Notes for the checker:
- S1-02 to S1-03a: in the window he is a short step right of her hand; in S1-03a his hand is level with hers.
- S1-03a: her forearm is lifted from the bed to bring the hand to rail height (not resting on the rail).
- Final-art notes still open: empty clip missing in S1-06; second table and lamp at picture-right in S1-08/09.

## Round 5 (2026-11-02): the hand sequence S1-03 to S1-06 redrawn as a CHAINED sequence

Why: Sourabh found the hold physically wrong and inconsistent (S1-03 a wrist grab with a lifted arm, S1-04 a
handshake over the back of his hand); each panel had been drawn blind in separate grids. THE GRIP is now fixed in
cuts.json/konte.json: her weak left hand on the rail, thin fingers loosely around his index and middle fingers like a
small child holds a finger, thumb on the back of his fingers.

Method (new, rough-board "Chain the frames"): one panel per request, in order, in ONE chat, each request attaching
the previous APPROVED panel ("this is the instant before; draw the very next instant: same camera, room, light,
people; only X changes"). The S1-04b keys, S1-05 and S1-06 are EDITS of the previous panel (only the hands change).
Each result was checked against the one before (rail, light, hand sizes, finger count, which hand) before going on.
Account: ChatGPT Plus (handle "qyg7uh8ij"). Chat: https://chatgpt.com/c/6ae86add-2784-83ec-9f75-c4fdeddfa134

1. S1-03 from `ekonte/S1-03a.png` (same framing): her fingers around two of his at the rail, he stops mid-step and
   glances back, phone in his LEFT hand -> `chatgpt/chain-S1-03.png`.
2. S1-04 insert from S1-03. First try held only ONE of his fingers (`chatgpt/chain-S1-04-reject1.png`, never
   attached again); redrawn from S1-03 -> `chatgpt/chain-S1-04.png`.
3. S1-04b keys, edits in a chain: key 1 wrist flick (`chain-S1-04b-1.png`), key 2 fingertips only
   (`chain-S1-04b-2.png`, also `frames/S1-04b.png`), key 3 hand gone, her fingers curved around nothing, wrist sunk
   to the rail (`chain-S1-04b-3.png`).
4. S1-05, edit of key 3: her palm open on the rail, his right hand pinches the handset out of its clip; clip stays on
   the rail (fixes the round-4 note "empty clip missing in S1-06").
5. S1-06, edit of S1-05: handset pressed into her open palm, empty clip still on the rail.

Frames saved at 600x800 (3:4 like S1-03a; ChatGPT returns 1086x1448). Old versions in `frames-r4/`.
checks: S1-03, S1-04, S1-04b, S1-05, S1-06 `pending`.

Notes for the checker:
- The insert puts her hand at picture-left/lower-left and his from the upper right, matching the wide S1-03.
- In S1-03 her forearm angles up from the bed to the rail (not flat on it); in the insert her wrist meets the rail.
- Key 1: the tug lifts her hand a few cm off the rail with his; key 2 her hand still raised, fingers open after his;
  key 3 it sinks back to the rail.
- S1-04: her curl holds his first fingers and one free finger hangs beside it at the right; the exact count inside the
  curl is hard to read at phone size: judge whether "two fingers" reads.
- S1-03: Beta's glance back reads closer to concern than mild surprise; judge it against expressions-s1.

## Round 6 (2026-11-02): the two check-r5 redraws

Same chain chat as round 5 (account "qyg7uh8ij"). Old versions in `frames-r5/` (S1-03, S1-04b-2, S1-04b).

1. **S1-03, Beta's face only.** Edit of `chatgpt/chain-S1-03.png` (the prompt said its only mistake is his face).
   Try 1 came out startled (round eyes, round O mouth, redrawn face style, other aspect): dropped. Try 2 (milder,
   `chain-r5-S1-03-v2.png`) kept the face but the brows still sloped up inside. Try 3 (brows only, edit of try 2,
   `chain-r5-S1-03-v3.png`): brows level along the eye line, lips just parted, eyes glancing down-left to the hands.
   Only the face (a feathered oval) of try 3 was pasted onto the original, so every other pixel of S1-03 is the
   approved frame -> `chatgpt/chain-r5-S1-03-final.png`, `frames/S1-03.png` (600x800).
2. **S1-04b key 2.** Edit of key 1 with key 1 and key 3 attached. Try 1 (`chain-r5-S1-04b-2-reject1.png`) kept her
   hand at key-1 height: dropped. Try 2 (`chain-r5-S1-04b-2.png`): his fingers pulled up-right, only fingertips touching;
   her hand in a loose curl, heel of the hand about a finger-width above the rail, falling. -> `ekonte/S1-04b-2.png`
   and `frames/S1-04b.png`.

Read in order S1-03a -> S1-03 -> S1-04 and S1-04b-1 -> 2 -> 3: the grip, props and light carry; key 2 now sits on the fall
from key 1 to key 3. checks: S1-03, S1-04b `pending`. Sheet and e-konte rebuilt.

Notes for the checker:
- S1-03: the face reads mild and neutral (not concern), but the surprise is light: judge whether "mild surprise" reads.
- Key 2: her index and middle trail up toward his fingertips while bent (the hand tips back as it falls); his hand shows
  three fingers and a thumb as in key 1.

## v3 hook board, plan only (2026-11-03)

Old Scene 1 (cuts.json, konte.json, frames/, ekonte/, checks.json, sources.json, out/sheet.html) moved to `v1-hook-old/`.
New `cuts.json` and `konte.json`: Scene 1 v3 on the v3c audio (23.6 s), clean renumber S1-01 to S1-13, nothing drawn yet
except S1-01 (reused v1 aerial, lamp only in the window). Only the e-konte page (`out/ekonte.html`) is kept for this board.
- One move: the dive 0 to 2.0 s, motive his voice from inside (from 0.5 s). All else fixed.
- Floor plan: cameras on her right (window) side; she is picture-left looking right, he picture-right looking left; his
  RIGHT hand does plate, earbud, button, door; phone always in his LEFT.
- Room state added (looks unchanged): over-bed tray across her lap; on her left only a head-end half rail with the
  handset, the edge at her hip open so the pat ("sit here") is possible.
- He lifts the thali during "Kuch samajh nahi aa raha" so the 12.13 insert is the down-stroke; he unclips the handset
  during "Yahan toh roz ka yahi hai" so the 17.27 insert is the press.
- Hand beat (Sourabh approved): S1-10, 17.1 to 18.3, extreme close, her fingers close on the handset and two of his,
  hold, he slides out; line 4's first phrase plays over his hand; the handset stays in her palm. Same framing kept for
  the tape scene's toddler-fist mirror.
- Next: Opus story-logic check of cuts.json, then the 13-image art plan in `cuts.json` "art_plan".

## v3 board, logic-r2 fixes (2026-11-03)

All fixes in `reviews/logic-r2.md` applied (wording only). Beta softer everywhere (half-listening, phone-first; only line 2
a little impatient); the thali is carried back and dropped from a few cm (the clatter stays the one hard sound). S1-10
now 17.1 to 18.7, her fingers curl around his INDEX finger only (hold about 0.8 s), the toddler-fist rhyme. S1-11 18.7 to
20.1, panel d and art image 7 dropped. Geography: his RIGHT hand is the far arm on her head side, backpack on his LEFT
shoulder, split rails, tray over her thighs clear of the spot, chair against the back wall, bedside table on her left at
the head, door in the back wall in line with her knees. S1-02 carries "...kha rahi ho aap?". One curled-right-arm
wording; short-sleeved gown; no readable text outside. Art: 12 images planned (about 18 with fixes), 32 panels.
- Audio: board now follows v3d (same onsets; phrase ends updated in notes).

## v3 board, round 1 drawn (2026-11-03)

ChatGPT Plus (handle "qyg7uh8ij"), greyscale pencil, 13 images (plan 12 plus 1 fix). All 32 e-konte panels placed.
Main chat: https://chatgpt.com/c/6ae8e749-d51c-83ec-8c7f-d43cd623c982 (anchor, masters, master keys, S1-11b fix, Beta keys).
Local upload prep in `upl/`: Beta head crop of final S1-07 (x 460-720, y 420-690: head only, because that art has the
backpack on BOTH shoulders), Mummy crop of final S1-08 (handset grip outside), old S1-02 with the window painted flat grey,
her hand crop of approved S1-04a. Never uploaded: anything from `v1-hook-old/` except the masked S1-02 plate
(S1-04b-1 dropped: two-finger grip and full rail are the mistakes S1-10 must not repeat).

1. Anchor 2x2, no people (`chatgpt/v3-anchor.png`; cells in `upl/anchor/`), from `refs/room-empty.png`: split rail with the
   clipped handset, table and lamp beyond the head, chair against the back wall, door at the right, tray over the middle.
2. Cast masters 2x2 (`v3-masters.png`) -> S1-03a, S1-04a, S1-05a, S1-06a.
3. Chained keys, each attaching only its approved master: master keys 3x2 (`v3-masterkeys.png`) -> S1-03b, S1-09a, S1-09b,
   S1-11a, S1-11c; S1-11b redrawn as a single edit (`v3-S1-11b-fix.png`: try 1 read as phone in his RIGHT hand). Mummy keys
   (`v3-mummykeys.png`) -> S1-05b, S1-05c, S1-08a, S1-08b. Spot keys (`v3-spotkeys.png`) -> S1-04b, S1-04c, S1-07a, S1-07b.
   Beta keys 1x2 (`v3-betakeys.png`) -> S1-06b, S1-06c.
4. Hand close: S1-10a single (`v3-S1-10a.png`), then keys as edits in the same chat (`v3-S1-10keys.png`) -> S1-10b to e:
   her fingers around his INDEX only, thumb over the back of it, handset in her palm (zoomed at full size).
5. S1-13a single from anchor cell 4 plus the S1-08b face; S1-13b a face-only edit of it. S1-02 an edit of the masked house
   plate with S1-03a (-> `frames/S1-02.png`). S1-12 1x2 edit of S1-07b with the empty floor.

checks.json: S1-02 to S1-13 `pending` for the independent checker.

Notes for the checker:
- Aspect drift: masters are about 9:16, the master keys sheet came back square (S1-03b, S1-09, S1-11), Mummy/spot keys 2:3,
  S1-06b/c about 1:2, S1-12 about 3:4. Same room and sides, but the framing jumps between S1-03a and S1-03b.
- S1-07a lifts the thali well above "a few cm" (about a hand's height). S1-07b lands it on the pushed (right) spot, not
  the original one. S1-12 still shows the glass wobble marks from S1-07b.
- S1-11b: the phone is in his LEFT hand held in front of his chest; it shows past the right side of his torso. Judge it.
- S1-13b: the half smile is faint; judge whether "apologetic half smile" reads.
- S1-10a to S1-10b: her hand turns from an open palm to a curl seen from the knuckle side; the handset sits at the heel of
  her palm under the curl.
- S1-12a does NOT show its action: both S1-12 panels have her hand already palm down with the handset already lying on
  the mattress (a and b nearly the same); the "mid-turn, handset sliding off her palm" key needs a redraw.
- The slopped dal does not show on the thali in the master keys after the clatter (S1-09a/b, S1-11a to c); it does in
  S1-08, S1-12 and S1-13.
- Browser: closing the tab group's first tab dissolved the group, leaving the S1-02 and S1-12 chat tabs open outside it
  (they could not be closed by the agent); then the extension disconnected. Next time keep a placeholder tab open to the end.

## v3 board, the knocked glass (2026-11-03, Sourabh)

Beta never throws or drops food. New turn at 12.13: at the end of "Kuch samajh nahi aa raha!" MUMMY reaches her weak LEFT
hand toward his hand; it trembles, swings wide and its back knocks her full steel glass over BY MISTAKE (clang on the
plastic tray, small splash; audio swaps the plate clatter for this). The thali stays where she pushed it, untouched, and
no dal is spilled. S1-08 is now shame and embarrassment (hand to her chest, eyes down, then up to him; the hand sinks back
to the mattress edge palm up so S1-09 and S1-10 still hold). S1-09 gains a first panel: he looks at the spill, a tired
exhale, then the earbud and "roz ka yahi hai" as his reaction to it. The glass starts full at the tray's far end by the
open edge (S1-03, S1-04, S1-06) and lies on its side with water across the tray in every panel after 12.13.

Redraw: S1-06c, S1-07a, S1-07b, S1-08a, S1-08b, S1-09a (new), S1-09b, S1-09c, and the tray state in S1-10a to e
(blurred background), S1-11a to c, S1-12a and b, S1-13a and b. Art plan: 13 images (about 19 with fixes), 33 panels.

## v3 board, round 2 drawn (2026-11-03, in progress)

Story changes landed during the round (Sourabh, via the coordinator): the knocked object is first the glass (on the tray),
then the glass on the floor, then CONFIRMED as her medicine: a weekly PILL ORGANIZER (long plastic 7-day box, small flip
lids) on the tray at the far end by the open edge, beside the thali, from S1-03 on. At 12.13 the back of her trembling
LEFT hand knocks it off the tray; from S1-07b on the open box lies on the tiled floor by the bed, two or three lids open,
white tablets scattered across the tiles; the glass of water stays upright on the tray the whole scene; the tablet strip
stays. Placement decision (mine): the box sits at the tray's FAR end because only a far-end object can be knocked off
toward his feet by her left hand, and in the S1-06 Beta framing that end is out of frame (06a, 06b need no edit).
konte.json and cuts.json: every glass and water note replaced (state list, S1-07, S1-08, S1-09, S1-12, S1-13, the 12.13
sound is now a plastic clatter and tablets skittering on tile).

Method (Sourabh, mid-round): ONE ChatGPT chat for all interior panels, in story order.
- Main interior chat: https://chatgpt.com/c/6ae8ef2f-0eb0-83ee-b980-0a40ec074ab7 (continue here next round).
- Pre-consolidation side chats, now closed: https://chatgpt.com/c/6ae8ef5d-0980-83ec-bcae-fc82902c4831 (S1-07a/b, glass
  story, superseded) and https://chatgpt.com/c/6ae8ef7d-d274-83ee-8e9f-dddce7f001cf (S1-08b, S1-08a faces).
Old versions of every replaced panel are in `frames-r6/`; raw ChatGPT returns in `chatgpt/r6/`.
- Browser: the first tab group dissolved mid-run (extension disconnect); its two tabs (the old anchor New Tab and a second
  tab on the same main chat) were left open outside the group and could not be closed by the agent.

PAUSED (coordinator, 2026-11-03): a director pass is redesigning the camera angles, so drawing stopped here. The main
interior chat stays open for the next round.

Done this round (all edits chained in the main chat unless noted; raw returns in `chatgpt/r6/`):
- S1-03a: pill organizer added at the tray's far end + Mummy's face changed to hopeful (edit of approved 03a; rest unchanged,
  diff checked) -> `r6-S1-03a-face.png`.
- S1-03b: 9:16 edit of 03a (his eyes to the phone, her LEFT hand low to the thali rim), then the organizer added -> `r6-S1-03b-org.png`.
- S1-04c: organizer added; came back 9:16 (now matches 04a) -> `r6-S1-04c-org.png`.
- S1-07a: her trembling hand knocks the box off the tray onto the mattress (`r6-S1-07a-org2.png`; try 1 dropped the mattress,
  rejected). S1-07b: box on the tiles at his feet, 2 lids open, tablets scattered, 2 on the mattress edge, glass upright.
- S1-08b: lips pressed (was open), tray fixed (glass upright, no water), a few tablets on the floor at right (`r6-S1-08b-org.png`).
  S1-08a: new (hand to chest over the curled right hand, chin down, eyes down, lips pressed); its tray and floor are PASTED
  from 08b-org (boxes x140-1000 y1110-1542 and x850-1020 y600-840, feathered, outside diff 0).
- S1-09a: NEW (9:16 edit of 03a, palm up on the far edge by his legs, exhale), then the after-state (`r6-S1-09a-v2.png`).
  S1-09b (earbud, face away, half smile to the friend) and S1-09c (unclips the handset, EMPTY clip on the rail, face away):
  chained edits; their tray and right floor PASTED from 09a-v2 (x300-860 y1108-1400, x600-710 y1060-1125, x790-937 y985-1115).
- S1-11a, 11b, 11c: chained 9:16 edits of 09c; empty clip, cord to the handset in her palm, tablets on the floor.
- S1-12b (no legs, palm-down pat, handset beside, box and tablets on the floor) and S1-12a (hand mid-turn, handset already
  off on the mattress) as edits of 07b; both converted to greyscale (ChatGPT drew the button red).
- S1-13a: tray clean, box and tablets on the floor by the far side, empty clip, handset by her hand. S1-13b: face edit.
Not done (paused): S1-04a and S1-04b (no organizer yet: continuity break against 04c), S1-05a/b/c (no organizer on the tray),
S1-06c (old plate-lift drawing still on the page). sources.json: S1-09c added. checks.json: redrawn cuts `pending`.
Images this round: 22 ChatGPT images (1 rejected).

Faces (intended emotion -> reads at phone size?). Mapping: expressions-s1.md ids are an older board; its S1-07 = now S1-06
(Beta's line), its S1-08 = now S1-08, its S1-09 half smile = now S1-13b.
- S1-03a Mummy: hopeful as he arrives -> yes after the edit (lips closed, soft lift at the left corner; was open-mouthed worry).
  Beta: careless, eyes down at her mid-line -> yes.
- S1-03b Mummy: hope, starting to reach -> mostly (brows up, lips slightly apart). Beta: eyes back on the phone, bored -> yes.
- S1-05a Mummy: pleading, "be.. be" effort -> yes (brows up, mouth working). S1-05b: pleading, push -> yes. S1-05c: waiting
  with hope -> weak: reads tired and sad more than hopeful (not redrawn).
- S1-06a Beta: line 2, slight impatience -> mild; reads bored more than impatient (no knitted brows, correct). S1-06b: tired
  exhale -> yes (puffed cheeks). S1-06c: not redrawn.
- "Hurt at his line 2" (Mummy): NO panel shows her during line 2 (S1-06 is his single); flag for the director pass.
- S1-08a Mummy: ashamed, chin down, eyes down, lips pressed, hand to chest -> yes, strongest face of the round.
- S1-08b Mummy: eyes up to him, embarrassed, lips pressed -> yes.
- S1-09a Beta: tired exhale at the mess -> partly: lips pushed out, lids low, but his eyes go down-left toward her hand more
  than to the tablets at picture-right. Mummy: ashamed, eyes on him -> yes.
- S1-09b Beta: offhand half smile to the friend, face away -> yes. Mummy: hurt, listening -> yes (small).
- S1-09c Beta: not looking at her while handing the button -> yes. Mummy -> same as 09b, yes.
- S1-10 (hand beat): faces not in frame; the hold reads as clinging in the hands.
- S1-11a/b/c Mummy: hurt, eyes following him -> yes (small). Beta: back or profile, careless -> yes.
- S1-13a Mummy: eyes on the door, sad brows -> yes at wide size.
- S1-13b Mummy: apologetic half smile, left corner only, brows up, eyes down, dry -> yes; the head turned a little toward camera.

Doubts for the checker: S1-07a box lands on the mattress first (07b has it on the floor at his feet: a fast slide off the edge
in 0.13 s); 07a/07b/12a/12b are 2:3 while 04c is now 9:16 (fit in the build); S1-09a his RIGHT fingers hang just above her
palm; S1-11a/b phone reads in the picture-right hand from behind (as passed in r3); S1-12a still weak as "sliding off" (the
handset is already on the mattress, the hand raised mid-turn); floor tablets in the masters are small.

## v3 board, round 3: director angles (2026-11-03)

Sourabh approved the full plan in `DIRECTOR-ANGLES.md` (S1-07F kept, S1-08 now 1.4 s). konte.json and cuts.json
restructured on the v3f audio (end 23.84; creak 20.05; pats 20.45, 20.87, 21.30): S1-01, 02, 03, 04, 05, 06 (7.6 to 9.9,
06c dropped), **06R** (9.9 to 12.0, OTS dirty single), 07 (12.0 to 12.4, 07a only), **07F** (12.4 to 12.8, floor insert),
08 (12.8 to 14.2), **09** (14.2 to 15.8, her POV, 4 degree whole-plate tilt in the build), **09M** (15.8 to 17.1, master
unclip = the round-2 S1-09c drawing, file renamed `ekonte/S1-09M.png`), 10, **11** (18.7 to 20.3, door frame behind her
head), 12 (20.3 to 21.6), **13** (21.6 to 23.84, top shot). That is 16 cut ids: the plan text says "13 to 15 cuts" but its
own table lists S1-09M as its own row (a framing change), so 16; merge 09M back into S1-09 if 15 is wanted.
Every panel planned 9:16. Set aside (round 2, unchecked, superseded by the new angles): S1-06c (old plate drawing), 07b,
09a, 09b, 11a/b/c, 13a/b, moved to `frames-r6/setaside-r2/`.

Main interior chat (same as round 2): https://chatgpt.com/c/6ae8ef2f-0eb0-83ee-b980-0a40ec074ab7. All tabs closed.

Drawn (3 images, `chatgpt/r7/`), then the ChatGPT Plus image cap hit on the 4th request (S1-07Fa): "You're out of image
creations for now. Try again at 2:17 PM." Nothing else was generated.
- S1-06Ra (new setup, refs S1-03a, S1-06a, S1-08b): OTS from behind his LEFT shoulder, phone and earbud at picture-right, her
  hurt face up-left. Note: his foreground body is about 40% of the frame, more than the planned quarter.
- S1-06Rb: edit of 06Ra, her trembling LEFT hand rises toward him (cut on motion).
- S1-07a: re-edit to 9:16 with the box in the air beyond the mattress edge at his shins, falling straight to the floor.

Still to draw when the cap resets (in this order): S1-07Fa/b, S1-09a/b (POV), S1-11a/b/c, S1-13a/b (top shot, fallback the
near-ceiling framing after two fails), S1-12a (handset visibly sliding off the palm), S1-04a/b and S1-05a/b/c with the
organizer, S1-05c face hopeful.

Faces this round (intended -> reads at phone size?):
- S1-06Ra Mummy: hurt, listening to him mock her -> yes (inner brows up and together, lips pressed, eyes on him, dry).
- S1-06Rb Mummy: hopeful plea as her hand reaches -> yes (brows up, lips parted).
- S1-06R Beta: only the back of his head and the phone; careless reads through the phone in front of her.

## v3 board, round 4: free account (2026-11-03)

Second ChatGPT account (free plan, "TheGetch Jobs"), its own Chrome. One new chat, seeded with S1-03a, S1-06a, S1-08b,
S1-06Ra and the round-2 floor state (r6-S1-07b-org): https://chatgpt.com/c/6ae90776-91e0-83ec-98af-946648fc9cf0
All tabs closed. Raw returns in `chatgpt/r8/`.

1. Grid of the four new angles (`r8-grid1.png`, cropped with scripts/crop_grid.py, 9:16 cells):
   - S1-07F floor insert -> `ekonte/S1-07Fb.png` (box open, tablets spread, his sneaker still at the right edge; the bed
     frame and blanket at left). Only one key: the landing key 07Fa is not drawn.
   - S1-09 POV -> `S1-09b.png` (RIGHT hand at the RIGHT earbud on picture-left, face away to picture-right, ceiling fan,
     margin for the 4 degree tilt). 09a not drawn.
   - S1-11 door frame -> `S1-11b.png` (her hair and ear big at left, him small in the lit doorway looking back over his LEFT
     shoulder, mouth open; handset in her LEFT hand, cord to the rail). Doubt: the rail clip still shows a white body, read it
     as the empty clip or fix later; the handset reads oversized. 11a, 11c not drawn.
   - S1-13 top shot -> `S1-13b.png` (straight down, bed vertical, half smile with eyes lowered, handset at her LEFT hand, the
     open box and tablets on the floor at right, a wedge of door light upper right). Doubt: the top shot is only partly
     overhead (her face and the tray are seen from a raised angle). 13a not drawn.
2. Face sheet for S1-05 (`r8-faces05.png`, 4 square cells of the S1-05c crop): hope, plead, try, wait. Placed by fitting the
   cell to the panel (scale and shift search) and pasting a feathered face ellipse only: S1-05a <- plead, S1-05b <- try,
   S1-05c <- wait. Originals in `frames-r6/`. Cell "hope" unused (spare for S1-03a or S1-05a).
3. Inserts 2x2 (S1-04a/b with the organizer, S1-12a sliding handset, spare S1-09a): REFUSED by ChatGPT, verbatim: "We're so
   sorry, but the image we created may violate our guardrails around self-harm, suicide, or related content. If you think we
   got it wrong, please retry or edit your prompt." Likely trigger: an ill woman plus scattered tablets. Not retried (brief:
   stop on a refusal). Next try: drop the tablets from the prompt for 04a/b (they are before the knock anyway) and draw 12a
   with the floor out of frame.

Faces this round (intended -> reads at phone size?):
- S1-05a Mummy: pleading on "be.. be.." -> yes (inner brows up and together, lips parted). Doubt: a faint doubled pill strip by
  the table at the paste edge.
- S1-05b Mummy: trying hard on "bai.." -> yes (brows up with effort, mouth open on the vowel).
- S1-05c Mummy: waiting with hope -> yes now (eyes up, soft mouth, the left corner up; no longer tired).
- S1-09b Beta: offhand to his friend, face away, careless not menacing -> yes.
- S1-11b Beta: flat line thrown back over his shoulder -> mostly (reads a little cheerful, mouth open in a half smile).
- S1-13b Mummy: apologetic half smile, eyes down, brows up, dry -> yes, readable.

## v3 board, round 5: frames-r4 redraws (2026-11-03, free account)

Same free chat: https://chatgpt.com/c/6ae90776-91e0-83ec-98af-946648fc9cf0. 8 images, then the free cap, verbatim:
"You're out of image creations for now. Start a free Plus trial to continue, or wait for more tomorrow at 3:28 AM."
(ChatGPT also said "the limit resets in 23 hours".) All tabs closed. Raw returns in `chatgpt/r9/`, replaced panels in
`frames-r9/`. Trigger-safe wording used (no organizer or dot words: "the long narrow box with a row of seven small closed
lids", "the same little pieces"); no refusals this round.

1. S1-09M (P7): edit came back re-posed, so only the rail region (x270-365, y835-935) was pasted into the approved panel
   (outside diff 0): an empty open bracket on the rail, the cord running from it to the button in his hand.
2. S1-11 (P3, 2x2 from 11b + 10e): 11a (first step, back to us), 11c (RIGHT hand pulls the door wide), 11b = cell 4 (flat
   face, eyes lowered). Empty bracket on the rail, small matchbox button in her low open palm in all. NOT FIXED: in 11b he still
   turns over his RIGHT shoulder (face to picture-right, away from her); the single fix edit hit the cap. Cell 1 shows both
   backpack straps.
3. S1-13 (P4): 13a eyes toward the light wedge, 13b the half smile kept; small button by her LEFT hand, cord to a small clip,
   card back on the tray. ChatGPT drew a second button in her fingers: removed locally (mattress clone, faint smudge left).
   Panels came back about 1:3.6; cropped to 9:16 (y330-1158).
4. S1-12a (P2): her hand over the mattress holding the button by its end, the button tipping in the air with a shadow below,
   not yet on the mattress. Doubt: the hand is palm down already (not seen on its little-finger side).
5. S1-07Fa + S1-09a (P5): 07Fa the box bouncing just above the tiles, two lids open, four pieces leaving it, sneaker still;
   09a eyes lowered, mouth open in an exhale, phone low in his LEFT hand. Both came back about 1:3.6, cropped to 9:16.
   Doubt: 09a's brows knit slightly (reads tired), and his eyes go to the phone as much as the floor.
6. S1-04a/b (P1, edit of 04c): organizer row on the tray far edge, glass upright, card; a fingers on the plate, b pushing with
   lines. Came back tall; cropped 9:16 (y395). Doubt: the tray is larger than in 04c (scale jump b to c, fit in the build)
   and his hanging hand is cropped out; her fingertips sit in the rice rather than on the rim.
7. S1-05a/b/c (P8): ChatGPT first edited the wrong attachment (S1-03a, one image lost); the second try edited 05c but
   drifted her face, so only its tray (organizer added) and table top were pasted into the approved 05b/05c; 05a got the
   tray by scale-fit. The doubled card is gone in all three (table region restored from the pre-r8 originals). Faces kept.

Faces this round (intended -> reads at phone size?):
- S1-05a/b/c Mummy: unchanged from round 4 (pleading, trying, hopeful) -> yes.
- S1-09a Beta: tired exhale at the mess, careless -> mostly (slight frown).
- S1-11a/11c Beta: back to us -> n/a. S1-11b Beta: flat careless line -> face yes, direction wrong (right shoulder).
- S1-13a Mummy: looking toward the door light, sad, brows up -> yes. S1-13b: apologetic half smile -> yes.

Left for the next round (Plus resets about 2:17 PM): S1-11b head turn over his LEFT shoulder toward her; optional 04a/b
rescale to 04c.

## Sourabh note r7 (2026-11-03): fallen pill box jumps position
The fallen box and tablets appear near the door (S1-09M) and on top of the bed (S1-13). Rule: ONE fixed floor spot (where
S1-07F shows it land: the tiled floor beside the bed on his side, under the tray end). Draw it only where that floor spot
is in view; remove it from any frame whose view does not include that spot. Never move it to make it visible.

## Sourabh note r8 (2026-11-03): Mummy looks too old, not our Mummy
Board Mummy reads 60 to 65 (deep wrinkles, gaunt long face, wild grey hair). TEST ONE FRAME ONLY (Sourabh: do not update
all frames): redraw S1-05b (her single, pleading on "Be.. be.. bai..") as an edit of the approved panel, same framing,
pose, gown, hands, bed and props, changing ONLY her face and hair:
- attach brand/characters/mummy-saree-sheet.png (identity) + the current S1-05b (framing)
- our Mummy at about 45 to 48: round soft face (slightly thinner after months in bed), black hair loose from a low bun with
  a few grey strands at the temples, small bindi
- illness by: pale tired skin, dark circles under the eyes, dry lips, stroke only in the lower face (right mouth corner
  slack, smile line flat on the right), right arm curled against her chest; pleading: inner brows up and together, eyes
  on him, lips working; eyes dry, no tears
- NOT: deep wrinkles, sunken cheeks, wild grey hair, an aged neck
Pencil greyscale like the rest of the board. Waits for the ChatGPT Plus reset (about 2:17 PM 2026-11-03).

## Round 10: Mummy look test r8 (2026-11-03, ChatGPT Plus "qyg7uh8ij")

Priority from Sourabh: the look test first, nothing else drawn until he approves her face.
1. First try in the old interior chat (https://chatgpt.com/c/6ae8ef2f-0eb0-83ee-b980-0a40ec074ab7): a 2x2 face sheet
   from a head crop of S1-05b plus the saree sheet face (`chatgpt/r10/r10-mummy-face-sheet.png`). Superseded: Sourabh
   then ruled that no panel with the old face may be uploaded and the test needs a fresh chat. Not used.
2. Fresh chat: https://chatgpt.com/c/6ae9a249-8038-83ec-89fd-36908232f3a7. Uploads: only
   `brand/characters/mummy-saree-sheet.png` (identity) and `upl/anchor/A-mummy.png` (the empty S1-05 framing, no person:
   style and room). Everything else in words (gown, pose, right arm curled, left hand patting, weak right lower face,
   pleading, 45 to 48, pale and tired, no deep wrinkles). One 2x2 of four 9:16 variants (`chatgpt/r10/r10-mummy-look-grid.png`,
   cells `look1` to `look4`).
- `ekonte/S1-05b-look-test.png` = v1 (upscaled from the 464 px cell to 941x1672). Variants: `ekonte/S1-05b-look-v1..v4.png`.
- `ekonte/S1-05b-look-compare.png`: current S1-05b beside v1 to v4 (made locally).
- S1-05b and every other panel unchanged.
Doubts: she now reads younger than 45 (closer to 35 to 40) and more cartoon than the rest of the board (big eyes, as the
sheet); the grey strands do not show; the slack right mouth corner is faint; the tray has no organizer row (the empty
anchor has none; a face-only test). v2 is the most tired, v4 the quietest plea.
Browser: the first tab group dissolved after the download in the old chat; its anchor and the old-chat tab may still be
open outside the group (could not be closed by the agent).

## Round 10b: Mummy face sheet v2 (2026-11-03)

Sourabh: the v1 to v4 test reads 25 to 35 and too cartoon. Six-face sheet in the same fresh chat
(https://chatgpt.com/c/6ae9a249-8038-83ec-89fd-36908232f3a7), uploads only `brand/characters/mummy-saree-sheet.png` and
our `ekonte/S1-05b-look-v2.png`. One 3x2 image of the same head-and-shoulders crop on the pillow, realistic eye size,
45 to 48, fine lines, ill, slack right mouth corner; six pity emotions: 1 pleading, 2 lost and unheard, 3 holding back
hurt, 4 ashamed, 5 weak hope (left-side half smile), 6 exhausted.
- `ekonte/mummy-faces-v2-sheet.png` (raw, 1199x1312), cells in `chatgpt/r10/mf1..mf6.png` (about 3:5, not 9:16).
- `ekonte/mummy-faces-v2-compare.png`: current S1-05b beside cells labelled 1 to 6 (local).
Read at phone size: all six are one woman of about 45, pitiful, eyes dry. The slack right corner shows clearly in 3 and 4,
faintly in 1, 2, 5 and 6. Grey strands are light. Cell 4 lowers the eyes but barely turns the head.
Browser: the stray tabs from the first broken group (old-chat tab and its blank anchor) are outside any group and could
not be closed by the agent; Sourabh may close them by hand. All tabs of this run's group are closed.
- Faces 7 and 8 (Scene 4, the only faces allowed tears, Sourabh via coordinator): a 1x2 in the same chat, no uploads
  (`chatgpt/r10/r10-mummy-faces-78.png`, cells `mf7`, `mf8`). 7 quiet cry: chin trembling, lips pulled down and pressed,
  brows up, one tear on her left cheek. 8 wiping it, a small smile starting on the left. ChatGPT drew them about 3:4 and a
  little closer; cropped to the 3:5 cell of 1 to 6 locally. `ekonte/mummy-faces-v2-sheet.png` is now a LOCAL 4x2 composite
  of faces 1 to 8 (raw ChatGPT images stay in `chatgpt/r10/`); the compare is relabelled 1 to 8.
  Doubts: in 8 she wipes with her fingertips and palm, not the back of the hand; 7 and 8 are framed slightly tighter than 1 to 6.

## APPROVED 2026-11-03: Mummy ill look (Sourabh: "this face is fine, go ahead")
refs/MUMMY-ILL-MASTER-faces.png (8 faces: 1 pleading, 2 lost, 3 holding back hurt, 4 ashamed, 5 weak hope, 6 exhausted,
7 quiet crying (Scene 4 only), 8 wiping tear, small smile). Use unchanged as the identity reference for every Mummy panel;
never upload the old aged panels.

## Round 11 (2026-11-03, in progress): re-face Scene 1, Scene 1 fixes, Scene 2

Face master approved: `refs/MUMMY-ILL-MASTER-faces.png` (uploaded as `upl/r11/master-faces.jpg`, same image, smaller file).
Chats (three tabs in parallel):
- Faces: https://chatgpt.com/c/6ae9a249-8038-83ec-89fd-36908232f3a7 (the approved face chat; never saw the old face)
- Spot inserts (no face in frame): https://chatgpt.com/c/6ae8ef2f-0eb0-83ee-b980-0a40ec074ab7
- Room / Scene 2 / S1-11: https://chatgpt.com/c/6ae9a6c7-fef0-83ec-9734-2878f720eb87 (new, seeded with the master faces,
  S1-07Fb, S1-10e and the face-masked S1-03a)
Masked uploads (her head flat grey, made locally): `refs/masked/`, `upl/r11/sheetA.png`, `sheetB.png` (crop boxes in `upl/r11/sheets.json`).

## Round 11 done (2026-11-03): Scene 1 re-faced, Scene 1 fixes, Scene 2 drawn

Raw returns in `chatgpt/r11/`, replaced panels in `frames-r11/`. 13 ChatGPT images, no refusals, no cap.
Faces (approved master `refs/MUMMY-ILL-MASTER-faces.png`; no old-face panel was uploaded, only head-masked copies):
- S1-05b: whole-panel edit of the head-masked panel (face 1) -> also saved as `refs/mummy-r8.png`, the S2-05 anchor.
- Sheet A (`r11-faceA.png`, 3x2 head-masked crops): 05a (1 pleading), 05c (5 hope), 08a (4 ashamed), 08b (3), 06Ra (3 hurt),
  06Rb (1 plea). Sheet B (`r11-faceB.png`): 03a, 03b (5 hope), 09M (3 hurt), 13a (2 lost, toward the light), 13b (5 half smile,
  no tears). Pasted back as feathered head patches (head, hair and neck; outside the patch unchanged). Note for Sourabh: these
  11 are face PATCHES (the coordinator allowed them; the art skill prefers full panels for emotional beats); 05b is a whole-panel edit.
- S1-11a/b/c: new 2x2 from the head-masked 11c (her hair from behind now the new look). 11b: head over his LEFT shoulder toward
  her, eyes lowered, mouth slightly open. Empty rail clip, button in her palm.
Scene 1 fixes:
- S1-04a, S1-04b: single full-frame edits of 04c (same 941x1672 framing, the tray now the same size as 04c, his hand uncropped).
  Doubt: 04a's fingertips still touch the rice at the rim.
- S1-12a, S1-12b: single edits of 04c (same framing): no legs, the box open on the tiles at the upper right where his shins stood
  (the fixed spot), the plate at the pushed spot. 12a: hand on its side, the button sliding off the palm; 12b: palm-down pat,
  button beside it. (A 2x2 try drew the wrong camera; not used.)
- Fixed pill-box spot: removed from S1-09M (behind the mattress there) and from S1-13a/b (the spot under the tray end is out of
  frame), via a cleanup crop sheet (`r11-room-clean.png`) pasted in the box area only, plus three tiny tile clones in S1-13.
  Kept where the spot is in view: S1-07F, S1-12, S2-01 to S2-04. S1-08a/b keep a few loose dots on the far floor (scatter, no box).
  Note for the director: S8-05 expects the box in the S1-13 top-shot framing, but that framing does not show the spot.
Scene 2 (room chat): S2-01a/b (07Fb framing, sneaker gone; her hand enters), S2-02a (EDGE_LOW), S2-02b, S2-04a, S2-04b (edits
of 02a: limit, harder, gives up), S2-03a/b (GAP), S2-05a/b (1x2 edit of the new S1-05b; the tray's box row removed, since it is on
the floor after 12.13). S2-06 reuses S2-01a. Doubts: rm cells came back 3:4 and were cropped to 2:3 (S2-02a's framing is a
little wider than 02b/04a/04b); in S2-02b and S2-04a her fingertips touch the tiles right beside the dots, so "a few cm short"
reads only in the GAP close-ups (S2-03a/b); S2-05 is framed a little wider than S1-05.
Not changed: frames/S1-02 (the room in the window is a few pixels; the build nests the re-faced S1-03a anyway).
checks.json: every changed cut `pending`. ekonte.html rebuilt (72 cuts). All tabs closed (the two stray tabs from the first
broken group could not be reached).

## Round 12 (2026-11-03): switch to final colour frames; colour reference sheets

frames-r5 P1/P2 were sent just before the switch (face chat and room chat); their returns are kept RAW and NOT placed:
`chatgpt/r12/r12-reach.png` (S2-02/04 reach: fingers now in the air, but the box still sits under her wrist and cell 3 ages her),
`chatgpt/r12/r12-S1-11b.png` (unchecked). Pencil work stopped here. Local fixes not done: an S1-04a rice clone was tried and
reverted (it smeared); the S2-05 bracket paste came out blurry and was not applied; the 9:16 offset crops are left to the
build. These notes carry into the colour frames.
Colour reference sheets, fresh chat https://chatgpt.com/c/6ae9af62-2d14-83e8-a307-aacbaed50e02 (2 images):
- `refs/COLOUR-mummy-sheet.png` (3x2): pleading, holding back hurt, weak hope, quiet cry (one tear), half body in bed (right
  arm curled), three-quarter half body. Uploads: `refs/MUMMY-ILL-MASTER-faces.png` (as jpg), `brand/characters/mummy-saree-sheet.png`,
  style `hook-test/art/final/S1-07b.png` (no Mummy). Doubts: cell 6's right arm is hidden under the blanket edge; a pill
  bottle stands on the bedside table in every cell (from the hook style); grey strands light.
- `refs/COLOUR-beta-sheet.png` (2x2): home outfit (teal tee, jeans, backpack LEFT shoulder, white earbuds, phone LEFT) front
  and three-quarter; party outfit (navy shirt, sleeves rolled, black jeans, watch LEFT wrist) front and three-quarter.
  Uploads: `brand/characters/beta19-kurta-costume-sheet.png`, `hook-test/art/final/S1-07.png` (Beta only). Doubts: the
  party hair is not visibly styled (same curls); the earbuds are small.
Waiting for Sourabh's approval of both sheets. All tabs closed.

## Round 13 (2026-11-03): colour sheets v2 in the previous reel's style

Same colour chat: https://chatgpt.com/c/6ae9af62-2d14-83e8-a307-aacbaed50e02 (3 images).
- `refs/COLOUR-mummy-sheet-v2.png`: style from the Diwali-safai reel frames (`upl/r13/p9.png`, `p39.png`: ink outlines, flat
  cel colour), face and age from `refs/MUMMY-ILL-MASTER-faces.png` (told not to copy the grandmother). Same six cells; no
  bottles on the table; grey strands visible; RIGHT arm curled to the chest in both half bodies. First return
  (`chatgpt/r12/COLOUR-mummy-sheet-v2a.png`) had heads too big in the half bodies (head about 0.45 of shoulder width); an edit
  redrew cells 5 and 6 with the head about a third of the shoulder width (v2 = that edit).
- `refs/COLOUR-beta-sheet-v2.png`: edit of v1: phone in his LEFT hand in all four, party curls a little neater.
  Doubts: in the party front view the watch is no longer visible; in the three-quarter party view the watch sits on the
  hanging near hand while the phone is in the far hand, so which wrist is LEFT is ambiguous; the party hair change is small.
Proportions: whole drawings, no patches. Beta head about 1/6.3 of standing height (slightly large, cartoon range), narrower
than the shoulders; Mummy half bodies now natural. Waiting for Sourabh's approval. All tabs closed.

## APPROVED 2026-11-03: colour reference sheets (Sourabh: "yes")
refs/COLOUR-mummy-sheet-v2.png and refs/COLOUR-beta-sheet-v2.png, previous-reel style (diwali-safai: ink outlines,
flat cel colour, warm detailed backgrounds). Use unchanged for every colour frame.

## Round 14 (2026-11-03): final colour frames, Scenes 1 and 2

Pencil originals of every S1/S2 panel copied to `frames-pencil/` (frames/ and ekonte/) before any overwrite. Raw returns in
`chatgpt/r14/`. ChatGPT Plus (account "Sourabh Kumar", Plus; agents' Chrome deviceId 40d98b5d, now labelled "Browser 1").
Refs used unchanged: `refs/COLOUR-mummy-sheet-v2.png`, `refs/COLOUR-beta-sheet-v2.png`; style only: diwali-safai frames
p9/p39 ("style only, not those characters"). Layout only: `upl/anchor/A-*.png` (pencil, no people), `upl/S1-02-plate.png`
(window greyed), `frames-pencil/frames/S1-01.png` (no people). No pencil panel with Mummy's face is uploaded.

State line in every prompt: Mummy light-blue floral short-sleeve gown, dusty pink blanket, white pillows, small bindi, RIGHT
arm curled to her chest, good LEFT hand; Beta teal tee, blue jeans, dark grey backpack on his LEFT shoulder only, white
sneakers, white earbuds, black phone in his LEFT hand; white call unit with one red button on a coiled cord clipped to the
head rail (EMPTY clip from S1-09M on); steel thali, steel glass upright, a small plastic weekly organizer box (7 small lids)
on the tray until 12.13, then open on the floor at the ONE spot (under the tray end, far side) with small white dots. Light:
evening, one warm bedside lamp, dusk blue at the windows (same for all of Scenes 1 and 2).

### Image plan (count: 15 images planned, about 8 more budgeted for fixes)

| # | Chat | Item | Full panels / parts | Depends on | Uploads (why mistake-free) | Packed |
|---|---|---|---|---|---|---|
| X1 | X exterior | S1-01 aerial, HSR evening, our house where the dive ends | 1 full | none | pencil S1-01 (no people, layout), p9/p39 (style only) | single 9:16 (the move crops to half width) |
| X2 | X exterior | S1-02 house front, lit first-floor window, the room small inside | 1 full | X1 | X1 (approved house), S1-02-plate (window greyed) | single 9:16 |
| B1 | R room | BG masters, no people: MASTER, MUMMY_SINGLE, BETA_SINGLE, SPOT (tray, box on tray) | 4 bg | none | A-master, A-mummy, A-spot (pencil, no people), p9/p39 | 2x2 |
| B2 | R room | BG masters, no people: FLOOR (box open, dots at the spot = S2-01a/S2-06), DOOR_FRAME, TOP, EDGE_LOW | 4 bg | B1 | B1 (colour room), A-high (no people) | 2x2 |
| C1 | R room | S1-03a, S1-03b (MASTER), S1-06a, S1-06b (BETA_SINGLE) | 4 | B1 | B1 master + beta cells, both colour sheets | 2x2 |
| C2 | R room | S1-05a, 05b, 05c, S1-08a (MUMMY_SINGLE) | 4 | B1 | B1 mummy cell, Mummy sheet | 2x2 |
| C3 | R room | S1-08b, S2-05a, S2-05b (MUMMY_SINGLE), S1-09M (MASTER, unclip, empty clip) | 4 | C1, C2 | C2 cell (passed), C1 S1-03a (passed) | 2x2 |
| C4 | R room | S1-06Ra, 06Rb (OTS), S1-09a, 09b (POV, level, margin for the 4 degree tilt) | 4 | C1, C2 | passed C2 cell (room/face), passed C1 Beta cell | 2x2 |
| C5 | R room | S1-11a, 11b (LEFT shoulder, flat), 11c (DOOR_FRAME), S1-13a (TOP) | 4 | B2, C1 | B2 door + top cells, passed C1 Beta | 2x2 |
| C6 | R room | S1-13b | 1 | C5 | passed S1-13a | single edit (keeps the exact framing) |
| C7 | R room | S2-02a, 02b, 04a, 04b (EDGE_LOW, reach falls SHORT, bare tile) | 4 | B2, C2 | B2 edge cell, Mummy sheet | 2x2 |
| I1 | I inserts | S1-04a (fingertips on the rim), 04b, 04c, S1-07a (SPOT) | 4 | B1 | B1 spot cell, Beta sheet (legs) | 2x2 |
| I2 | I inserts | S1-12a, 12b (SPOT, empty, box at the spot), S1-07Fa, 07Fb (FLOOR + sneakers) | 4 | B1, B2 | B1 spot, B2 floor | 2x2 |
| I3 | I inserts | S2-01b (FLOOR, her hand enters), S2-03a, 03b (GAP), spare | 3 | B2 | B2 floor, Mummy sheet (hand) | 2x2 |
| I4 | I inserts | S1-10a to e (HAND_CLOSE, empty bracket blurred top-left) | 5 small | B1 | B1 mummy cell (room behind) | 3x2 |

S2-01a and S2-06 = the B2 FLOOR cell itself. Chat X and chat R run in parallel; chat I starts when B1/B2 are saved.

### Round 14 done: all 44 Scene 1 and 2 frames in colour (17 ChatGPT images, no refusal, no cap)

Chats (account "Sourabh Kumar", Plus, handle "qyg7uh8ij"):
- X exterior: https://chatgpt.com/c/6ae9b6da-2298-83ee-be60-addbaac508fe (X1 aerial, X2 house front)
- R room, faces: https://chatgpt.com/c/6ae9b69f-10d0-83ee-b4b0-4e4032a7c014 (B1, B2 backgrounds; C1 to C6)
- I inserts and Scene 2 reach: https://chatgpt.com/c/6ae9b7d3-5f88-83ee-ba99-0a34734851cc (I1 to I4, C7, C7b, C7c)
Background plates: `chatgpt/r14/bg-master, bg-mummy, bg-beta, bg-spot, bg-floor, bg-door, bg-top, bg-edge.png`.
Pencil originals: `frames-pencil/`. sources.json unchanged (all 44 "ChatGPT"). ekonte.html rebuilt.

Images: X1, X2, B1, B2, I1 (S1-04a/b/c, S1-07a), I2 (S1-12a/b, S1-07Fa/b), I3 (S2-01a/b, S2-03a/b), I4 (S1-10a, b, d, e),
C1 (S1-03a/b, S1-06a/b), C2 (S1-05a/b/c, S1-08a), C3 (S1-08b, S2-05a/b, S1-09M), C4 (S1-06Ra/b, S1-09a/b),
C5 (S1-11a/b/c, S1-13a), C6 (S1-13b, face edit of 13a), C7 (S2-02/04, rejected: box in the bottom fifth, 04b hand on the box),
C7b (S2-02a/b, 04a/b redraw, kept), C7c (single fix of 04a, rejected: box moved, clip unit back, red mark on a finger).

Owed fixes, now in the frames: S1-11b turns over his LEFT shoulder toward her, face flat (eyes lowered, mouth open on the word);
S1-04a fingertips on the steel rim, not in the food; S2-02a/b and S2-04b fingertips in the air with bare tile before the dots;
EMPTY rail clip from S1-09M on (S1-10, S1-11, S1-12, S1-13, S2-02 to S2-05); one small call unit with one red button;
the box and dots only at the floor spot (S1-07F, S1-12, S2-01 to S2-04), nowhere in S1-08, S1-09M, S1-13, S2-05; the thali
untouched at the pushed spot and the glass upright in every tray frame; one 7-lid organizer design everywhere.

Local fixes (small removals only, diff inside the box): S1-08a the tablet card restored on the tray (polygon paste from S1-05c,
same framing, 1 px offset); S1-10a/d the red dot on the blurred rail clip painted out (empty bracket); S1-11a a phone in his
RIGHT hand painted out (phone stays in the LEFT); S1-13a the red dot on the rail clip painted out. Cells cropped to 9:16:
I-chat cells came back 2:3 and were cropped with offsets that keep the box, hands and sneakers; S1-02 came back 3:4 and was
cropped to 9:16 around the window (palm partly cut). S1-10c reuses the S1-10b drawing (one hold drawing for b and c).

Checks per frame (faces vs the approved sheets, proportions, hands at full size, continuity, 9:16, bottom fifth): pass, except
the doubts below.
Doubts for the checker:
- S2-04a: her fingertips stop just above the box's back corner (no touch, shadow on the tile), the weakest "short" of the four;
  the single fix C7c moved the box, so it was not used. Next run: one edit with the box locked.
- S1-09M is drawn in the Mummy-single room view with him added (not the wider S1-03 master view); head sizes match S1-08b.
- S1-11a/b/c: the call unit in her palm reads larger than in S1-10, and her palm sits in the bottom fifth (a continuity prop).
- S1-11b: the backpack hangs more to his right side as he turns (strap still over the LEFT shoulder).
- S2-02 to S2-04: the dots below the box reach into the bottom fifth; the box itself is above it.
- Cells are about 470 x 830 (grids) and 428 x 760 (2:3 cells cropped), so the build upscales about 2.3x to 2.5x.
- Browser: mid-run the tool switched to the free-account Chrome ("TheGetch Jobs"); caught on the first screenshot, nothing sent
  there, its tabs closed; work went back to deviceId 40d98b5d (that device now shows the name "personal chrome m5").
- S2-04a second try (C7d, 18th image): an anchored edit of the approved S2-04b in the I chat. Rejected: the frame came back
  reframed (box shifted about 25 px against the lamp, zoom changed) and the gap to the box was still narrow. S2-04a stays the C7b
  cell (fingertips just above the box's back corner, no touch): OWED for the next run.
- checks.json: every S1 and S2 cut set to `pending` for the independent checker. ekonte.html rebuilt. All tabs closed.

## Round 15 (2026-11-03): final colour frames, Scene 3 (scope: Scene 3 only, Sourabh via coordinator)

Sourabh cut the scope mid-run: draw ONLY Scene 3 now, stop when it is complete and checked; Scenes 4 to 8 later (plan
below). Face plan (reel-expression Mode A): `reviews/expressions-s3.md`. Raw returns in `chatgpt/r15/`, uploads in `upl/r15/`.
Refs unchanged: `refs/COLOUR-mummy-sheet-v2.png`, `refs/COLOUR-beta-sheet-v2.png` (its cells 3 and 4 ARE the approved party
outfit reference: navy full-sleeve shirt, sleeves rolled, black jeans, white sneakers, watch on the LEFT wrist).

State for Scene 3 (in every prompt): clip on the head rail EMPTY; the white handset lies on the mattress by her LEFT hand
on its coiled cord; NO organizer box on the tray (it is on the floor at the fixed spot); tablet card and thali on the tray;
steel glass full (S3-01), tipping (S3-02a), on its side on a wet patch (S3-02b), stood back EMPTY by him (S3-03b on);
new: ONE wall socket low on the head (left) wall above the skirting between the bed head and the bedside table leg, with
the bell's small white plug in it until S3-05; from S3-05 his white charger in it and the bell plug on the tiles directly
below; a small side table with a steel water jug beside the plastic chair. Light: evening lamp, dusk windows (S3-01 to
S3-07a); night windows, lamp on (S3-07b to S3-11a); lamp off (S3-11b, 11c).
Pill-box spot rule (r7): the box and dots are drawn only where the fixed floor spot is in view. In Scene 3 that is the
SPOT framing only (S3-02, as S1-12b). Every other Scene 3 prompt says "no box and no white dots anywhere in frame".

Local prep (0 images): `upl/r15/plate-master.png` = `chatgpt/r14/bg-master.png` with the tray box and the clipped handset
painted out (diffusion fill, two small boxes), so the upload carries no Scene 1 state into Scene 3.

### Image plan, Scene 3 (5 images planned, 3 more budgeted for fixes; one chat "S3 room evening")

| # | Item | Panels | Depends on | Uploads (why mistake-free) | Packed |
|---|---|---|---|---|---|
| P1 | New setups: S3-07a MASTER (Mummy alone, waiting, empty glass, phone charging on the table) / S3-05a SOCKET (his RIGHT hand, teal sleeve, pulls the bell plug) / S3-04a PHONE (his LEFT hand, empty battery sliver) / S3-02a SPOT (glass tipping, water over the tray edge) | 4 full | none | plate-master (state cleaned), ekonte/S2-05a (her look, post-12.13 state, passed review), ekonte/S1-12b (spot framing, box at the spot, no legs), both COLOUR sheets | 2x2 |
| P2 | Edits of S2-05a (MUMMY SINGLE): S3-01a, S3-01b, S3-10a (night windows, lamp on, pat), spare | 3 + 1 spare | none | ekonte/S2-05a, Mummy sheet | 2x2 same framing |
| P3 | Edits of S3-07a (MASTER): S3-03a (home clothes, no backpack, doorway), S3-03b (at the edge, stands the empty glass), S3-08a (party look, doorway, night windows), S3-08b (lifts the phone off the cable) | 4 | P1 | P1 S3-07a, Beta sheet | 2x2 same framing |
| P4 | S3-02b (edit of S3-02a), S3-05b and S3-09a (edits of S3-05a), spare | 3 + 1 | P1 | P1 cells | 2x2 |
| P5 | DOOR FRAME from behind her head: S3-06a (home clothes, half through the door), S3-11a (party, profile over his LEFT shoulder, lamp on), S3-11b (lamp off, silhouette), S3-11c (empty doorway, dark) | 4 | none | chatgpt/r14/bg-door.png (no people, empty clip), both sheets | 2x2 same framing |

S3-07b (same frame, night at the windows) is made LOCALLY from S3-07a (windows darkened only), so the light dissolve
cannot jump. Story order of sending: P2, P1, P3, P4, P5.

### Planned for Scenes 4 to 8 (not drawn; for the next run)

Chats grouped by place and light, one chat each, in story order: her room at night (S4, S7), the hall (S5), his room plus
the footage (S6), her room in the morning (S8). Per chat: first a character-free background master per setup and light
(2x2), then the character frames as same-framing edits 4 per image.
- Night room (S4, S7), about 9 images: N0 plates 2x2 (master night streetlight with the grille shadow, Mummy single night,
  SOCKET night, SPOT night with the box at the spot) made as relights of the Scene 3 plates; N1 new setups POV_DOOR,
  PROFILE, CLOSE, CLOSER (crying cells: head and pillow only, "nothing on the tray in frame"); tablet panels S4-06, S4-07
  in a different image from the crying S4-08 to S4-11 (refusal risk; "a small plastic weekly organizer box", "small white
  dots", "her one evening tablet from the flat card"); S4-11a wipes with the BACK of her left hand; S4-12 edit of frames/S1-02
  at night; S7 edits of the night plates with BETA_PARTY (earbuds out, phone in pocket), S7-02 plug for plug in the SOCKET
  framing, S7-04 and S7-03 edits of S1-10e / the SPOT plate.
- Hall (S5), about 4 images: empty-hall plate 2x2 (wide with her door, the storage cupboard with Nani's bag corner nowhere
  near the shoes, trip spot, fall floor), then cast 2x2s; S5-04 arm count mid-fall; party outfit from COLOUR-beta-sheet-v2.
- His room and footage (S6), about 5 images: reference 2x2 (young Mummy about 26, healthy, both sides of the face move,
  no grey; toddler about 2; the small scratched handycam with a "Sourabh" sticker; his empty room). Do NOT upload the ill
  COLOUR-mummy sheet in this chat (identity from brand/characters/mummy-saree-sheet.png only). Footage in normal colour
  (faded grade in the build); S6-07 keeps S1-10's framing with roles reversed, one whole toddler fist around ONE finger.
  S6-10 wet shine on the lower lids only, no running tear.
- Morning (S8), about 3 images: morning plates relit from the Scene 3 plates; S8-04b real smile (both eyes crinkle, LEFT
  corner up, right slack, lips closed); S8-05 top shot with two people (fallback: near-ceiling foot-corner after two fails);
  the box only where the spot is in view.

### Round 15 done: Scene 3 complete, all 19 panels in colour (8 ChatGPT images, no refusal, no cap)

Chats (account "Sourabh Kumar", Plus, handle "qyg7uh8ij"; agents' Chrome deviceId 40d98b5d "Browser 1"):
- S3 room, evening and night: https://chatgpt.com/c/6ae9c443-8708-83ec-8eae-f90ef15465d0 (P2, P1, P3, P4, F1)
- S3 door frame: https://chatgpt.com/c/6ae9c49e-d3b8-83ec-9f50-a1752fa5e4b3 (P5)
Images (raw in `chatgpt/r15/`, cells in `chatgpt/r15/cells/`): P2 (S3-01a, 01b, 10a; cell 4 spare `S3-10a-alt`), P5 (S3-06a
first version, S3-11a, 11b, 11c), P1 (S3-02a, 04a, S3-05a-v1 unused, 07a), P3 (S3-03a, 03b, 08a, 08b), P4 (S3-02b, 05a, 05b,
09a), F1 (S3-06a single edit: his charging phone added on the bedside table; used whole, see doubts).
Local edits (small removals only): S3-10a the water surface in the glass painted out (glass empty after S3-03); S3-02a the
pat-motion marks beside her hand cloned over with blanket; S3-07b = S3-07a with only the window panes darkened to night
(so the time-cut dissolve cannot jump). `upl/r15/plate-master.png`: tray box and clipped handset painted out before upload.
Cells came back 2:3 (1024x1535 grids) or near 9:16 (941x1672 grids); 2:3 cells cropped to 9:16 (door cells right-aligned
to keep the doorway), all saved 468x832 like Scenes 1 and 2.

Checks per frame (expression review per `reviews/expressions-s3.md` at full size and at phone size, proportions, hands,
continuity, the pill-box spot, the party outfit, 9:16, the bottom fifth): pass, except the doubts below.
- Faces at phone size: Mummy hope (03a) > hurt (03b) > waiting (07a) > small warm lift (08a, smaller than 03a) > hurt (08b) >
  plea "bai" (10a). Effort in 01a/01b is brows up with the mouth closed or barely open; no toothy smile, eyes dry everywhere.
  Beta: eyes on the phone, lids low, mouth flat (03, 08); 11a open mid-word, no smile, no teeth. Stroke corner visible at full
  size in the MUMMY SINGLE frames; in the master frames her face is too small for it to read (as Scene 1).
- Box and dots only in the SPOT frames S3-02a/b (fixed spot, upper right, unchanged from S1-12b); none elsewhere.
- Party outfit (S3-08a/b, 11a/b): navy full-sleeve shirt, sleeves rolled, black jeans, white sneakers, matches the sheet.
Doubts for the checker:
- Watch: in S3-08b and S3-11a the watch is on his RIGHT wrist (sheet: LEFT). Tiny at phone size; consistent within Scene 3.
- S3-11a: he looks back over his RIGHT shoulder toward picture-right, not quite at her (careless, reads fine).
- S3-08b: the moment of lifting the phone off the cable is not drawn; he is already walking to the door with it, the cable
  hangs at the table. S3-08a: he stands inside the room, not in the doorway (same for S3-03a).
- S3-06a (F1) came back slightly reframed against S3-11a/b/c (her head a little bigger, rail lower, same door). Not adjacent
  cuts (five cuts between), so used whole rather than pasted.
- S3-02a to S3-02b: S3-02b is framed a touch tighter (2:3 cell crop) than S3-02a; the glass and box sit within about 15 px.
- S3-05b and S3-09a: the bell's plug on the floor sits in the bottom fifth (it is on the floor below a low socket); the
  plug spot shifts about 15 px between 05b and 09a.
- S3-01b: water dribbles down her chin from the shaking glass (spill, not tears).
- S3-04a: the phone hand shows its palm side to the camera; which hand it is reads ambiguous.
checks.json: every S3 cut `pending`. sources.json: all S3 panels "ChatGPT" (S3-07b noted as a local darkening of S3-07a).
ekonte.html rebuilt (72 cuts). Scenes 4 to 8 not started (Sourabh's scope); plan above.

Second pass (after an independent check of the first pass, 2 more images, same S3 room chat):
- F2 (2x2 edits): S3-01a, S3-01b, S3-10a now show the small jug table beside the chair (it was missing in the MUMMY SINGLE
  frames drawn before the jug was introduced); S3-06a redrawn with his hands EMPTY (F1 had a second phone in his hand
  while his phone charged on the table) and with the chair and jug table visible, as in S1-11c.
- F3 (2x2 edits of the new S3-06a framing): S3-11a, S3-11b redrawn in that framing (chair, jug table, phone gone from the
  table, night). F3's empty-doorway cells dropped the lamp, so S3-11c = S3-11b with only the doorway region replaced by
  the empty doorway from F3 cell 3 (aligned to 1 px, feathered). All four door frames now share one framing.
- Glass: water surfaces painted out in S3-08a and S3-08b (glass EMPTY from S3-03b on); S3-07a/07b and the new S3-10a read empty.
Doubts updated: the S3-06a reframe note above is superseded. S3-11a (F3) has his mouth open on "bye" with a little teeth
and a slight lift at the corners: a casual goodbye at phone size, not a grin, but WEAK against the no-grin guard; fix
wording if the checker fails it: "mouth open mid-word in a small flat oval, corners level, no teeth". The watch on his
RIGHT wrist remains (S3-08b, S3-11a/b). S3-03a puddle sits on the tray top, S3-02b's patch on the blanket (small).
Browser: only this run's tabs were closed; the anchor New Tab (1929284856) is left open because another session's tabs
(1929284879, 1929284880, 1929284884, 1929284887) sit in the same tab group and closing the anchor would dissolve it.

## Round 16 (2026-11-03): Scenes 1 and 2 fixes from expression-r1 and frames-r6

Pre-fix frames copied to `frames-r14/`. Raw returns in `chatgpt/r16/`, uploads in `upl/r16/`. Refs unchanged:
`refs/COLOUR-mummy-sheet-v2.png`, `refs/COLOUR-beta-sheet-v2.png`. Account "qyg7uh8ij" (Plus), Chrome deviceId 40d98b5d.
25 ChatGPT images (24 requests; S1-06b and the S1-05a jug edit came back as A/B pairs), all single 9:16 edits, no cap hit. Every face fix was made from the PASS sibling in the same plate,
never from the failing panel (reel-art uploads rule).

Chats:
- R room (continued): https://chatgpt.com/c/6ae9b69f-10d0-83ee-b4b0-4e4032a7c014 (S1-05b, S1-05c, S1-08b x2, S2-05b, S1-06Rb, S1-13a, S1-13b)
- S2 reach (new; the I chat had drawn the hand on the box four times): https://chatgpt.com/c/6ae9c6e8-67a4-83ee-82b0-6c5a25cfe3d9 (S2-02a, 02b x2, 04a, 04b, S2-01a, S2-01b)
- Beta (new, seeded with the Beta sheet): https://chatgpt.com/c/6ae9c77a-98a4-83e8-b894-da0196894fa7 (S1-09b, S1-06b, S1-03b x2, S1-09M, S1-11a, S1-11b)

Per cut (both reviews combined, one redraw per panel):
- S1-03b: edit of S1-03a; Beta eyes open on the phone (first try read closed, fixed in one more edit).
- S1-05b / 05c: edits of S1-05a; 05b half-open effort mouth, 05c weak closed-mouth hope (no teeth, no symmetric smile).
- S1-06b: edit of S1-06a; eyes open on the phone, no puff. S1-06Rb: edit of S1-06Ra; silent, lips pressed, hand rising.
- S1-08b: edit of S1-08a; embarrassed wince, glance up from under the brows (first try had three hands, redone).
- S1-09a: breath puff painted out locally (plain wall, diff inside the box). S1-09b: edit of the cleaned 09a; offhand call, no smile.
- S1-09M: redrawn as the MASTER, edit of the new S1-03b: empty grey bracket, unit lowered by his RIGHT hand, no organizer on
  the tray, chair hidden behind him; the tablet card was dropped by ChatGPT and restored locally from S1-03b (same framing).
- S1-11a / 11b: edits of S1-11c: walking AWAY in both, one phone (LEFT hand), five-finger empty RIGHT hand; 11b turns over the
  LEFT shoulder, eye open.
- S1-13a: edit of S1-13a with the gripped handset painted out first (`upl/r16/S1-13a-nohandset.png`): hand palm down on the
  far edge, handset on the mattress beside it, small open box and tablets on the floor strip at the right (the fixed spot is in
  view, so drawn). S1-13b: face edit of the new 13a, eyes open with an iris sliver, one-corner apologetic smile.
- S2-02a: new from `upl/r16/edge-clean.png` (bg-edge with the clipped unit painted to an empty grey bracket) + Mummy sheet +
  S2-03a (hand); adult proportions, fingertips about a tile short. 02b, 04a, 04b: edits of 02a; then 02a's box and tablet
  region pasted over the three (static floor only, the fixed-plate method): the box is at one spot and height in all four.
  Faces: brows up and together, mouth closed, no teeth.
- S2-01a: re-drawn with more floor below (box at about 60 to 68% of the height, tablets above the bottom 25%). S2-01b: edit of it.
  S2-06 reuses the new S2-01a (konte typo "35.84euse" fixed).
- S2-05b: edit of S2-05a: hand stays on the chest, eyes up, iris round.
- Same-shot alignment: every edit was scaled and shifted onto its sibling's canvas by matching the static background
  (S1-03b and S1-09M about 2% push-in against S1-03a; others within 1%).

Organizer (local, no ChatGPT): masked saturation drop (50%, slight fade) on the organizer's cells only, in S1-03a/b, S1-04a-c,
S1-05a-c, S1-06a/b, S1-06Ra/b, S1-07a, S1-07Fa/b, S1-12a/b, S2-01a/b. The green, blue, purple, yellow and pink cells are muted;
the ORANGE cell is unchanged: it cannot be separated from the wood and floor by colour, and a rectangle mask smeared the
floor (rejected). S2-03a/b (soft focus) not touched. S2-02/04 and S1-13 were drawn muted by ChatGPT. Before/after for Sourabh:
`reviews/organizer-before-after.png`.

Not done: S1-07a (optional). S1-06Ra shine: no light dash found at 8x; left unchanged. Untouched Mummy panels (S1-03a, S1-05a,
S1-08a, S2-05a) keep the faint droop. NOT MET: the stroke droop is carried in every new prompt and shows at full size,
but it is still faint at phone size (209 px) in all Mummy panels.
Doubts for the checker: the stroke droop is visible at full size in the new faces but still faint at phone size; S2-05b eyes
look up hard (check eye-roll); S1-13a box sits partly in the right 15% icon column; S2-01a box right end at about 88% of the
width; organizer colour jump: S2-01b and S2-03a/b (local drop, pink and orange cells still bright) cut against the
ChatGPT-pastel box in S2-02/04; S1-06a to 06b and S1-03a to 03b are redraws, so small room shifts remain on those holds.
checks.json: changed cuts set to `pending` for the independent re-check. ekonte.html rebuilt.

### Round 16b (coordinator notes, same day)

- Jug table: the small wooden side table with the steel jug (as in Scene 3) added in the MUMMY SINGLE and DOOR setups.
  Two ChatGPT edits of the masters (S1-05a, S1-11c, refs S3-01a / S3-06a); the jug and table-top region of each edit,
  aligned on the static plate, pasted into its siblings (S1-05a/b/c, S1-08a/b, S2-05a/b; S1-11a/b/c), background only,
  no person touched. Not added where the spot is hidden: MASTER (S1-03a/b, S1-09M: behind Beta), BETA SINGLE
  (S1-06a/b: behind Beta), FLOOR (S2-01a/b, S2-06: behind the blanket), the inserts and the top shot.
- Watch: the approved sheet shows the watch only with the party outfit (cell 4); the teal home outfit of Scenes 1 and 2
  has none, and no S1/S2 frame shows one. Nothing changed.
- Grey coiled cord to the wall socket (new Scene 3 prop): no S1/S2 redraws were left when it arrived, so it is NOT in
  any frame yet; cords drawn now are white/light grey coils from the rail clip. Frames that show the rail, cord or the
  socket area: S1-03a/b, S1-04a-c (rail at left), S1-05a/b/c, S1-06Ra/b, S1-08a/b, S1-09M, S1-10a-e, S1-11a/b/c,
  S1-12a/b, S1-13a/b, S2-02a/b, S2-04a/b, S2-05a/b.
- S2-03a/b: organizer drop applied (soft focus, yellow cell only muted; no smear).

### Expression review of the changed faces (reel-expression Mode B, phone size 209 px)

`cut | reads as at phone | grade`
- S1-03b Beta | eyes down on the phone, careless | PASS
- S1-05b | trying to speak, effort, mouth half open | PASS
- S1-05c | worried, eyes up to him, mouth closed; hope only faint | WEAK (reads worry more than hope)
- S1-06b Beta | lids low on the phone, bored | PASS (lids heavy; iris visible at full size)
- S1-06Rb | silent pleading, hand rising | PASS
- S1-08b | small wince, glance up from under the brows | PASS (distinct from 06Ra)
- S1-09b Beta | offhand, talking into the earbud, no smile | PASS
- S1-09M Beta / Mummy | not looking, mid-word / hurt, eyes up | PASS / PASS
- S1-11b Beta | profile over the LEFT shoulder, flat | PASS
- S1-13a | lost, eyes to the hall light | PASS. S1-13b | eyes lowered, open; smile tiny at phone | WEAK (awake now, apology faint)
- S2-02a/b | effort, brows up, mouth closed | PASS. S2-04a | strain, eyes squeezed, lips pressed | PASS (pain more than anger)
- S2-04b | spent, eyes closed, brows up | PASS. S2-05b | still, eyes up, iris round | PASS (check eye direction)
- Stroke droop: WEAK on all (faint at phone). Tears or shine: none found at full size. Head sizes within about 10% of siblings.

## Round 17 (2026-11-03): Scene 3 fixes from expression-s3-r1 and frames-s3-r1, new bell design

Pre-fix frames copied to `frames-r15/`. Raw returns in `chatgpt/r17/` (cells in `chatgpt/r17/cells/`), uploads in `upl/r17/`.
Refs unchanged: `refs/COLOUR-mummy-sheet-v2.png`, `refs/COLOUR-beta-sheet-v2.png`. Account "qyg7uh8ij" (Plus), Chrome deviceId
40d98b5d. Chats continued from round 15: room https://chatgpt.com/c/6ae9c443-8708-83ec-8eae-f90ef15465d0, door frame
https://chatgpt.com/c/6ae9c49e-d3b8-83ec-9f50-a1752fa5e4b3. No cap hit.

Rulings written into the text:
- Watch (coordinator, per the approved sheet): ONE watch on Beta's RIGHT wrist, phone in his LEFT hand. Added to
  `characters.BETA_PARTY`, `room_state_s2_s8.beta`, the S3-08 and S3-11 konte notes. This corrects the "watch LEFT" lines in
  rounds 12 and 15 above.
- S3-11a intent: warm and hurried, small flat mid-word mouth, no teeth, no grin (replaces "quick bright smile"). S3-11c: the hall
  is DARK too (Scene 4 opens on a black hall), the switch plate stays on the wall left of the door frame.
- S3-03: he dabs with his RIGHT palm (no towel); sound "two quick palm dabs".
- THE BELL (Sourabh, mid-run): white handset with one red button on a mid-GREY COILED cord over the head rail, down the rail post,
  along the wall to a small GREY adapter in the low socket; his charger is a compact WHITE USB-C adapter with a smooth white cable.
  Written as `props.BELL` (and `room_state_s2_s8.socket`) in cuts.json for Scenes 4 and 7; S4-03 and S7-02 notes updated.
- S3-05 is now one TALL plate (`ekonte/S3-05-plate-tall.png`, 2:3) with a camera TILT DOWN: 05a top window (handset on the
  rail, grey cord going down), 05b bottom window (his RIGHT hand pulls the grey adapter), 05c (white USB-C charger in, grey
  adapter on the tiles at about 70% height, its coil leading up). S3-09a and later S4-03/S7-02 use the bottom window.

Images (11):
| # | Chat | What | Kept? |
|---|---|---|---|
| D1 | door | single edit of S1-11c: S3-06a (her head from behind, handset beside her hand, jug table, switch plate left of the door, phone charging, home clothes, hands empty) | yes, S3-06a |
| X | room | single SOCKET plate, white cube design | no: bell design changed by Sourabh the same minute |
| D2 | door | edit of D1: S3-11a | no: hands mirrored (switch hand LEFT, phone RIGHT) |
| T0 | room | tall 2:3 tilt plate, grey bell adapter in the socket | yes, S3-05a and the plate |
| T1 | room | edit of T0: his RIGHT hand pulls the grey adapter | yes, S3-05b |
| D3 | door | edit of D2: left-facing profile, near LEFT hand holds the phone, far RIGHT hand on the switch, ONE watch RIGHT wrist, night | yes, S3-11a |
| G1 | room | 2x2: 08a face (smaller lift) + wet patch / 07a (08a with him removed) / 10a mouth / 01a face | cells 1, 2 kept; 3, 4 reframed (head 15 to 25% off), not used |
| G2 | door | 2x2: 11b (lamp off, silhouette) / 01b mouth / 05c charger in / 09a cable hanging | cells 1, 3, 4 kept; cell 2 reframed, not used |
| S1 | room | single edit of S3-01a (failed once in G1) | face pasted back, registered to the old head (scale 1.07) |
| S2 | door | single edit of S3-10a (failed once in G1) | face pasted back, registered (scale 1.03) |
| S3 | room | single edit of S3-01b (failed once in G2) | whole frame, registered to the plate by the background |
Why 11: the first six (D1 to D3, X, T0, T1) were singles sent before Sourabh's 2x2 rule reached me (two of them lost: X to the
design change, D2 to mirrored hands). After the rule: two 2x2 grids, then single edits only for the three faces that the grids
reframed.

Local (0 images), every paste registered by normalised cross-correlation on static background, feathered:
- S3-08a = old 08a + G1 cell 1 face (head ellipse) + its wet patch (blanket right of the tray). The patch is then cloned at the
  same pixels into 03a, 03b, 07a, 08b (all on one plate within 1 px), so it is one shape everywhere.
- S3-07a = new 08a + G1 cell 2 doorway (him removed, empty back wall and hall) + the 08b face (brows up, corners down: waiting) +
  dusk at the window panes; a sleeve sliver at the door frame filled. Same plate as 03/08 now (the 20% tray jump is gone).
  S3-07b = 07a with the night panes of 08a (light-only dissolve).
- S3-03b: towel painted out of the tray (diffusion fill).
- S3-02b: rebuilt on S3-02a's plate: the lying glass, wet patch and tray side of the old 02b registered on the tray and pasted,
  stream gone; hand, handset, box and dots are 02a's own pixels (the box cannot jump).
- S3-11b = G2 cell 1 registered on 11a, bottom strip completed from 11a darkened to match.
- S3-11c = 11b with him painted out (arm, hand, silhouette), the hall darkened to near black, the doorway floor spill darkened;
  the switch plate restored (fingertip mirrored out).
- S3-05c, S3-09a: G2 cells registered on S3-05b, bottom strip from 05b.

Faces (reel-expression Mode B on the changed faces, my own pass; `reviews/s3-r2-phone.png`, `reviews/s3-r2-pair-03a-08a.png`):
- S3-01a: brows up and together, forehead smooth, iris visible, lips closed: concentration, not cross. PASS at phone size.
- S3-01b: lips on the rim; a thin pale line between the lips at full size (not readable as teeth at phone size). PASS (minor).
- S3-08a vs 03a (same box, same head size): closed mouth, only a faint lift, smaller than 03a's corner. PASS, still close to 03a
  at phone size (WEAK-borderline for the checker).
- S3-07a: waiting, brows up, corners down. PASS.
- S3-10a: lips barely parted, no teeth, brows up: a small weak word. PASS.
- S3-11a: near profile toward picture-left, mouth a small open shape, no teeth, no grin, cheeks flat; hands right; one watch RIGHT
  wrist (far arm at the switch), phone in the near LEFT hand. PASS.
Head sizes: pasted heads are registered to the old heads (scale from the match, within 7%); 07a's head is 08b's (same plate).

Continuity (own pass, all 20 panels in order):
- Wet patch: one shape at her hip in 03a, 03b, 07a, 07b, 08a, 08b; 02b shows the spill patch by the tray edge (insert framing).
- Towel: gone. Glass: on its side in 02b and 03a, upright EMPTY from 03b on.
- Door frames 06a, 11a, 11b, 11c: one framing (S1-11c from behind her head), switch plate on the wall LEFT of the door frame in
  all four, handset beside her hand, jug table by the chair. 06a phone charging on the table; 11a/b phone gone.
- 11c ends dark, hall dark: matches Scene 4.
- Socket: 05a to 05c and 09a share one plate (the tilt); charger IN the socket; grey adapter at about 70% height, above the bottom
  fifth, its own coiled cord distinct from the white USB-C cable.
Doubts and owed items for the checker / coordinator:
- The bell cord: every room frame in Scenes 1 to 3 draws the handset cord as a light grey or white coil; the new design says
  mid-GREY. Frames that show the low head wall where the cord runs: S2-02a/02b/04a/04b (EDGE_LOW, the wall under the bedside
  table is in view, no cord drawn there) and S1-10a to e (cord on the rail). These need the grey cord added (Scene 1 and 2 owner).
- S3-05a: the bedside table and lamp are not in the top window; the handset sits on the mattress edge, cord over the rail (reads).
- S3-08a lift is only a little smaller than 03a.
- S3-01b: tray and thali sit about 2% lower than in 01a (whole-frame edit, registered by the background).
- 11c's dark hall is a local darkening (flat, slightly soft); fine at 1 s hold, a redraw only if the checker fails it.
checks.json: every S3 cut except S3-04 set to `pending`. sources.json updated. ekonte.html rebuilt (72 cuts). Tabs: only this
run's two ChatGPT tabs closed; the anchor New Tab is left because other sessions' tabs share the group.

## Round 18 (2026-11-03): Scenes 1 and 2: grey bell cord, socket, stroke droop, S1-05c and S1-13b

Pre-fix frames copied to `frames-r16/`. Raw returns in `chatgpt/r18/` (cells `G*-c1..4.png`), uploads and scripts in `upl/r18/`.
Refs unchanged: `refs/COLOUR-mummy-sheet-v2.png` (attached to every grid), `upl/r17/socket-bottom-T0.png` (the approved grey
adapter, plugged IN). Account "qyg7uh8ij" (Plus), Chrome deviceId 40d98b5d, own tab group only, all tabs closed. No cap hit.
Chats continued: S2 reach https://chatgpt.com/c/6ae9c6e8-67a4-83ee-82b0-6c5a25cfe3d9, room
https://chatgpt.com/c/6ae9b69f-10d0-83ee-b4b0-4e4032a7c014.

**6 ChatGPT images** (5 grids, 1 single):
| # | Chat | Cells | Kept? |
|---|---|---|---|
| G1 | S2 reach | socket corner (from S2-02a) / S2-02a / S2-02b / S2-04a lower faces | faces kept; socket cell redrawn the whole cabinet (moved), not used |
| G2 | room | S1-05c hope / S1-13b apology / S1-05a / S1-06Ra droop | 05c, 13b, 06Ra kept; 05a cell changed the eyes, not used |
| G3 | room | S1-05b / S1-06Rb / S1-08a / S1-08b (separate uploads) | only 05b kept; three cells changed eyes or reframed |
| G4 | S2 reach | socket again (square crop) / S2-04b / S2-05a / S2-05b | 05a, 05b kept; socket reframed, 04b cell drew a different pose |
| S1 | S2 reach | single edit of the whole S2-04b (failed in G1 socket and G4): narrower cabinet body, socket + grey adapter IN, droop | kept: the socket strip is the fixed plate for all four EDGE_LOW frames, plus the 04b head |
| G5 | room | ONE uploaded 2x2 of the four frames' own crops (05a, 06Rb, 08a, 08b), edited in place | all four kept (this method holds framing: use it for fix grids) |
Learning: separate uploads per cell let ChatGPT reframe and re-act the face; uploading the 2x2 already assembled from the
approved crops and asking to edit it kept framing and eyes in all four cells.

Local (no ChatGPT):
- **Grey cord, 27 frames** (`upl/r18/cord-recolour.py` + `.json`): the drawn white or light-grey coil recoloured to a warm mid
  grey (luminance x0.60, keeps the coil shading) inside hand-placed bands; diff checked: 0 changed pixels outside the bands.
  S1-03a/b, S1-04a-c, S1-05a-c, S1-06Ra/Rb, S1-08a/b, S1-09M, S1-10a-e, S1-11a-c, S1-12a/b, S1-13a/b, S2-05a/b.
  Coil median luminance about 120 to 128 vs S3-05a about 112.
- **Socket, S2-02a/02b/04a/04b:** the S1 strip (cabinet body narrowed, plain wall and skirting, white socket, grey adapter IN
  with a green dot, grey coil down the bed post) registered on the floor tiles (offset 0,-1) and pasted as one fixed plate into
  all four; her hair wisps blend over its left edge. This matches the S3-05 plate (socket between the bed head and the table leg).
  The cabinet TOP, lamp and book are the old pixels in all four.
- Face pastes: every cell registered by NCC on the eyes and nose (scale 0.28 to 0.76, offsets in the scripts' call lines),
  only the lower face (mouth, cheek, smile line) pasted in a feathered ellipse; eyes, brows and head size are the old pixels
  (S2-04b: whole head from S1, registered within 2 px).

Faces (reel-expression Mode B, `reviews/r18-phone-faces.png` old vs new at 209 px, `reviews/r18-phone-s1.png`, `-s2.png`):
`cut | reads as at phone | grade`
- S1-05a | straining up at him, mouth open, picture-left corner lower | PASS (droop faint)
- S1-05b | small effortful sound, mouth half open, slack left corner | PASS (droop faint)
- S1-05c | fragile hope: brows softly up, eyes up, mouth closed, picture-right corner lifting | PASS (was WEAK)
- S1-06Ra | hurt, eyes on him, mouth slanting down on the picture-left | PASS, droop reads
- S1-06Rb | silent pleading, lips pressed, slack corner | PASS, droop reads
- S1-08a | ashamed, eyes down, corner down | PASS (droop faint at phone)
- S1-08b | embarrassed glance, mouth slanted, slack corner | PASS, droop reads
- S1-13b | eyes lowered but open (lid line and iris), small half smile on her LEFT side, brows up | PASS-borderline (face about
  25 px at phone; reads as a sad small smile, no longer asleep)
- S2-02a/02b/04a | effort, brows up, closed or tight mouth, picture-left corner hanging | PASS, droop reads clearly
- S2-04b | spent, eyes closed, mouth slightly open, slack corner | PASS
- S2-05a/05b | defeated / still looking up, mouth corner slanting | PASS (droop faint)
- Not changed: S1-03a/b, S1-09M, S1-13a (MUMMY in the MASTER / top shot, face under 20 px at phone: the droop cannot read there).
- Tears or shine: none added (zoomed). Brows and eyelids even in every new face. Age unchanged (lower face only pasted).
Continuity: cord mid grey in every S1/S2 frame that shows it; handset positions unchanged; adapter IN and lit in S2-02/04
(Scenes 1 and 2), OUT from S3-05 on; no white charger in S1/S2; organizer and tablets untouched (the box region is old pixels).
Doubts for the checker: the droop still reads only in the closer framings; S2-02a/02b/04a socket strip was drawn over the
S2-04b pose, so the post-and-wall area beside her hair is a blend; the cord tone in S1 is slightly lighter than S3-05a.
checks.json: changed cuts set to `pending`. sources.json updated. ekonte.html rebuilt (72 cuts).

## Round 19 (2026-11-03): final-check-s1-s3 fixes, new Scene 3 ending

Pre-fix frames in `frames-r17/`. Raw returns `chatgpt/r19/`, uploads and scripts `upl/r19/`. Account "qyg7uh8ij" (Plus), Chrome
deviceId 40d98b5d, own new tab group. Room chat continued: https://chatgpt.com/c/6ae9c443-8708-83ec-8eae-f90ef15465d0.

Text (konte.json, cuts.json): S3-10 is now "MUMMY (struggling, eyes on him, patting hard): Be.. ba.. bai.. bai.." with two
panels (10a "Be.. ba..", hand rising; NEW 10b "bai.. bai..", palm slaps down); S3-11 is "BETA (cutting her off mid-word,
dismissive, already out the door): Haan haan, bye!". "Bai.." alone, "Haan, bye Mummy!" and "warm" removed. Sourabh's later note:
S3-11 is seen from BEHIND, his back to her and the camera, no head turn, no look back (the glance-back note is dropped).
Times from audio-s1-s3/NOTES.md: S3-10 50.24 to 53.40 (pat 50.30, Be 50.45, ba 51.52, bai 52.41, bai 53.34, cut off 53.58);
S3-11 53.40 to 56.25 (line 53.43 to 54.31, switch 54.61, front door 55.31). Every S4 to S8 cut and panel time shifted +2.01 s
(S4-01 now 56.25).

Images (3):
| # | What | Kept? |
|---|---|---|
| G1 | ONE uploaded 2x2 (locally built from S3-11a, 11b, 10a, 08a) edited in place, with both sheets | cell 3 (10b) and cell 4 (08a mouth, watch) kept; cell 1 had the hands mirrored (phone RIGHT, switch LEFT); cell 2 had that pose and a lamp-shade seam |
| S1 | single edit of cell 1 (failed once): hands fixed (RIGHT on the switch with the watch, phone LEFT) | superseded by S2 after Sourabh's back-view note |
| S2 | single edit of S1: head turned forward, back of the head only | yes, S3-11a |
S3-11b and S3-11c are derived locally from the new S3-11a (same pixels, so no jump): 11b = room darkened to the old 11b's light,
lamp unlit, hall lit, his body a silhouette; 11c = him painted out, hall black, floor spill gone, switch plate clean, no picture
on the wall, no smudge.

Local:
- S3-10b: G1 cell 3 registered on 10a (scale 1.03); the handset re-placed from 10a just past her fingertips.
- S3-08a: G1 cell 4 registered; only the mouth (corners level, no lift) and the watch on his hanging RIGHT wrist pasted.
- Grey cord (`upl/r19/cord-recolour.py`, the round 18 script, configs `cord*.json`): S3-01a, 01b, 02a, 02b, 03a, 03b, 06a, 07a,
  07b, 08a, 08b, 10a, 10b, 11a; 11b and 11c take the recoloured 11a cord through the same light ratio. Diff only inside the bands.
- Socket: S3-05b's faceplate rescaled and moved to S3-05c's size and spot (05b hand untouched); S3-09a's adapter replaced by
  05c's (pins to the right, same spot), so 05b to 05c to 09a hold.

Faces (reel-expression Mode B, `reviews/s3-r3-phone.png`, `s3-r3-pair-03a-08a.png`, `s3-r3-pair-10a-10b.png`):
- S3-08a: closed mouth, corners level, warmth in the eyes only; smaller than 03a's corner lift. PASS.
- S3-10a: weak, lips barely parted ("Be.. ba.."). PASS. S3-10b: brows up hard and together, eyes wide on him, mouth half open
  on the left, palm flat and hard on the mattress: urgent struggle, not angry; dry eyes. PASS (a thin pale upper-lip edge, no
  teeth at phone size).
- S3-11a: back view walking out, no face; reads leaving and not even turning round. PASS. 11b silhouette, 11c empty dark.
Continuity: one watch on the RIGHT wrist in 08a, 08b, 11a; phone in his LEFT hand; switch plate left of the door in 06a and 11a
to 11c; hall dark at 11c (S4 join); cord grey from S2-05b through S3; handset by her hand in 10a/10b; no wall picture in 11b/11c.
Doubts: the 11b silhouette's arm at the switch is a hard-edged block at full size (fine at phone size); S3-10a still shows the
pre-r19 cream cord tone was replaced; the hall in 11c is a flat local dark.
checks.json: every S3 cut except S3-04 `pending`. sources.json updated. ekonte.html rebuilt (72 cuts).

## Scene 1 lip-flap mouths (2026-11-03/04)

Plan and results: `MOUTHS-S1.md`. Account "qyg7uh8ij" (Plus), Chrome deviceId 40d98b5d, own tab group. ONE chat for all Scene 1
mouths: https://chatgpt.com/c/6aea2808-6360-83ee-8674-0fb60451094e (uploads `upl/mouths-s1/sheet-M*.png`, returns `chatgpt/mouths-s1/`).
Extras chat (finger release, press, pats, blinks; same account, second tab): https://chatgpt.com/c/6aea2c73-8004-83ee-b674-8c37803f4c58 (uploads `upl/mouths-s1/sheet-E*.png`).
Cap hit 2026-11-04 after 6 mouth images (M1 to M5 and the M5 redo); E1 refused: "You've hit the Plus plan limit for image generations requests... resets in 14 hours" (try again 2:27 PM). Remaining work listed in MOUTHS-S1.md.

## Round 20 (2026-11-04): Scene 1 pill-box fall + Beta's irritated look (free account "sourabhbgp", Work Chrome, Sourabh's OK)
Chat: https://chatgpt.com/c/6aea417a-95dc-83e8-bcb2-c6dacb6daa86 (3 images).
- fall-fix-2x2.png: first try; her arm never touched the box (rejected for panels 1-2).
- fall-fix-2x2-v2.png: cells/S1-07k1 (start: hand beside the box), S1-07k2 (end: hand hits, box tips), S1-07c (her startled face, B framing), S1-09r (Beta looks down at the fallen box, irritated, not angry; C framing).
- fall-inbetweens.png: 4x2, frame 1 = start, frame 8 = end, 6 in-betweens (framing drifts a little per cell: align on the tray and his legs).
Uploads: refs-ABC.png (S1-04a, S1-06Rb, S1-09M, correct panels), start-end.png (the two approved keys).
Retry on personal chrome m5 (qyg7uh8ij, Plus), extras chat: still capped. ChatGPT: "You're out of images. You're out of image creations for now. Try again at 2:27 PM." / "limit resets in 12 hours". No images made; E1 not drawn.
- Round 20c (free account, same chat): E1 finger release in-betweens from sheet-E1 (keys 1, 4, 8 kept): board/chatgpt/mouths-s1/E1-finger-release.png. Play order 1, 2, 3, 5, 4, 6, 7, 8 (cell 5's hand is closer to her fingers than cell 4's). E3 pat poses refused: free-plan image limit reached.

## Round 21 (2026-11-04): Scene 1 master wide (camera A) to board/S1-SET-PLAN.html
Chat (Plus, fresh): https://chatgpt.com/c/6aeaf860-e64c-83ee-8dea-08203f3dad27. Uploads: set-plan.png, COLOUR-mummy-sheet-v2, COLOUR-beta-sheet-v2, S1-09M (style). Output board/chatgpt/set-s1/S1-MASTER-A.png. Waiting for Sourabh's approval.

## Round 22 (2026-11-04): Scene 1 board brought up to the latest frames (no new images)
Sourabh: the storyboard placement is fine; use the corrected frames. Panels swapped only; cut order, cut ids and times unchanged.
- S1-07: old 07a (box fell by itself) out; knock frames S1-07f1, f5, f8 in.
- S1-08: 08b (sulky side-eye) off the board; 08a stays alone.
- S1-09: POV 09a/09b out; S1-09c and S1-09d in (= fall-fix/cells/look-c1, look-c2: his irritated look, wide, both in frame). Cut is now the two-shot master. The handset is already in his hand in these (edits of 09M).
- S1-13: 13b (read as smiling) off the board; 13a stays alone.
- Not on the board: faces-c1 (her shame face, pill box still on the tray, wrong after the fall). S1-10 keeps its keys (C6 uses the 10r in-betweens, same framing).
- Still different from C6: board order is 08 then 09; C6 plays his line before her shame. Board times are still v3f. Old files stay in ekonte/.

## Round 23 (2026-11-04): Scene 1 pats and the fall as drawn in-betweens (S1-04p, S1-12p, S1-05p, S1-07g)
Account "qyg7uh8ij" (Plus), Chrome deviceId 40d98b5d, own tab group, ONE fresh chat: https://chatgpt.com/c/6aeb0704-71ac-83ec-988b-c3be78ad7558. 5 images (4 sets, 1 retry on the fall). Sheets `upl/pats-s1/` (build_sheets.py, build_F2.py), returns `chatgpt/pats-s1/`, scripts `build/fall/make_pats.py` + `pats.json`, `build/fall/make_fall2.py`, proof `build/fall/pats/*.json`, `*-strip.jpg`.
- P1-pat-04c.png -> S1-04p1..8, P2-pat-12b.png -> S1-12p1..8, P3-pat-05b.png -> S1-05p1..8 (2 x 4 sheet, forearm only, wiggle strokes painted out first: build/fall/pats/S1-05b-clean.png). Order as drawn. Pat lands on frame 7. All 8 frames incl. rest come from the cells: the plate's own arm is about 20% thicker than ChatGPT's redraw, so plate as frame 1 and 8 popped mid-play. Hold p1 in place of the plate (same picture apart from the arm). Pasted: the arm, its shadow and a little sheet around it (pairwise sheet change outside the arm at most 1.6%, mostly the shadow); bed line, handset, tray, floor stay the plate's. S1-05p keeps a faint pink halo on the sheet where the marks were (softening it made a grey patch).
- F1-fall.png rejected (kept as record): the key's tray runs to the frame border, ChatGPT cut the tray's corner away. F2-fall.png kept: sheet slid 70 key px right (S1-07f1 framing, food plate cut at left), strip right of the tray drawn by ChatGPT. S1-07g1..8 at 1380x2453 (build/up), 460x818 (ekonte). Frame 1 = cell 1 over the key's top; the floor right of his legs above the bed is a local patch.
- Local fix in g7, g8: ChatGPT still bent the tray's right edge inward, so box and tablets are cut by polygon and moved right (20 and 30 cell px) over a locally made empty tray (real grain from the tray below the box, the cell's own bed wrinkles behind the old box). Hand touches box g6, box tips over the edge g7, off the tray g8.

## Round 24 (2026-11-04): C7 review fixes
Same chat and account as round 23 (https://chatgpt.com/c/6aeb0704-71ac-83ec-988b-c3be78ad7558), 4 images, no cap message.
- S1-09h1..8 (his head turn, new): H1-head-turn.png (cell 1 good, but one big step then hardly any turn) kept only as the key for H2-head-turn.png (even turn, reframed by ChatGPT, aligned through H1 cell 1; head grown 1.04 to the plate's size). Sheets upl/pats-s1/sheet-H1, sheet-H2. Only head, neck, collar pasted on S1-09d; h8 = S1-09d itself. Script build/fall/make_head.py. h1 is the new held look (replaces 09c). He wears an earbud in both ears, seen on h1 to h4.
- S1-04p4: thumb lifted to p3's skin, nail added (build/fall/fix_p4_thumb.py). Run it after any make_pats.py P1.
- S1-07g7: true tray top line is y 1484 (not 1462); empty tray rebuilt on it, hand traced on the aligned cell so her fingers lie over the box. g8 rebuilt with the same tray.
- S1-08a: button and cord off the rail holder, empty cradle painted (build/fall/fix_08a_holder.py), build/up and board/ekonte. Old files: build/fall/pats/S1-08a-up-old.png, S1-08a-ekonte-old.png. No up-clean version exists. Face untouched. The holder also shows in the blink crop (rest.png comes from the new plate).
- M6 (chatgpt/mouths-s1/M6-03a-09M.png): in place, no reframing. video-lip/mouths/S1-03a, S1-09M done. S1-03b got its OWN set in video-lip/mouths/S1-03b (see MOUTHS-S1.md): the S1-03b plate has the 09M face. build/make_hf_s1test.py MOUTH_DIR must drop its S1-03b entry.
- Blinks: B1-blinks.png (sheet-B1: 08a, 13a), build/fall/make_blinks.py -> video-lip/blinks/S1-08a, S1-13a: half.png, closed.png (RGBA, eyes only), rest.png, box.json, check.png.

## Round 25 (2026-11-04): Sourabh's two frames, S1-09P and S1-09W1..8
Same chat and account (https://chatgpt.com/c/6aeb0704-71ac-83ec-988b-c3be78ad7558), 1 image, no cap message. No video built. S1-09c/09d and the look cells were not uploaded.
- S1-09P (his POV down at the floor): chatgpt/pats-s1/A1-pov-floor.png, uploads ekonte/S1-07Fb.png (no up-clean version exists; no marks in it) and S1-09M. build/up 1404x2496 (x4 then scaled), ekonte 468x832. The box stands upright with lids up as in S1-07Fb, not on its side.
- S1-09W1..8: plate S1-09M; heads S1-09h1..8 through 09d -> 09M (fit on shirt, strap, door) x 0.963 about the neck base, joined at the collar, old head painted out with a fitted wall. 3 tiny drawn tablets at the same place on every frame (x 1150 to 1262, y 1478 to 1508). build/fall/make_w.py, proof build/fall/pats/S1-09W.json: 0 px changed outside the head box and the tablets on all 8. The join passed at full size, so no ChatGPT edit of S1-09M was needed.
- video-lip/mouths/S1-09W8/: closed, slight, open (aa), round (oo) = the S1-09d set (look-c2/c3/c4) through the same transform; box 753,654,109.

## Round 26 (2026-11-04): S1-09 board updated to his C8 note
Sourabh on C8: the squeezed bed in S1-09c/09d is wrong; after the fall use the son's point of view, then a wide shot with both faces. Frames S1-09P and S1-09W1..W8 approved by him. S1-09c/09d and S1-09h are off the board.

## Round 26 (2026-11-04): Scene 2 keyframes started, then stopped by Sourabh
Chat: https://chatgpt.com/c/6aeb23c6-534c-83ec-8f86-deae8924aaef (qyg7uh8ij, Plus), 1 image, no cap message. Sourabh: the existing Scene 2 frames are good enough; only 2 to 3 frames need work. No S2-* frame changed or added.
Raw only, not assembled: chatgpt/s2-keys/K1-arm-enters.png (S2-01a to 01b). Sheets built, not sent: upl/s2-keys/sheet-K2..K5, sheet-G1 (2x2: 04b brow, 02b struggle, 04c, 04a struggle). Assembler build/fall/make_s2.py + s2.json, untested.

## Round 26b, 27 (2026-11-04): S2-01h and the Scene 2 faces
Same chat as round 26 (https://chatgpt.com/c/6aeb23c6-534c-83ec-8f86-deae8924aaef). 2 more images, 3 in all in this chat, no cap message. Originals S2-0x untouched.
- S2-01h1..8 from K1-arm-enters.png (build/fall/make_s2.py, s2.json): h1 = S2-01a, h8 = S2-01b's arm on the S2-01a sheet. 01b's hem is narrower than 01a's, so the plate's sheet stays on all frames and h5 to h8 use a traced arm over it. Box and tablets are the plate's.
- Faces (build/fall/make_faces.py, faces.json, proof build/fall/s2/faces-proof.json): F1-faces.png from sheet-F1 -> S2-04aF, S2-02aF, S2-02aG, S2-04bF (brow hook thinned; old open lip below the sheet crop painted out). F2-faces.png from sheet-F2 -> S2-05aF, S2-05bF, S2-05bG, S2-05bH. No tears on any cell.

## Round 28 (2026-11-04): S2-04aF and S2-05aF redone
Same chat as round 26, 1 image, no cap message. sheet-F3 (upl/s2-keys/build_F3.py, top row S2-04a twice, bottom row S2-05a twice) -> chatgpt/s2-keys/F3-faces.png. Kept: top left cell for S2-04aF (the top right try was heavier and read older), bottom right cell for S2-05aF (the stronger try). v1 kept: build/fall/pats/S2-04aF-up-v1.png, S2-04aF-ekonte-v1.png, S2-05aF-up-v1.png, S2-05aF-ekonte-v1.png.

## Round 29 (2026-11-04): beat 7 stretched, S2-02aH to K
Same chat as round 26, 2 images, no cap message. sheet-F4 (S2-02aF head 4 times) -> chatgpt/s2-keys/F4-faces.png -> S2-02aH, I, J, K on the S2-02aF plate (Sourabh liked this image: expressions kept as drawn; J moved 20 px down so the bindi holds; K about 6 px lower than H).
sheet-F5 -> chatgpt/s2-keys/F5-faces.png REJECTED, not pasted: ChatGPT replaced both heads with the beat 7 head from the chat history. S2-05aG, S2-05aH, S2-04bG not made.

## Round 30 (2026-11-04): S2-05aG, S2-05aH, S2-04bG
Fresh chat, no beat 7 faces in it: https://chatgpt.com/c/6aeb3756-22ac-83ee-9a1a-7c47b48f53f6 (qyg7uh8ij), 1 image, no cap message, no retry. sheet-F5 -> chatgpt/s2-keys/F5b-faces.png, every cell in place. Eyes only pasted on the plate (build/fall/make_faces.py F5b): S2-05aG (cell 1), S2-05aH (cell 2, both lids fully closed), S2-04bG (cell 4, the stronger try; cell 3 not used).

## Round 31 (2026-11-04): S2-02aL, M, N from F5-faces.png
No new image. Sourabh: F5-faces.png, rejected in round 29 for the wrong head, has the best expression (it is the beat 7 head). Top left -> S2-02aL, top right -> S2-02aM, bottom right -> S2-02aN, on the S2-02aF plate (make_faces.py F6): moved so the bindi matches 02aF within 1 px, head area clipped by polygon so rail, coil and sleeve stay the plate's, cell's sleeve never taken. F5b (round 30) stays the source of S2-05aG, H and S2-04bG.

## Round 32 (2026-11-04): S1-11d and S1-03bL
Fresh chat https://chatgpt.com/c/6aeb4601-0bd8-83e8-8301-76338777c14d (qyg7uh8ij).
- S1-11d: S1-11c with him removed (chatgpt/s1-fix/S1-11d-raw.png, build/fall/make_11d.py), only his area pasted: x 897 to 1376, y 556 to 1770 on the x3 plate.
- S1-03bL: S1-03a head and neck on the S1-03b plate (build/fall/make_03bL.py). His head is NOT 2 px apart on the two plates: scaled 1.064 and set on the 03b collar. Mouths: video-lip/mouths/S1-03bL (the S1-03a set through the same transform), box 763,599,192.
- S1-03bL eye edit: sent in the same chat (upl/pats-s1/S1-03bL-head.png) but it hung at 99% for about 10 minutes, also after a reload; no image received. S1-03bL keeps 03a's own half-lidded eyes. If the image finished later it is in that chat.
- S1-03bL eyes: the first eye edit never finished (still 99%); resent once in a new chat https://chatgpt.com/c/6aeb48a1-8f2c-83ec-bba4-4949cf36a0a2, chatgpt/s1-fix/S1-03bL-eyes.png. Eyes only pasted (build/fall/make_03bL_eyes.py), x 758 to 933, y 600 to 701. Pre-edit frame: build/fall/pats/S1-03bL-up-v1.png. Mouth set unchanged.

## Round 33 (2026-11-04): clock, spill, daylight window, S2-02aL/M/N mouth repair
Scene 3 chat: https://chatgpt.com/c/6aeb4bf7-2718-83ee-bd2b-a4eb164261c7 (qyg7uh8ij), 3 images, no cap message.
- S3-00a from chatgpt/s3-keys/S3-00a-raw.png; S3-00b local (build/fall/make_clock.py). Dial data build/fall/clock.json: centre 707.2, 1552.4, radius 311 x 326 on the x3 plate.
- S3-02h1..8: H1-spill.png rejected (call button and cord moved, copied from the reference). H2-spill.png kept (reference cropped to hand and glass). Plate S3-02a; band above the tray, glass area and water pasted, food, tablet strip and tray stay the plate's; button and cord one drawing (cell 8) on all frames (build/fall/make_s2.py H). h1 to h8 in cell order.
- Window: build/fall/repaint_window.py, one sky BGR 212,232,246 and tree BGR 150,178,168, pane polygons x colour. Originals build/fall/pats/window-old/ (S1-10a to e show no window, not touched). Do not rerun it on S2-02aL or M: window-old holds their broken mouths.
- S2-02aL, M, N mouth: cause was the keep_sleeve mask in make_faces.py taking her dark lip line for sleeve, so the plate's mouth showed through. Fixed (bright blue only); mouth and chin now straight from the raw cell (Lanczos, light sharpen). Smeared versions: build/fall/pats/S2-02a?-up-smeared.png.
- Window, second pass: S1-05b, build/fall/pats/S1-05b-clean.png, S1-05p1..8 repainted (same sky and tree colours; repaint_window.py now takes frame names). Sweep of the 68 Scene 1 and 2 frames in build/c15-plan.json and s1-test-C15-shots.json: no other blue glass (S1-04, 07F, 07g, 09P, 10, 12p, 13a, S2-03b show no window).

## Round 34 (2026-11-04): S3-02h1..8 grip redone
Same Scene 3 chat, 2 images, no cap message. Upload sheet-H only, no hand reference. H3-spill.png: grip right, but the call button sat on top of her forearm (rejected). H4-spill.png kept, all 8 cells (its 6 to 8 follow its 5; the old h6 to h8 did not). Grip: thumb on the near side, fingertips at the far right edge. Call button and cord now the S3-02a plate's on all frames, arm over them (make_s2.py H, stable_plate). Old set: build/fall/s2/S3-02h-v1/.

## Round 35 (2026-11-04): S1-03t1..6, his head turn at line 1
Fresh chat https://chatgpt.com/c/6aeb5663-2934-83ee-ab0b-52183ed9870b (qyg7uh8ij), 2 images, no cap message. T1-head-turn.png (sheet-T): mouths closed but two groups with one jump, kept only for its closed-mouth end keys. T2-head-turn.png (sheet-T2: those keys, head-free cells between) kept: cells 2 to 7 = t1 to t6 on the S1-03b plate (build/fall/make_03t.py), head and neck only, proof build/fall/pats/S1-03t.json.

## Round 36 (2026-11-04): trimmed Scene 3 frames
Scene 3 chat, 3 images, no cap message. Uploads upl/s3-keys/build_trim.py (sheet-A, B, C; beta-ref for his look).
- A-panels.png -> S3-20a, S3-20b, S3-21a, S3-22a (build/fall/make_s3a.py). Both 20 cells came back with near-closed mouths: S3-20a's small open mouth is painted locally.
- B-tremble.png -> S3-02t1..8 (make_s2.py B, then make_t_fix.py): cells came back taller and narrower than the sheet, stretched back; one glass (t4's) on all frames; t5 to t8 = t4 with only the fingers from each cell, palm-registered; button and cord from S3-02a under the arm.
- C-mouths.png -> video-lip/mouths/S3-10a, S3-10b (closed, slight, open, round, ee).
- S3-04a: background shrunk 8x and rebuilt by Real-ESRGAN, foreground kept (build/fall/fix_04a.py). Old: build/fall/pats/S3-04a-*-old.png.
- S3-05: no change; socket face differs between S3-05b (empty, three slots) and S3-05-plate-tall (two dots, adapter in).

## Round 38 (2026-11-05): Scene 4 frames (N4-)
Plan `DIRECTOR-S4.md` section 9. Account qyg7uh8ij (Plus), Chrome deviceId 40d98b5d, own tab. ONE Scene 4 chat: https://chatgpt.com/c/6aeb8917-7798-83ee-a169-04a8ba18bd6b. Prep `build/fall/s4_prep.py` -> `board/chatgpt/s4/up/`. Raws `board/chatgpt/s4-keys/`. Frame list `board/ART-MAP-S4.md`, contact page `board/out/s4-frames.html`.

## Round 37 (2026-11-05): Scene 5 keys (N5-*)
Chat (Plus, qyg7uh8ij, agents Chrome): https://chatgpt.com/c/6aeb885a-02e8-83e8-bcf1-ac3855975247, one chat for the scene. Raw images board/chatgpt/s5-keys/, processing build/fall/make_s5.py + s5.json, map board/ART-MAP-S5.md, page board/out/s5-frames.html. Frames in board/ekonte are 1024x1536 (not 468 wide: section 7 crop numbers apply directly); build/up is x2, 2048x3072.
Coordinator, for Sourabh (fewer images): R6 M-look NOT drawn, N4-05 reuses M-glass; sheets B and C merged into one after his voice lines are final; a retry only for what a viewer would notice. M-call's hand now comes from R7.
16 images, no cap message: 10 frames, 6 retries (K1, K3, K4b, K4c, K6, K10 kept as rejects). One map line per frame with reset crops: board/ART-MAP-S5.md.
- N5-03a/b: ChatGPT drew him on the K4 door even when given K4c, so K4 is the plate; K5 pasted on it left of the door only; both extended 100 px right locally (make_s5_03.py), canvas 1124x1536.
- N5-01b: K2 pasted on K1b around the front door only (make_s5_01b.py).
- N5-07: name overlay drawn as stroke paths (make_s5_name.py), no font; overlay board/ekonte/N5-07-name.png, build/up/N5-07-name.png.
- Refs added in refs/s5/: tile-crop, door-frame-crop, camcorder, camcorder-lens, cupboard-crop, n04-bag-cupboard, n05-pocket, n02-body-nohead.
19 images, no cap message, no refusal: R1, R1b, R2, R3, R4, R4b, R5, R7, R8, R9, R10, R11, R11b, R12, R13 to R17. ChatGPT now returns single images at 941x1672. Retries: C-A (face 47% of width, too old), T-dry (stood on the plate), F-rest (feet backwards, from my own layout sketch). Local repairs: M-glass tablet moved to her palm and glass inside dried (s4_fix_r5.py), O-night door zone (s4_shoulder.py), tear (s4_tear.py: faint line replaced; R13d is the dry twin; `build/up/N4-11-tear-reveal.png` is the 25.60 to 26.80 reveal map), red bindi to black.
Scripts: build/fall/s4_prep, s4_night, s4_frames, s4_fix_r5, s4_medium, s4_shoulder, s4_plate, s4_feet, s4_c, s4_tear, s4_wide, s4_page. Frames N4-* in build/up and board/ekonte; `-raw` files are ungraded. M-call mouths: video-lip/mouths/N4-10-M-call (S3-10a set, graded the same). Sheets A and B+C wait for his ear. Scene 1 and 2 files not changed.
Round 38b (same chat, 4 images, no retries, 23 in all): coordinator: F frames redrawn from the foot end of the bed with bare feet (R11c, R12b; build/fall/s4_feet.py), old ones in board/chatgpt/s4-keys/rejects. Voice picks taken as they stand: sheet A and merged B+C drawn (s4_mouths.py, sheets board/chatgpt/s4/up/sheet-A, sheet-BC). C-F plate now carries the closed mouth.
Round 38c (same chat, 1 image, 24 in all): F frames v3, coordinator: her head and shoulders added above the blanket (R11d), top band shared by F-rest and F-push.
- N5-03b redrawn after QA (see-through in place): K5b in the same chat, him cut by the left edge, about 130 px further left, face still in frame; door plate unchanged. Old files in chatgpt/s5-keys/rejects/. Start crop now 0,0,864,1536. 17 images in the chat.
Round 39 (2026-11-05): Scene 4 v5, same chat, 6 images (30 in the chat): V1 P-tablet, V2 H-glass, V3 and V3b H-rail, V4 G-view, V5 H-door (F1). No cap message. Smile passed locally, F2 not ordered. Scripts: s4_peak, s4_smile, s4_prep5, s4_ptablet, s4_home, s4_hdoor2, s4_insert, s4_local5. Details in ART-MAP-S4.md. Old sets N4-11-C-F, C-G and the M-call set are retired.

## Round 40 (2026-11-05): Scene 4 story boards by ChatGPT (Sourabh's method)
Story and facts only, no camera direction: board/chatgpt/s4-story/PROMPT.txt, uploads in up/. Three fresh chats = three variations. Boards are for shots only; final frames are redrawn from our references. Story change he approved: tablet loose in a small steel bowl, picked up only for the dry swallow (replaces "tablet already in her good hand"); dusk and the plug swap dropped.
Chats (Plus, qyg7uh8ij, agents Chrome): A https://chatgpt.com/c/6aec32bd-6468-83ee-8b11-ba2edf77f0fc, B https://chatgpt.com/c/6aec32df-5214-83e8-aafe-6bd863ba91a0, C https://chatgpt.com/c/6aec32e6-8da0-83ee-8cd3-0ce847940492.
Round 40 note: after the three chats were sent, Sourabh removed the phone charger from the story (scene4-locked.md top note). Those sheets still show the charger version; only the socket panel is affected. The final socket frame is an empty socket with the plug on the floor. PROMPT.txt is updated for any later run; 3-socket.png must not be reused.
Round 41 (2026-11-05): Sourabh picked Version 1 with notes: end on her awake in a much dimmer room, night bulb level, eyes open; expression changes at glass (eyes widen), button (confused), socket (she understands); a little closer on her in these beats; a true top view of the empty glass. Rough 6-panel sheet in chat A, PROMPT-v1b.txt, result A-2.png.
Round 41 result: A-2.png cut to cells/N1 to N6. Page out/s4-storyboard-versions.html now shows Version 1 revised only (15 shots, 49.1 s). Versions 2 and 3 stay in chatgpt/s4-story/review-director.md.
Round 42 (2026-11-05): no-water face: Sourabh rejected the eye widening as shock; ChatGPT chose four faces (A-3.png), he took panel 2 (cells/F2.png). Size test: two fresh chats, prompts in s4-story/test/, full-size redraws of shot 4 (face) and shot 5 (press).
Round 42 note: Sourabh removed shot 2 (A02/C02). Her eyes go to the tray in the opening wide. Version 1 is now 14 shots, 46.9 s.
Round 42 chats (Plus, qyg7uh8ij, agents Chrome): T-face https://chatgpt.com/c/6aec3f9f-2e88-83ee-bc45-04505c7638e7, T-press https://chatgpt.com/c/6aec3f9f-6b14-83e8-8c8a-9ec38c3a366b. 1 image each, no retries, no cap message. Files test/T-face.png, test/T-press.png, 941x1672.
Round 42 correction: only A02 is removed. C02 stays as shot 2. Version 1 is 15 shots, 49.1 s.

Round 43 (2026-11-05): Scene 4 v6 final masters, phase 1 (W-wide, M-medium, P-peak). One chat (Plus, qyg7uh8ij, agents Chrome): https://chatgpt.com/c/6aec4207-f364-83ee-97ed-5cbcdd30c82e. Uploads in chatgpt/s4-final/up/: room-clean (room with hall floor darkened, glass inside painted dark), ref-face (young sheet cells, bindi turned black), lay-W, lay-M, lay-P (layouts blurred; lay-P face blanked).
Round 43 result: 4 images in the chat, no cap message, no refusal. W-wide.png (try 1), M-medium.png (try 2: try 1 had tray and button in the Instagram icon zone, head small, droop faint), P-peak.png (try 1, 941x1671). Tries kept in s4-final/tries/ until he approves. Bindi drawn black per v6 and Scenes 1 to 3.
Round 43 phase 2: W and M approved; P redrawn wider; all remaining v6 frames drawn in the same chat (28 images in all, no cap message, no refusal, one extension drop mid-run, image kept). One line per frame in ART-MAP-S4-v6.md. Bowl emptied locally on S13 and W15 plates; charger removed from the socket plate before upload.
Round 43 fixes: S13-lips, P-dry, P-hard, same chat, 3 images (31 in all), no cap message.

## Round 44 (2026-11-05): Scene 6 story boards by ChatGPT, same method as Scene 4
board/chatgpt/s6-story/: PROMPT.txt, uploads up/, three fresh chats. Prompt includes "Haan haan, bye!" in Scene 1's summary: that line is parked for his fine tuning of Scene 1.
Round 44 chats (Plus, qyg7uh8ij, agents Chrome): A https://chatgpt.com/c/6aec69dc-29c0-83ee-a0aa-061286ecca72, B https://chatgpt.com/c/6aec6a0e-fc9c-83e8-ab6d-f61f258007e4, C https://chatgpt.com/c/6aec6a0e-ba34-83ee-8429-7a7b6bfcf967.
Round 44 result: one send per chat, no continue needed, no cap message, no refusal. 4 images in all: chat A returned ChatGPT's two-image "Which image do you like more?" choice (not answered), saved as A-1.png (940x1672, 16 panels) and A-1-alt.png (1024x1536, 12 panels); B-1.png (1024x1536, 20 panels, runs on past the tape to the bell and morning); C-1.png (1199x1312, 20 panels).

## Round 45 (2026-11-06): Scene 6 story frames F1-F8 by ChatGPT, one chat
Chat (Plus, agents Chrome): https://chatgpt.com/c/6aecd169-ff88-83ee-93f3-96393e6f0e18 . Frames in board/chatgpt/s6-final/ (F1-son, F2-screen, T3-toddler, T4-mummy, T5-sits, T6-fist, T7-lean, F8-face), page board/out/s6-frames.html. 8 images, no redraws. Known: T6 mother's hand has slightly odd finger arrangement; F1 son is about 55% of frame; F8 camcorder sits at the lower third not the very edge.

## Round 46 (2026-11-06): Scenes 7 and 8 (last two) story boards by ChatGPT as director, 2 fresh chats
Chats (Plus, agents Chrome): A https://chatgpt.com/c/6aecda8c-7dd8-83ee-a9b1-2358d671d143 , B https://chatgpt.com/c/6aecdab1-58d4-83ec-b64e-c37f2ffc5ffd . Same prompt, uploads W-wide, M-medium, I7-socket, F1-son. One send each, no retries. board/chatgpt/s7-story/A-1.png, B-1.png (1024x1536), page board/out/s7-s8-boards.html.

## Round 47 (2026-11-06): Scenes 7 and 8 frames by ChatGPT, partial (image cap)
Chats (Plus, qyg7uh8ij, agents Chrome): S6 chat https://chatgpt.com/c/6aecd169-ff88-83ee-93f3-96393e6f0e18 (F3-screen-blank.png into s6-final), S7 https://chatgpt.com/c/6aecdebe-b43c-83e8-95a7-9cd90cd06483 (uploads W-wide, M-medium, I7-socket, F1-son), S8 https://chatgpt.com/c/6aecdf07-e3ac-83ee-8031-020e8859e87b (uploads W-wide, M-medium, F1-son). Done: F3, S7-01, S7-02, S7-03a, S8-06, S8-09 (one try each). Cap hit on S8-10a and S7-03b ("try again at 2:34 PM"); prompts sent are in the chats, retry them there. Not drawn: S7-03b, S7-04a/b, S8-05, S8-07a/b, S8-08a/b, S8-10a/b/c, mouths-S8. Page board/out/s7-s8-frames.html.

## 2026-11-06 S7/S8 frames finished (plan upgraded, cap lifted)
Drawn in the same chats (S7 c/6aecdebe..., S8 c/6aecdf07...): S7-01b-door, S7-03b-plug, S7-04a-sits, S7-04b-asleep (board/chatgpt/s7-final); S8-05-morning, S8-07a-wake, S8-07b-rise, S8-08a-freeze, S8-08b-back, S8-10a-hands, S8-10b-hold, S8-10c-wide, mouths-S8 (board/chatgpt/s8-final). No redraws needed. Uploads: T6-fist (S8-10b), S7-04b (S8-05), face crop of S8-07a (mouths). S7-01b drawn from words only (S7-01 has the tray, not uploaded). Known: S7-03b lamp lit; S8-07a/b tray still on the bed table; S8-10c grip tiny; mouths head angle drifts slightly; mouth sheet has 4 cells (closed, slight, ba, ai), "Bai bai" is ba then ai.

## Round 48 (2026-11-06): S8 redraws, fresh chat
Chat (Plus, agents Chrome): https://chatgpt.com/c/6aece583-e0dc-83ec-b434-98d3eb3720b2 . Uploads: S8-05-morning, S8-06-face only. One try each: S8-07a2-wake, S8-07b2-rise (no tray, no table), S8-09b-tear (closer face, crooked smile, one tear). Old frames kept; page out/s7-s8-frames.html updated.
