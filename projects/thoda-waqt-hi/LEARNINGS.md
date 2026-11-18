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

# Session 2026-11-16 (day and night): Scene 1 audio and animation step 1, Scene 2 start

Resume file: `HANDOFF-2026-11-16.md`. Everything below is also in memory or a skill.

## Audio (Scene 1, FINAL: `audio/S1/FINAL.md`)
- Lead voice = Chinku (BETA); girl = new cast GIRL (Srishti J). He is STRONG: soft, low, steady, pain held in; no
  crack, no tremble, no begging; crying only at the very end, small, and audible (it was raised after "I can't hear it").
- Rain at half, even (no ducks, no shrug patter, no muffle: "it disturbs the flow"). Pauses cut short: the scene is the
  hook (36.7 s then trimmed to 34.7 s).
- Music: research `docs/research/breakup-rain-scene-music-2026-11-16.md`; his references are references, not
  templates; music has no borders (any country). Gemini Lyria rejected ("none of it is good"). Final = Varun Sunil's
  Snehithane reprise (Shazam-identified; NOT licensed, not in Instagram's library: open item before posting).
- Edits for Mac MCP works (`metapilot-native`); optional LAST step only for Instagram-library songs.
- Listening/watch pages need HTTP Range to seek: `scripts/serve_listen.py`.

## Picture, step 1 (timing): what made it smooth
- First cut (23 shots, hard cuts, 0.3 s shots) "pained the eye". Fix: fewer shots (15), no shot under 1.5 s, the
  research's join rules (`docs/research/smooth-shot-changes-2026-11-16.md`, now in `reel-direction` "Joins"): soft
  cuts 0.3 s for same-moment angle changes, dissolves only with meaning, camera moving through joins, eye-trace,
  sRGB mixing, pose swaps 8 frames away from joins. Long dissolves everywhere and linear-light mixing were WRONG.
- Approved frames he likes are kept; smoothing = fewest added frames (the fall: ONE frame S1-07c + a cut on the action
  on the splash). Re-staging a liked sequence (12-frame GIF fall) was rejected.
- Never a static picture, also at scene ends and ring-outs. Stillness of the body in shock (no startled jolts).
- Final face: his own reference (`refs/quiet-cry-master.png`) applied to the ORIGINAL frame, expression only; one
  picture for the whole final shot with a slow push.

## Motion design
- Rain: 3 depths, one clock, light; liked. Wind via a pinned wave deformation works ONLY on distant foliage; on close
  hair/cloth/leaves it reads as "a wave" (rejected). Close movement = drawn frames later.

## Scene 2: how the frames went wrong and how it was fixed
- He changed the staging himself (variation C: he sits on the door-side bed edge facing the door; Mother opens the
  door halfway; he lifts his head a little, eyes filled, no tear; she sits beside him). Mother = film 02 Mummy aged
  40 to 45, never cries. A/B variants discarded.
- The lead drifted for hours (muscular, then skinny, then too broad, symmetric passport poses, head too big, crying
  "like a baby"). What fixed it: ONE approved master picture (`refs/lead-s2-master.png`), fresh chats (resumed chats
  carry the error), edits of one master per camera, a written camera map (`board/S2-CAMERAS.md`) so the door only
  appears where the camera could see it, natural crops (never squeeze a body), batches of 1 to 2 frames with his OK.
- Studio: show only what needs him (hide discarded/old pictures from konte; add slots per batch); approve on his word
  via the API when he says it in chat.

## Orchestration
- Close every agent the moment it reports. Do not let a drawer run a whole set before he sees one or two.
- Keep me (the orchestrator) as a relay with briefs on disk; my context filled by night: pause with a handoff.

# Session 2026-11-16/17 (night): Scenes 1 and 2 finished, Scene 3 to step 2

Resume file: `HANDOFF-2026-11-17.md`. Everything below is also in memory or a skill.
- Scene 1 finish: lip sync on ONE plate (a second plate moving the jaw read unstable); the angle change hidden inside a
  blink; hold 1.75 s on the hands grip (time taken from the face shot); silent crying face = one mouth open-close + one
  slow tear; voices placed by screen direction and distance; AniSora (Modal, first = last frame, masked) for her hair and
  skirt; the match cut into Scene 2 = slow push into his hair, cut at the same framing, gentle zoom out, music fade 3 s.
- Scene 2: rain stopped in the morning (sound AND window); one constant outside view (build-time window layer);
  near-duplicate frames dropped (S2-15, S2-16d/e, S2-14c "he slides"); door swing as hard swaps with one face; AniSora
  shoulders for the held-in sobs; Codex in-betweens mostly failed QA (faces/hair redrawn): clean cuts and blinks first.
  Blinks: 10 idle blinks were too many; only to hide picture changes.
- Scene 3: real-photo friends drawn in the lead's anime style (likeness first was "too realistic"); outfits by visual
  options; sequence cells can carry physics errors into every frame (legs in the bench): check them; fresh session after
  repeated failure; staging variety (2 variations per sequence); flashback/memory line removed (he prefers rain + face).
- Music: Edits for licensed tracks at the very end (agents cannot hear them); Simple Duet (CC BY) from Scene 3 on.

# Session 2026-11-17 (day to evening): Scenes 3 to 7, the joins, Edits music

Resume file: `HANDOFF-2026-11-17-evening.md`. Rules are in memory; the short list:
- Wrong reference = wrong image: redraw a broken staging from scratch with only approved refs (S3-07 chai: friend too
  far); a hand that fails twice = change the method (both hands like an approved frame, then the video model).
- Eye direction changes move ONLY the irises; lids/shape stay the approved drawing.
- Video model: walks and shaky hand moves only, faces always from plates; it is the LAST option (in-betweens first).
  A100 in one container = cheap but slow; H100 split across containers = fast.
- Time passing over months needs seasons and many fast cycles, not one day; a cinematic title is centred and bold but
  toned so the image stays the hero; titles ease in slowly (opacity steps under ~6% a frame).
- Later outside shots reuse Scene 1's own pixels (no relights or new windows).
- Edits: agents cannot hear licensed songs; match by envelope against our own reference file + the beat grid; copy the
  approved fade tail exactly; never start a new song section on a cut; one continuous stretch per part (no repeats);
  he identifies songs by ear faster (Dil Ki Khamoshi was the real Scene 1 song).
- No ending narrator; Mother's teasing lines are funny, never stern; voice options on a one-box pick page by an agent.
- Orchestration: never close a worker before its report; answer his question before acting when he asks for a view.

## Posting day, 2026-11-18 (posted 1:28 PM IST from Edits, Df4BYGnpcQO, cover "TIME HEALS")
- Edits join at 0:38.77: a song clip cut at full level straight into a quieter copy sounds pasted. Ease the outgoing
  clip down 0.3 s to the incoming level (no gap). Check every Edits clip-to-clip join by its envelope, not only clicks.
- Edits' share sheet (Mac) is not reachable by the MCP or macOS accessibility (unnamed buttons): he fills it; we give
  the caption on the clipboard (pbcopy) and the cover on the Desktop, then check his screenshot before Share.
  Edits "Edit cover" accepts a PNG from file. No Facebook toggle on the Mac share sheet.
- Cover: he wants a 2 to 3 word film-style title, no subline, cinematic serif (Cinzel), English when that is what people
  say ("TIME HEALS"; "Waqt" read as too Hindi, "Samay" stiff), environment shown, face hidden.
- First 50 min: skip 43 % (worst with R2), avg watch 15.5 s of 150.7, but saves 10.3/1k and comments 7.3/1k (our best).
  Opening diagnosis: words start at 0.35 s, but the first 3 s show a far wide street with two tiny figures (no face, reads
  as a rain wallpaper); the average viewer leaves at ~0:16, right after the last line (14.4 s), in the 10 s silent exit and
  kneel; the healing promise comes at 0:43. Next time: face + line on frame 0, hint the journey early, no silent stretch
  without a new picture. Decision rule (his): wait; at 48 h re-cut the opening only if skip > 35 % AND daily views ~0.

## The verdict, 2026-11-18 evening (full report: `FABLE-WHY-NOT-WORKING.md`, independent Fable analysis)
Numbers at ~5 h (trial Df4VH8itQuh, shared to followers + Facebook ~7-8 PM): skip 45.9 %, avg watch 19.8 s of 140,
completion 14 %, shares 2.5/1k (lowest of all ten reels; hits 15 to 24), saves 5.0/1k, likes 52.5/1k. Retention curve:
54 % at 0:03, ~40 % at 0:04, ~22 % at 0:10, ~15 % at 0:20, ~8.5 % at the end (the film holds after 0:20).
1. **Genre: a boy's breakup, not a family hurt** (Sourabh's read, agreed). Every reel under 31 % skip opens on a mother
   or grandmother at home; nobody sends a breakup reel to the family group (shares 2.5/1k). Our audience came for family
   drama; romance is a different audience. Not separable yet from the new anime look (first posted reel in it).
2. **No story question and no words for 27 s** (last word 7.6 s, next 35.0 s: eyes hold, rain-only pause, 9.5 s with no
   face). By 0:08 a stranger knows everything. 72 of every 100 left between 0:03 and 0:20.
3. **The other person was never shown** (a skirt and boots). The hits show BOTH people and their bond in 2 s.
4. **The cover and caption told the ending** ("TIME HEALS", "waqt ke saath sab theek hone lagta hai").
5. **Not the cause:** length (hits are 2:02 to 2:30), posting time, trial mode, deleting and re-posting, the cover.
   Our first diagnosis (far wide + quiet line) was tested by HOOK1 and skip did not move: a face and a line on frame 0
   are not enough without the family and the question.
6. Process: an emotional slow film was approved shot by shot for craft; nobody tested the first 30 s as a stranger
   before building. Next time judge the first 30 s on a rough board/animatic against these rules BEFORE any animation.
Parked (his call, 2026-11-19): keep or delete the trial; a Mummy-first re-cut (~1:25, existing shots) as trial #2.
