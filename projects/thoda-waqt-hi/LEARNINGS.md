# Thoda Waqt: how Scene 1's storyboard was made (2026-11-15/16), and what we learned

Scene 1 (rain breakup, about 45 s, 39 frames) was approved by Sourabh on 2026-11-16 after one long night. This file is
the process that worked and every rule his notes produced. Next session: Scene 1 audio and animation (his call), then
Scene 2 the same way.

## The process that worked (in order)

1. **Script** from Sourabh (`script.md`, his final, Hindi + English, camera already written).
2. **Director, first plan** (Opus agent, `DIRECTOR-BRIEF-S1.md`): konte.json cut sheet, `DETAILS.md` (floor plan, the
   line, wardrobe, the last frame's numbers for the Scene 2 match cut), `S1-PLAN.md` in plain lines.
3. **Step 1: characters and places, approved first (MANDATORY).** Studio's "Characters and places" section gates the
   scene: `codex_image.py` refuses scene jobs (exit 4) until every ref is approved. Options boards for picking:
   `lead-options` (build rows LV/LV2/LV3/LV4, girl GV, gate HV, master MV). Unpicked options deleted after.
   - Lead = phase 2 face + `brand/characters/lead/body.png` (LV-M8: 8 heads, oversized tee, shoulders a bit broad).
   - Girl = GV-G4 (denim jacket, floral midi skirt, wavy hair, navy umbrella), face never shown.
   - Place = reel 8's home in NATURAL colours (HV-N2n) + a natural, imperfect lane master (MV-M6).
   - Style = reel 8 (rich illustrated anime); characters and places in one style.
4. **Face plan** (`FACES-S1.md`, reel-expression Mode A): he holds it in; no tear until he is on his knees; the first
   tear is one drop on his hand; rain vs tears worded apart.
5. **Camera v2 by a Fable director** (`DIRECTOR-BRIEF-S1-V2.md`, `S1-PLAN-v2.md`, `konte-S1-v2.json`, v1 kept): pictures
   that answer each other (same camera twice, one thing changed), body language for her (umbrella only over herself,
   turned to the lane, one shrug) and him (open empty hands, one half step), inserts, far wides for the surroundings,
   lessons from Aiden Guo (`docs/research/aiden-guo-ai-anime-2026-11-16.md`) and Do Thaliyan
   (`docs/research/composition-from-reference-reels.md`).
6. **Section sequences**: Scene 1 split into the script's timed blocks; ONE sequence image per block (4 to 9 panels),
   each in its own Codex chat. He approved the sequences, then
7. **Full-size frames** into the main board, each from its sequence cell + approved refs, matched pairs as edits.
8. **Drawer self-check** against an 8-point list, then **his rejects** in Studio, fixed one by one, then **approve all**.

## Rules his notes produced (all also in memory and skills)

- Characters and places approved before any keyframe (CLAUDE.md hard rule).
- One style for characters and backgrounds; nothing photo-real; places natural and imperfect (no symmetry, no perfect
  circles, nothing loud like a big pothole near the subject).
- Lead: phase 2 only; adult, never childlike; oversized tee; average build.
- His spot is LOCKED against a landmark (one step in front of his gate); every close shot says what is directly behind
  his head. Light LOCKED (one porch lamp above the door, behind him).
- A place needs views for every direction the cameras look, drawn with the master as the MAP (landmarks stay put).
- A run of shots of one moment = one set from one master frame; a close-up of a held pose = a crop of the master
  redrawn sharp (never a fresh drawing: camera, background side and proportions drift).
- A fix changes only what was asked (never the framing or build).
- Hands from behind: her left hand is on picture LEFT; when a hand fails twice, frame so only one hand shows.
- Faces: heartbreak = brows up and together, eyes open and glassy; heavy lids read sleepy; he is an adult, no
  immediate crying.
- Wind light, one direction (left to right). No rain drawn in frames: rain, the tear drop and splashes are motion design.
- Sequences per script section, never the whole scene in one image; sections may split freely (bigger cells).
- In-betweens later: brief a timing chart per move (halves and thirds, `docs/research/inbetween-thirds-2026-11-16.md`).

## Studio, learned in use (feedback in `studio/FEEDBACK.md`)

- Built tonight: Characters and places step + gate, left drawer with numbered pipeline steps, one project in view, no
  Add board, clear drawer hierarchy.
- Deleting option pictures leaves ghosts (rebuilt from events.jsonl): remove their events lines and restart Studio.
- Approve on his word through `POST /api/boards/<id>/verdicts` with the current versions (done for "approve all").
- Parked: closable text sheet (T works), real shapes for wide pictures on any board.

## What is left for Scene 1

- AUDIO (next session): voices (girl: new ElevenLabs voice to cast, cold; lead: his voice), rain bed, muffled beat on
  "Ab mann badal gaya", knee splash, the drop on his hand. Then
- ANIMATION: rain layers, the tear drop over S1-08da, push-ins per konte `motion`, in-betweens only where he names
  (knees giving, hand lift, hand fall) with timing charts.

## Cinematography and the two YouTube lessons (where they live)

- Aiden Guo (key animator, AI anime): `docs/research/aiden-guo-ai-anime-2026-11-16.md`; applied in S1 v2 (spatial
  clarity first, inserts and poses over faces, the muffled stunned beat then a snap back, colder blue after she leaves).
- In-betweening "thirds": `docs/research/inbetween-thirds-2026-11-16.md`; used in the animation step (timing chart per
  move: knees giving, hand lift, hand fall).
- Camera and body lessons of this scene: `reel-direction` skill, section "Camera and body lessons from Thoda Waqt".

## Open audio decisions (2026-11-16)

- The stunned rain muffle after "Ab mann badal gaya" (about 2.5 s): Sourabh heard it as a dropout on audio alone.
  Kept as built; he judges it over the picture in the animation step (keep, soften or remove).
