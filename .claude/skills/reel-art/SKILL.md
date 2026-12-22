---
name: reel-art
description: Use when generating, fixing or editing any ChatGPT image for a reel (panels, grids, face or mouth edits, props, redraws), or when briefing an art agent; also when a panel shows a wrong pose, missing hand, seam, costume jump or wrong prop.
---

# Reel art (ChatGPT images)

Every rule here was paid for with a wasted image or a mistake Sourabh caught (reel four part 2, 2026-10-07: about 75 images
for one part, most of them fixes). Violating the letter of a rule is violating its spirit.

Faces and expressions: load `reel-expression` (face recipes, ChatGPT face wording, the expression review).

## How to generate: Codex, not Chrome (2026-11-08)

Generate with `scripts/codex_image.py`: Codex's built-in image_gen on Sourabh's ChatGPT plan, no browser, no API key.
Same ChatGPT image model; each image lands straight at its `out` path. Run `--help` for the job file format.

- Runs exactly as many calls as there are jobs (1 job = 1 call), at most `--max-parallel` at once (default 6; 12
  worked but used 3.9 GB RAM on the 16 GB Mac). Only jobs whose prompts are final go in a batch. ~50 s per image.
- **Shared limits (2026-12-02):** all runs on the Mac together keep at most 6 calls in flight and 90 starts per rolling
  hour (state in `~/.codex/codex_image_shared/`; runs wait and say so). Past that OpenAI answers 429 and Codex used to
  hide it in silent ~505 s retries (calls took 5 to 25 min). Now the first 429 kills the call, prints
  `THROTTLED: retry after N s`, and every run pauses until then. Never copy the script to change its timeout: use
  `--timeout` (waiting does not count). `--dry-run` shows slots busy, starts this hour and any throttle.
- References are file paths (`refs`), so anchors and approved frames go in without uploads. One chat per scene becomes:
  pass the scene's approved anchors and previous frame as refs (parallel). For a small fix to one image, continue its
  chat with `resume` (session id from `codex-images.jsonl`) and `edit_last: 1`; jobs in one chat run one after another.
- **Never tell Codex "read no files" in a job that has `refs`** (reel 16): it then refuses the references, and each refused
  call still costs one of the 90 starts. The script's own text now says to view them first; keep that out of your prompts.
- `aspect`: 9:16 for reels (941x1672), 16:9 for YouTube (1672x941), 1:1. Output is ~1.6 MP whatever the prompt
  says (no 4K, no quality, seed, mask or model choice); upscale to 1080x1920 or 1920x1080 as before.
- Every call spends the weekly Codex limit; the log records `used_percent` after each call. Check it before big batches.
- **Budget floor (Sourabh 2026-11-09):** generate every frame, in-between and redraw that quality needs until
  `used_percent` reaches 98; only then ration and ask. Brief art agents "quality first, no retry cap, floor 98".
- **Budget the hour, not the concurrency** (reel 13, `projects/reel13-story-copy/DEBUG-IMAGES.md`): 136 images in one
  hour from several agents tripped the 429; concurrency itself never slowed a call. Plan batches against the 90 per
  hour shared budget; never kill and resend a slow call (it keeps the account throttled).
- Chrome + ChatGPT (below) is the fallback only: when Codex is down, the limit is reached, or a chat must be shared.

## Step 0: characters and places, approved before any scene frame

Sourabh, 2026-11-15: "finalize the character, finalize the environment, then only we move." Per scene, first draw
the refs it uses: a character sheet per character in that scene's costume and state (front, three-quarter, back, plus
the face or pose the scene needs most) and a character-free master per place (night or day as the scene). They go
into Studio's "Characters and places" section (studio skill) and he approves them; only then the scene's frames.
Every frame attaches the approved refs, never a frame drawn before them.
**One style for characters and places** (Sourabh 2026-11-16): a place master is drawn in the same anime style as the
characters (clean outlines, flat cel colour, one or two shade tones, simplified detail), never painterly or
photo-real; attach an approved character image as the style ref. A realistic gate behind flat cel people was rejected.

## Scene build method (Thoda Waqt Scene 1, approved 2026-11-16; full notes `projects/thoda-waqt-hi/LEARNINGS.md`)

Step 1 refs approved (options boards to pick) -> director konte + DETAILS (spots and light LOCKED against landmarks)
-> face plan -> one sequence image per script section (own chat, at most 4 to 5 panels; split freely) -> his OK ->
full-size frames from each cell + refs (pairs as edits) -> drawer self-check -> his rejects. Close-ups of a held pose =
crops of the master redrawn sharp. A place view for every camera direction, drawn with the master as the map. Rain,
tear drops and splashes are motion design, never drawn.

## Before generating anything: the image plan

Write this table first, in the art brief or ART-MAP, and count:

| # | Item | Full panel or small part | Depends on (image #) | Uploads (file, and why it is mistake-free) | Packed into image |
|---|---|---|---|---|---|

- Main story frames: **one single full image each** (2x2 cells blown up lowered quality; reel eight 2026-11-04 and
  11-08). A 2x2 grid of 9:16 panels only for rough boards and secondary panels.
- Small parts (a face expression, a mouth set, an eye change, a hand, a prop insert, a fix): **6 to 8 per image**
  (3x2 or 4x2 grid of the same crop), then crop, upscale, paste back feathered.
- Small-part fixes are batched into such grids; one small edit per image is a waste.
- **One ChatGPT chat per scene** (Sourabh 2026-11-03). ChatGPT keeps context across images in one conversation, which holds
  faces, room and style. All panels of one place and scene, and all their redraws, go in ONE chat in story order: seed it
  with the approved anchors (the empty place, the master frame, the character refs), then each turn refers to or attaches
  the previous approved panel. A second chat only for another place (an exterior) or another scene. Start a fresh,
  re-seeded chat only if it drifts or slows (about 15 to 20 images, or faces start changing). Write each chat URL in the
  board or art notes (CHANGES.md / ART-MAP) so later fixes continue in the same chat, never a new one per image.
  **Fix rounds** (reel eight 2026-11-08): fix a main frame by resuming its Codex chat with `edit_last` (only the asked
  change), or edit fresh with the frame as image 1 (resume cannot take both refs and edit_last); small parts still batch
  6 to 8 per sheet. (Replaces the 2026-11-03 rule of packing fixes and shots 4 per 2x2: cells lost quality.)
- Separate chats (different places or scenes) run **at the same time, each in its own tab** (2 to 3 tabs). Only truly
  dependent items wait (a mouth set waits for its base face; nothing else waits).
- Tabs: keep one plain New Tab open as the anchor of your Chrome tab group for the whole run (closing the group's first
  tab dissolves the group and you lose control of the rest); close each ChatGPT tab when its images are saved, the
  anchor last.
- **Same shot, one thing changes = edits of ONE master frame, never grid panels.** When the camera stays and only a
  small thing changes (a door opening, a curtain, a lightning flash, a shadow, eyes waking, someone in a door gap),
  draw the master once, then ask ChatGPT to EDIT that frame changing only that thing, and paste back only the changed
  region. Grid panels redraw the whole room each time and the room jumps on the cut (reel seven hook v11.5, Sourabh:
  "keep the frame same"). Different shots (wide, close, another place) can still share a 2x2 grid. Plan which shots
  are masters and which are edits in the image plan, so all scenes can be planned at once.

## Animating anything that moves (in-betweens in ONE image)

Sourabh's method (2026-10-28 head turn; restated 2026-10-29 for a door lever, "use it wherever anything moves"):
- Give ChatGPT the START frame and the END frame (and a MIDDLE key for a big move) of the part that moves, cropped from our
  shot, and ask for ALL the in-between frames in order in ONE image (a 4x2 grid of the same crop). Never draw the frames
  one by one in separate images: they will not line up. PROVEN (head turn, reel seven lever)
- We cut the grid, scale each frame back, align it to the start key on a part that must not move (door plate, background),
  and paste only the moving region over the one fixed plate, on twos, eased. PROVEN
- The middle frames go by fast: lower quality there does not matter; the start and end keys must be clean. PROVEN (his words)
- Default for every moving part (a lever press, a door, a head turn, a hand reaching), without being asked.
- **Faces are the exception:** an expression change keeps the head locked and pastes only the eyes, brows and mouth
  (`reel-expression`, "Changes inside a shot"); whole-head in-betweens popped (reel eight 2026-11-09).

### The "GIF approach" (Sourabh named it, 2026-11-09)
When he says "GIF approach", or a move is too complex for the in-betweens above (ask him which approach for complex moves):
1. In ChatGPT (agents Chrome, own tab group), upload our sharp keyframe and ask Images 2.6 for an animated GIF of only
   the move, 16 frames, everything else still. The GIF is tiny (about 300 to 440 px) and redraws the room: it is only the
   MOTION guide, never the picture.
2. Split the GIF into frames; pick one clean cycle (8 to 12 drawings, drop duplicates); keep its timing.
3. Per frame, Codex in-place edit of OUR plate: image 1 = our keyframe, image 2 = the GIF frame upscaled, "change ONLY the
   hand, pose exactly as image 2". Paste only the moving region with ONE fixed feathered mask, so the room never moves.
4. Play at the GIF's timing on our shot. PROVEN on the bed pat: the GIF's natural lift and finger follow-through at our
   quality, zero change outside the mask (`lab/gif-test/REPORT.md`, `compare2.mp4`).
- Cost about 10 images (about 1% of the weekly Codex limit) and 2 minutes per move.
- Watch: small hand-shape flicker between drawings, the surface under the hand redrawn per frame, the hand landing about
  40 px off its plate position (pin the position in the prompt; keep the surface from the plate).

## Uploads: never a wrong image

- **Body proportion check on every panel with a person** (Sourabh 2026-11-03: pasted Mummy heads came out 30 to 40%
  too big and two reviews missed it): adult head about 1/7 of standing height, head narrower than the shoulders
  (about a third of shoulder width), same head size as the same person in the cuts before and after. Never paste a head
  without scaling it to the original head; emotional faces get a full-panel redraw, not a head patch.
- **One face reference per character, attached to every shot of them** (reel eight 2026-11-09: Mummy = S8-06-face.png
  for the whole short version); only size, angle, light and expression change.
- **Fixing a character's look: upload only the true reference** (the brand character sheet), never a panel with the
  wrong look, and start a fresh chat: a chat that has seen the wrong face keeps drifting back to it. Describe the scene in
  words; for the drawing style, attach a panel with no face in it (Sourabh 2026-11-03, aged Mummy).
- **Never upload an image, or a crop of one, that contains the mistake being fixed.** ChatGPT copies it and the mistake
  comes back (the plate held by its lid came back three times).
- Allowed uploads: character-free backgrounds, character sheets, and crops of panels where the character is CORRECT
  (state in the plan why the crop is mistake-free: e.g. "chest only, the broken arm is outside the crop").
- Before each upload, name the file and confirm it has no mistake in it.
- Edits drift toward realism or toward flat and childish. For a turned head, upload the true film head ALONE, ask to
  turn it and say "do not simplify" (reel nine K6: first try).

## Placing a character into a scene

Give ChatGPT, in ONE message, the character-free background plus the correct character/costume references, and ask it to
draw the character into that background in a written pose, same camera and framing. Let ChatGPT do placement, light and
shadow, and draw any props in the scene too. **Never** cut out a character (or a visible prop like a fallen lid) and paste
it onto a background locally: Sourabh rejected every such shot as pasted-looking (2026-10-07). Local edits are only for
invisible-scale fixes: darkening a screen, cleaning a seam, removing a small object.

## Other people look like other people

A stranger (another mother, another child, a shopkeeper) gets a clearly different face, hair, skin shade and outfit
colours from our cast, and never our cast's sheets as uploads (reel five, 2026-10-12: the other boy came out as a
small Beta and Sourabh caught it). Write the differences in the prompt.

## Write the pose in words

For every character in every panel: which hand holds what, how (under, around, pinch), where the other hand is, which
shoulder each arm comes from, where they look, how far from the other character (e.g. "about 1 m from her doorway").
Physics must work: a plate is carried with a hand UNDER it, never by its lid knob; no object without a hand; no third hand.
- **Left and right per shot, from the floor plan and camera position** ("her paralysed RIGHT arm, picture-left in this
  shot"; "button in her LEFT hand"), re-derived from the approved master wides, never copied from a plan's compass. Reel
  eight's plan compass was flipped: QA found the paralysed arm reaching, the button in the wrong hand and a mirrored
  doorway POV (2026-11-09, `render/new1-qa/PICTURE-QA.md`).
- **Props at real scale and with a reason:** check size against a body part (a phone is about a hand long, never a
  tablet); nothing a real person would not do (no utensils in a travel bag, no bowls set out when nobody is coming).
- **Expression end states drawn explicitly:** a smile that fades ends with the mouth corners DOWN, not neutral.

## Continuity: carry the state across every shot

Keep a running state list for the scene and put the relevant lines in every prompt:
- outfit and colours (exact: "navy t-shirt", "lavender nightie, sage dupatta as a wide shawl over BOTH shoulders, red
  border diagonal down the front"), hair (braid side), accessories (bangles count, headphones on neck)
- props and their state (lid on / off / on the floor; how many sweets on the plate; which spoon where)
- every prop exists in ONE place only: check backgrounds for duplicates (a second plate on a far chest of drawers,
  2026-10-08)
- light (night blue, warm lamp spill only after the door opens; a switched-off monitor is DARK)
- room tidiness after a search, which side of the door a hand is on, distances between people
- clean-shaven faces stay clean-shaven; face expressions match the line's emotion; tears only where the shot plan has them

## Framing

Characters at most about half the frame height, room visible on both sides. Never ask for "close" or "waist-up".

- Get the half-frame size with head-to-toe figures and floor in the bottom quarter, never a counter or table across the
  bottom in front of them. A strip of flowers or a garland in front of a person reads as a memorial portrait (Sourabh,
  2026-10-13: "looks like someone is dead"), and one foreground prop repeated in every shot looks like a set.
- Vary the foreground across shots; no single frame device for a whole scene.

## Checks before keeping any image (full size, not a contact sheet)

1. Every body part: count hands, arms, legs and feet (fused legs passed a builder in reel eight); every arm attached to
   the right shoulder; every hand complete; the stroke side and each prop's hand match the brief's left/right.
2. Physics of every held object.
3. Continuity against the state list and the shots just before and after.
4. Seams: diff every patched panel against its pre-edit file (changes only inside the intended box) and scan for
   full-width straight lines. A paste band once cut through a character's body and passed three checks at 360 px.
5. Framing (half frame) and anatomy (eyes, ears, fingers, headphone cups on the ear). Phone grip: a phone at an ear shows its BACK to the camera (screen and keys against the cheek); a phone being read shows its screen to the holder. Sourabh caught a backwards keypad phone at Nani's ear (2026-10-21): describe the grip in words in every prompt.
Write one line per panel in ART-MAP: who holds what, how, pass/fail.
- **Emotional beats are full panels, never face patches** (reel six: patches ghosted, wiped mouths, doubled mouth
  corners). Mouth sheets come from ChatGPT off the face crop, with a true closed-lips state (open mouths freeze as grins
  in pauses); check the mouth strips myself before render.

## Second failure: redraw from the reference (reel 13, 2026-12-02)

- A frame he rejects twice is not patched a third time: redraw it fresh, with the reference frame (or one approved
  key frame) first and the approved shot of the same room second. Maa's cheek touch failed three patch rounds on the
  old plate and passed first time as a fresh redraw (`projects/reel13-story-copy/TOUCH-REDO-BRIEF.md`).
- **Outpaint fails on scale:** extending a close into a wide shrank the boy's body next to a huge bully. A wider
  frame is drawn as its own image (scale and layout copied from an approved two-shot), approved as a still, then the
  camera move is built from the close into it (`projects/reel13-story-copy/ENDWIDE2-BRIEF.md`).
- **Check the plate's head before drawing on it:** every drawing inherits the plate (S2-05: hair piled off the skull,
  a brow drawn over the fringe). Fix the plate once and paste the new head over all drawings with one fixed matte
  (`projects/reel13-story-copy/qa/HEADALIGN.md`).

## Accounts and limits

- Confirm the account name shown in ChatGPT (bottom left) before generating. If it is not the one the brief names, stop.
- Plus caps at roughly 40 images per day; free gives 2 to 3. On a cap, report the exact message and reset time.
- Download only after the new image's alt appears; send with the Send button, not Return. Type the prompt as ONE
  paragraph: a line break in typed text is a Return and sends the prompt half-written (2026-10-26).

## Red flags: stop and re-read this skill

- "I'll just upload the panel so ChatGPT sees what to change"
- "This one fix is small, I'll do it as its own image"
- "I'll wait for this image before submitting the next one" (when it does not depend on it)
- "I'll draw her alone and composite her in"
- "It looks fine on the contact sheet"
