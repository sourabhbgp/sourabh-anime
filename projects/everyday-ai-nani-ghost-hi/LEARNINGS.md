# Learnings: reel seven, Nani ghost (horror experiment)

## 2026-10-26: idea and hook test

- Sourabh wants to try horror: every emotion so far (funny, informative, sad) has been tried, and reel six "Agli
  Diwali" went viral (people remix its audio and react to it). Idea: ghost Nani, "Diwali pe aa jaun?".
- My push back: a scary Nani risks mocking the woman viewers cried over; one joke unless the scares escalate and
  turn; no AI again. Proposed guilt horror (scary 80%, warm turn). He kept the experiment open: hook first, decide
  after seeing it.
- His hook: POV of the viewer (Nani scares the person holding the phone, not Beta), doorway jump cuts closer, then the
  "pop out of phone" trend in a horror way: hand, hands, head over the edge of a reel, head tilts 45, eyes down,
  "Beta... aa jao", then a rewind to what happened before.
- Rebuilt reel UI is allowed (our own drawing, no logo); filming the real app is not.
- Deliberate framing exception: the pop-out head shots and the face rush fill the frame, for the scare only.
- Worktree setup: the heavy tool folders (.venv-voice, .venv-parler, scripts/node_modules) are symlinked from the main
  checkout and ignored; .env copied.
- Hook test v1 REJECTED by Sourabh (2026-10-26): it opened inside a small reel card with the UI from frame 0 and a
  round glow around it ("looks like a bubble", funny not horror). His rule: open as a NORMAL full-screen scene like
  every earlier reel; the reel card exists only after the picture is slowly pushed back, right before she comes out.
  Lightning with thunder instead of firecrackers. Lesson for me: I showed him a render with a layout flaw I had already
  seen (small card, empty top) instead of fixing it first; check the opening against earlier reels before he sees it.
- v3 notes from Sourabh (2026-10-26): (1) no comic or "transition" sound effects inside horror: the synthesized
  creak, pitch-drop slam, tear, stinger and whirr read as funny. Horror sound = room tone, real-sounding thunder,
  the whisper, silence, and one broadband hit. (2) The pop-out trend is a FULL-WIDTH feed post (header, image, action
  row, likes, caption) with the person bigger than the image breaking over its edges, not a small reel card. He
  sent two real examples (a Nescafe post and a "How to create this" tutorial post).
- Sourabh (2026-10-26): the ghost barely talks. The hook's only voice is one whispered "Beta..."; no "aa jao", no
  "is Diwali aa jaun". Fewer words, more silence. Carry this into the script: ghost Nani speaks rarely and briefly.
- v4.1 (2026-10-26): "definitely better", but not fluent enough. His lightning rule: she stands in the dark the whole
  time and is visible ONLY while the flash lights the room; when it dies, that spot goes dark but she is still there
  (the dark frame is the same picture with her, unlit), never a cut to the empty room. Transitions need work.
- v7 (2026-10-26): the room flashes (E panels, drawn as warm sun through the window, graded cold) looked "like a
  concert outside": bright shafts, glare, floodlight. Lightning art must be dim cold blue with the window-frame shadow
  (the G panels' look), no sunbeams, shafts or flare; ask for it in the art prompt instead of grading sunlight.
- v8.4 (2026-10-26): the hand-drawn 8-frame grab (K1-K8) is the right method for the grab. His notes: a little faster,
  the hand smaller (upscaling it made it soft). Ghost look: milky WHITE eyes (no iris, not glowing), no dark lids,
  almost all hair with only one eye showing. This overrides the research's "natural eyes" rule for this character.
- He asked to fake Instagram's UI over the picture so she covers it; declined: the app always draws its UI on top,
  positions differ per phone, counts change. The bare left screen edge is the place she comes out.
- Grab direction (2026-10-26): she is INSIDE the screen climbing out, so her hand rises from the room and grips the
  left edge with the PALM side toward the viewer (the gripping side); the nails and the back of the hand coming in from
  outside read as backwards. Also: cutouts with straight edges (a chopped head top, a rectangular hair block, bangles
  with no wrist) are seen at once; draw the hand and the head together, or use whole panels.
- 2026-10-27 (resumed after the laptop shut down mid-build): no video models (Wan etc.), drawn frames only. v9.0 uses
  the K3/P3 grids WHOLE (room included). The back-of-fingers grip in K4-K8 is accepted: it is what a hand gripping a
  door frame from inside looks like, his door-frame image. Alignment lesson: align panels on the static ROOM (window,
  wall, door), never on the moving hand or hair (that gave shifts up to 145 px, black bars, the hand pushed off the
  edge). K and P are two different room drawings, so K8 -> P1 is a hard cut with the jamb kept at the same x.
- v9.1 notes from Sourabh (2026-10-27): the peek at 70%, she takes only about half the screen (the half-frame rule
  holds for the peek too; only the rush fills the frame). Do not show her for the first second: the empty dark room,
  then the first lightning shows her. Built as v9.2/v9.3 (the empty room lifted so frame 0 is not a black screen).
- v9.3 notes (2026-10-27): keep the hand size CONSTANT across the grab -> peek cut (the K fist was huge, the P hand
  small): the grab is being redrawn at the peek's scale in the peek's room (grid K4). First strike: she stands back in
  the dark of the doorway where the diya was, and no diya (removed locally from H4, L1 being redrawn: grid L1b).
- v9.4 note (2026-10-27): 3 to 6 s (the dark hold, the grip holds, the peek) took too long; he wants 1.5 to 2 s.
  v9.5: dark room to her eye 2.47 s -> 1.49 s (holds cut, the drawn motion kept). Horror pacing: the creep is quick.
- v9.5 notes (2026-10-27): thunder roars twice between strike 1 and strike 2 (the second stronger), and a strong roar
  from frame 0 over the empty room before she is first seen. Built as v9.6 (sound only, no extra flashes; the hit
  still 6.2 dB over every thunder).
- v9.6 rejected (2026-10-27): "previous sound was better" and "sound is not matching with the frame": NO thunder
  without its lightning flash (no light = she cannot be seen), so the opening roar went and the second roar got its
  own flash. Why v9.5 sounded better (sound agent, SOUND-v9.7.md): a quiet first second, and cracks that stand apart
  (each falls about 20 dB before the next) and climb; v9.6 started at full thunder and merged into one block.
- v9.7 note (2026-10-27): remove the small thunder at the peek (around her eye); room tone only into "Beta...". v9.8.
- v9.8 note (2026-10-27): the thunder in the first 4 s was too fast; give each roll time. v9.9: strikes 1.0/2.5/3.9/5.3 s, rolls 1.4 to 1.5 s, hook 13.1 s.
- FINAL (2026-10-27): Sourabh chose v9.8 as the final hook (v9.9's spaced thunder rejected); code restored to v9.8.
- v10.0 (2026-10-27, from QA + taste on v9.8, Sourabh: do it, then compare with v9.8): visible 10% push in the empty first second, 12% creep onto her eye under "Beta", clean rewind (no grey VHS bars). v9.8 kept for comparison.
- v10.1 (2026-10-27): v10 is better; no rewind, no "3 din pehle" card: the hook ends on black with her laugh (11.3 s).
- LOCKED (2026-10-27): v10.2 is the final hook (Sourabh: "ok lock it").
- Story direction (2026-10-27): she haunts Sourabh only, for now. Reference he loved: YouTube Short SARLvesniLc (door peek); study in docs/research/horror-reference-door-peek.md.
- Script v2 notes (2026-10-28): too long; no toffee; the hook dream ends on her phone call waking him, relief, a missed
  call he ignores, his normal day; Mummy's shadow as a false scare; the door peeks cut down.
- New hook (2026-10-28): no Nani in the hook; suspense only (door, wind, lightning, shadow, creep to his sleeping face, silence), then the phone ring out of silence is the scare; cut mid-ring to morning. Replaces v10.2.
- Hook v11.0 to v11.2 notes (2026-10-28): v11.0 "no horror feeling"; door must open only a little; ring longer, not the
  marimba; horror music wanted. The night is HIS DREAM: never show him asleep or the phone at night; the ring is heard
  in the dream. The morning ring is an ordinary call (Mummy); the scare is the call log (Nani, 3:12 AM). He stays
  lying in bed. v11.2: "where is the fear?" (the small feet shadow was too little: bring back a big shadow, into his
  room); Beta looked too mature and too dramatic: younger, a light natural startled wake; the morning was too rushed.
- v11.5 note (2026-10-28): the night shots looked like different drawings; keep ONE frame (the first) and change only the camera angle, the curtain, the lightning and the shadows on it. Also: no words in the hook (whisper removed).
- Eye-in-gap edit rejected (2026-10-28): her face was far too big for the door ("she looks like a giant"). Scale check before keeping any image: a head is about 1/8 of a door's height, eye at about 3/4 of the door; check every image against the door, bed and room at full size.
- Continuity (2026-10-29): Nani's bag in reel six is a dusty faded BLUE ZIP BAG with handles (under the charpai, cobwebs), not a knotted cloth bundle; script and art follow reel six.
- S5 v1 (2026-10-29): "S5 does not create the suspense": a lit room, a calm awake boy, homely slippers, a warm steady light strip and a quick reveal of Mummy kill a false scare. Redo: dark room, him frozen, slow uneven steps, a long silence at the door, a slow handle, a face lit from below by a diya (ambiguous), then plainly Mummy.
- Padding rule (2026-10-29): never fill frame edges by stretching/smearing a drawing to reframe (Sourabh: "why half of the frame looks blur"); outpaint the plate in ChatGPT or scale up within real pixels.
- S6 (2026-10-29): Sourabh: the ghost does not talk. On the call nobody speaks: breathing, bangles, ghostly sounds; he cuts it; then the door knocking starts slow and grows hard and fast.
- s8-v1 notes (2026-10-29): the night (S5 to S8) too bright: grade much darker, only real light sources read. Reveal: show the door closing, then she steps out from behind the door at about 75% of the frame (not a full-screen face), only ONE milky eye through the hair: more horror than a full face.
- Hook v12 notes (2026-10-29): remove the second shadow; after the bangle a slow zoom to the door gap, one flash: her face instantly, dim (only the white eyes and a hint of figure), and the phone rings loud instantly with it. S5 -> S6: time must pass before her call (he falls asleep; it is the middle of the night).
- New ending (2026-10-29): S9 she unpacks the bag on his bed in soft lightning, he whispers 'Nani...?', she lifts her head, the hook's laugh, he faints; S10 morning in bed, normal, Mummy calls him out, he leaves, the camera finds the bag under the bed. CTA to be decided.
- s10-v1 notes (2026-10-29): Beta's expression too fixed in every scene: he must be terrified and changing (door knocks, the call, the peeks); expressions get their own pass. Horror background music needed in many places, including the bag reveal at the end.
- Feedback session (2026-10-29 next session), one issue at a time, all approved by ear/eye:
  CTA "Beta" -> "Bachcho" (audience mostly female; a nani's plural address fits everyone); he hears long pauses in a CTA
  line as dead time ("reduce that pause"); an instant hard end after a laugh felt abrupt: let the laugh run into a smaller
  one and fade (about 1 s more).
  Music: he wanted real music (not only drones) in many places; each track sounded right alone, but he worried that
  switching tracks often breaks a 2.5 min story's rhythm (research agrees: one family, change only on story turns,
  scares on silence; docs/research/music-changes-short-form.md). Both MORE and LESS versions built; he decides.
  Ishikari Lore rejected as "Japanese"; morning = Nu Flute (still East Asian dizi: an Indian bansuri piece may be needed).
  Beta's bare name calls ("Mummy... Mummy...") felt weak: "Kaun...? ...Kaun...?" at the door (he does not know who it is;
  echoes the unanswered "Kaun?" on the call). He kept S9's "Nani...? Nani...?".
  S4 (village) is NOT optional: it tells a new viewer Nani is dead, her bag moved, the diya lit itself. The fix for
  "random" was the transitions: push into the warm window light -> dissolve to the sunlit wall; push into the diya ->
  fade through black into the night. Light-to-light matches make a place jump feel motivated.
  He asked for a fully QA'd final because the reel is going viral and people react to it frame by frame: mouth patches,
  seams, double mouths and expression patches are checked at full size on every talking shot before he sees anything.
