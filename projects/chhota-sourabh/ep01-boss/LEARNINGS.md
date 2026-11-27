# Ep 01 "Ghar Ka Naya Boss": learnings (2026-11-26 to 27)

Posted 2026-11-27 2:11 PM IST as a TRIAL reel from Edits: https://www.instagram.com/reel/DgPRg6eNMK4/
(is_shared_to_feed false = the trial held). 45.9 s. Read at ~24 h with reel-analytics.

## What worked
- His own script beat 7 agent-written ones. Agent scripts plateaued near 7.5 with critics; hooks never reached 8 until
  "kid + reacting adult in frame 0". When he has a story, take it and design the hook around it.
- Look: the reels' illustrated anime style (KC-6), not flat chibi. Characters, Mummy (MM-3), Papa, places approved in
  Studio before any frame; the camera at the boy's eye height.
- Order that held: refs > board (19 frames) > my own full-size review > step 1 (frames on audio, camera, cuts) > two
  QA agents (technical + visual) > fixes > step 2 (drawn motion: lip sync, blinks, in-betweens per shot, two parallel
  art agents: day and night) > QA > fixes > post.
- step1/build.py + step2/build.py: a shot's drawings are a `seq.json` timeline swapped under the approved camera; fixes
  touch one shot's files and a rebuild takes ~1 min.

## What he caught that QA missed (rules now)
- Lip sync "completely off" in shot 03: the timing was right but the mouth set was tiny and the shapes alike, plus a
  mid-line head swap. QA must judge lip sync AT PHONE SIZE (does the mouth visibly change), not only timing. Mouth set at
  the scale of the face's own grin; head locked.
- Extra fingers on Mummy's hand (shot 19): a pasted hand left the plate's fingers underneath. A full-size hands check of
  EVERY drawing (agent `QA-HANDS.md`) then found ~20 more faults (broken blink, wrong eye colour, paste seams). Run it
  before the first render he sees, not after.
- Eyebrow too high (04), a zoomed finger insert that added nothing (07), the end held too long (19 cut 5.3 > 3.0 s).
- Version 4 "has no lip sync": say clearly that step 1 has no lip sync by design.

## Process lessons
- Close every agent the moment it reports (he had to say it a third time). Watchers must not `pgrep` a string that is in
  their own command line (it matched itself and never closed anything).
- Trial reels: post from Edits (Trial toggle in its share sheet works); the API trial failed in October, likely because
  of resumable upload (see insta-upload skill: try `video_url` + JSON body on ep 02).
- Edits MCP can build the project and swap media but cannot fill the share sheet; he pastes the caption and picks the cover.
- Studio did not record his approvals all session (logged in studio/FEEDBACK.md); chat approvals were used.

## Numbers
- 4 h (provisional, views/reach 1.66): 9,693 views, skip 18.9 %, avg watch 29.8 s (65 %), likes 62/1k, shares 0.5/1k,
  3 comments (laughing and heart emojis). Hook and completion beat every past reel; shares near zero: watched and liked,
  not sent. Ep 02 needs a moment people forward ("this is our house").
