# Reel eight "Bai...tho": handoff (2026-11-04, end of session)

Next session: **Scene 1 only.** Sourabh will first go through the storyboard (`board/out/ekonte.html`) and give his
notes; start Scene 1 work from those notes. **Reuse the existing frames** (80 to 90% are right); fix only the wrong ones.
Do not redraw from scratch (the ChatGPT image cap costs 12 h).

## Where things stand
- **Script** `concepts/merged-v3.md` locked. **Audio** for S1 to S3 approved earlier; the edit re-timed it (same takes).
- **Best edit so far:** `render/s1-s2-C6-M8.mp4` (Scenes 1 and 2, 45 s), picture C6, music "In This Moment".
  Sourabh: C was "around 70%"; transitions better (each Beta line starts on him, camera travels to her).
- **Music:** "In This Moment" (Scott Buckley, CC BY 4.0) is the pick for now, section 0:02 to 0:32, entering at 15.60
  (he liked that entry). Credit: `Music: "In This Moment" by Scott Buckley, released under CC-BY 4.0. www.scottbuckley.com.au`.
  Rejected: M1 to M7 (Pixabay flute, flute+piano, Dhaka, Sad Violin, Tanpura & Sarangi, Lyria L1, L3). Lists:
  `music/v2/`, `music/v3/`, `music/lyria/`, earlier reels' sad music `music/previous/listen.html`.
- **Scene 3 parked.** Scenes 4 to 8 not drawn.
- Sourabh's notes per version: `render/SOURABH-NOTES-C.md`. Build history and every shot table: `render/S1-TEST-NOTES.md`.

## The set (the main lesson of this session)
- **Master = `board/ekonte/S1-03a.png`** (Sourabh: "90% of what we want"). Set plan built from it:
  `board/S1-SET-PLAN-v2.html` (top view, numbered props). Old plan `S1-SET-PLAN.html` and the redrawn masters in
  `board/chatgpt/set-s1/` (S1-MASTER-A/A2, door wrong side) are SUPERSEDED; do not use them.
- Fixed positions: bed head at the left wall under the window, bed runs right; Beta on the FAR side by her waist, door
  behind him on the back wall; tray over the bed; plate in front of her, glass behind, tablet strip, pill box at the
  tray's right end; tap spot on his side beside her waist; call button on a short rail at the bed head; fallen box on
  the floor on his side by his sneakers; only the plate, the pill box and Beta move.
- **Two fixes still to make on the master (03a and 03b):** (1) slide the tray up to her waist so the plate is in front
  of her and the pill box within reach (as in 05a to 05c; in 03a it sits near her knees, so it "moves closer" between
  shots); (2) add the wall socket low beside the side table, grey adapter, mid-grey coiled cord from the handset
  (needed for Scene 3's plug pull). Edit 03a in a FRESH chat uploading only 03a; then 03b the same way.

## Frame audit against S1-03a (2026-11-04)
- **Keep:** 03a/03b (after the two fixes), 04a/b/c, 05a/b/c, 06Ra/06Rb, 06a/06b, 07Fa/07Fb, 08a, 09M, 09a/09b,
  10a to 10e, the finger release (`board/chatgpt/mouths-s1/E1-finger-release.png`, used in C4+), 11a/b/c, 12a/b, 13a,
  the knock in-betweens (`board/ekonte/S1-07f1..f8`, from `board/chatgpt/fall-fix/fall-inbetweens.png`).
- **New, good:** `board/chatgpt/fall-fix/look-09M-edit.png` (edit of 09M, correct room: cell 1 he looks down,
  a little angry; cells 2 to 4 he looks at her, closed / "aa" / "oo" for lip flap; box on the floor by his sneakers).
  Weak point: in cell 1 his eyes may read as on the phone, not the box. Not yet in any render.
- **Dropped:** 09g/09q/09r (broken room), 07c ("seen a ghost"), 08b (sulky side-eye), 13b (reads as smiling),
  old 07a (box falls by itself).
- **Partly usable:** `board/chatgpt/fall-fix/cells/faces-c1.png` = her shame face after the fall (good face) but the
  pill box is still on the tray: needs the box removed. The blinks in `faces-shame-blinks.png` are all on 06Rb only.
- Still to draw for Scene 1: her shame face after the fall (box gone), blinks for her held faces (one single edit per
  face: mixed shots in one grid made ChatGPT copy one base into all cells), hand pat up/down (S1-04c, S1-12b), Beta's
  mouths for S1-03a and S1-09M, optional sad medium end face.

## Rules learned this session (also in memory)
- One fixed set per scene; only the camera moves; props within reach from the first frame (fixed-set-move-camera).
- Every brief checked against the saved rules; reviewers do not know them (briefs-checked-against-rules).
- Half-frame size: characters at most half the frame, no zoom-in crops; a push may never crop the other character out.
- Every mid-move frame must show a face or the story object (no junk framing).
- Check every face at phone size before showing him (a "half smile" read as smiling, a startle read as fear).
- Never upload an image that contains the mistake; a wrong frame edited keeps the mistake; start a fresh chat with
  only correct references. Mixed shots in one 2x2 face-edit grid fail: use single edits.
- His staging grammar: each Beta line starts on him, the camera travels to her in one slow move, her reaction holds;
  his look at the fall: he looks at it, irritated (a little angry, never a shout), then says his line.

## Accounts and tools
- ChatGPT Plus: "personal chrome m5" (deviceId 40d98b5d...), resets about 2:27 PM after a cap. Free account
  "sourabhbgp" in the Work Chrome ("supportlogic"), reset at 1:48 AM; Sourabh allows it for fixes.
- Gemini Lyria works in m5 (Create music tool; download "Audio only MP3").
- Chats: Scene 1 extras (Plus) https://chatgpt.com/c/6aea2c73-8004-83ee-b674-8c37803f4c58 (has wrong frames in
  history: prefer a fresh chat); free-account fall chat https://chatgpt.com/c/6aea417a-95dc-83e8-bcb2-c6dacb6daa86.
- Build: `bash projects/everyday-ai-totli-zabaan-hi/build/s1test_all.sh C5` (Scene 1), Scene 2 via
  `make_hf_s2s3c.py` (`S2ONLY=1`), mixes in `audio-s1-test/`; music variants are remuxes of `render/s1-s2-C6.mp4`.
  Size check `build/size_s1test.py`. Mouths `video-lip/mouths/`, `board/MOUTHS-S1.md`.
