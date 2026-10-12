# Ambience and backgrounds under dialogue (caption study, 2026-10-12)

Method: Blender PLAYBOOK steps 2 to 5 (pick videos, download captions, read the moments that matter). Captions in
`captions/<id>.en.vtt`. One audio file (`audio/4cGCL4KVXhA.m4a`, git-ignored, never commit) measured with ffmpeg
`ebur128`. Times are mm:ss of the caption cue where the point is said (or "about" when it spans a passage).

## Videos

| id | Length | Who | What it gives us |
|---|---|---|---|
| 4cGCL4KVXhA | 43:01 | Matt Yocum (Pro Sound Effects), "How to Sound Design Immersive Backgrounds" | Beds vs specifics, density arc, gaps, a live cut of a night street scene in Nepal (scooters, dogs). Measured. |
| GHlnEhnvXQc | 65:24 | Thomas Boykin, "Room Tone vs Ambience vs Dialogue Fill: You Might Be Doing It Wrong" | Fill vs BGs, layer counts, mono vs stereo, fades on cuts, "no noise layers" |
| XBsPONPk0LY | 57:49 | Matt Yocum, "Dialogue Mixing Tutorial" | Noise floor as warmth, smoothing noise jumps, one shared reverb as glue, off-screen walla family |
| eyH-a964kAs | 4:52 | Fandor, "SFX Secrets: The J Cut and the L Cut" | Sound bridges, a horn as a J cut |
| -t0KxVOyAX0 | 6:05 | b_roll_bubba, "Edit Audio To Sound Near/Far And Inside/Outside" (supplementary, beginner) | Cut on the cut, inside = highs gone |
| NtalWiwYiYA | 44:20 | Mastering Post-Production Sound, "Films Sound More Realistic With Reverb" (supplementary) | Same interior / exterior reverb on BGs, foley and FX |

Honest coverage: **worldizing** (re-recording a sound played back in a real space) is not demonstrated in any of
these; the practical stand-in is NtalWiwYiYA (one interior and one exterior reverb shared by every BG, foley and FX
track). **Walla** is thin: only Yocum's "sparse scene, no big crowds" call and Boykin's "crowds in stereo".

## Rules

### Beds and specifics
1. **Two kinds of background.** Beds = long washes that prime the canvas (air, wind, traffic wash, crickets).
   Specifics = single placed sounds with intention (a dog, a scooter pass, a cough, a door). 4cGCL4KVXhA 02:40, 03:12
2. **Density arc across a scene.** Dense specifics on the establishing wide at the head of the scene; as the cut
   moves to mids and close-ups for the conversation, reduce how often specifics come. Directors ask for "backgrounds up
   top", then they thin out or duck when people talk. 4cGCL4KVXhA 03:34 to 04:58; GHlnEhnvXQc 43:13, 43:19
3. **Cocktail effect:** the mix does for the viewer what the brain does in a crowded room, filters the world away
   from the conversation. 4cGCL4KVXhA 05:21
4. **Beds change subtly over time** ("nothing is ever really static outdoors"); a background must ebb and flow,
   never "a brick of sound". 4cGCL4KVXhA 16:44, 16:49; GHlnEhnvXQc 45:36
5. **No noise layers.** The worst BG edits are "different flavors of noise, pink, brown, white"; he mutes and recuts
   them. If you must, mono only, "but honestly just skip adding noise". GHlnEhnvXQc 45:27, 48:43
6. **Mute-the-dialogue test:** BGs should sound like interesting production fill, so that with the dialogue muted
   "there'd be a world going on underneath". Every layer tied to the action on screen. GHlnEhnvXQc 41:30, 41:35
7. **Layer count:** a quiet apartment still gets at least 2 mono + 1 to 2 stereo layers (neighbours, fridge, HVAC,
   kids outside, birds through the window); a big city scene 10 to 20, but **no two layers doing the same job**, each
   labelled for what it adds. GHlnEhnvXQc 50:13, 51:05
8. **Mono vs stereo:** one mono layer in the centre that roughly matches the dialogue's own room tone ("match
   dialogue fill-ish", broadband, the room); stereo for traffic, wind, crowds, anything with reflections. Mono reads as
   "from production". GHlnEhnvXQc 40:50, 48:01; crowds best in stereo 11:36
9. **Pick for place, season, period:** dark low tones for oppressive, airy for pleasant; no crickets in snow; no
   airplane in an 1800s bed; no American sirens in Nepal; local vehicles (mopeds and scooters in Asia); local dogs
   barking at night "because that's really how it is". Search what the real place sounds like. 4cGCL4KVXhA 07:18,
   07:49, 09:56, 20:50, 25:08, 25:29
10. **Choose darker beds under a conversation:** he swapped a bright city air for "city night" to avoid chirpy, toppy
    content. 4cGCL4KVXhA 17:36

### What goes under dialogue vs in the gaps
11. **Specifics go in the gaps between lines,** never on words; a sound in a pause also speeds up the felt pace.
    4cGCL4KVXhA 10:34, 11:10
12. **Land the peak in the pause:** he slid a car horn "a couple frames back" so it sits between words, then turned
    it down "a couple more dB"; a scooter where "the peak of the engine rev is just right when he gives a pause";
    every specific gets a gradual fade in and out, "no popping in and out". 4cGCL4KVXhA 19:01 to 19:25, 27:21, 27:28
13. **Not every gap gets a sound.** In an awkward or tense pause leave it empty, even remove details from the beds;
    relative quiet slows the scene and builds tension. 4cGCL4KVXhA 11:56
14. **Story turn beats realism:** men coughing on screen left are motivated, but at the moment the scene turns
    (the drug kicks in) the coughs distract, so he pulled them: "never intruding on the intimate nature of dialogue".
    4cGCL4KVXhA 28:12 to 29:27
15. **Background can turn subjective** at a story turn: fade the realistic beds out and fade designed tones in
    (pitched-down crickets, slowed monkeys). 4cGCL4KVXhA 30:59
16. **Placement:** specifics panned off centre (not hard), keep the centre for the voice; spread sides so one side is
    not always busy; most weight in front, back only with a reason. 4cGCL4KVXhA 20:06, 20:28; GHlnEhnvXQc 48:52
17. **Never leave the centre empty under a line:** when he panned Mom off right he added fill in the centre "to keep
    the air alive in the middle". XBsPONPk0LY 22:34 to 23:14
18. **Window rule:** when a character is at a window or looks out, add a special outside layer (a robin). GHlnEhnvXQc
    50:39, 50:47

### When a hard sound effect is allowed in a conversation
19. Only with a cause in the world (on screen, or a known off-screen source of that place), in a gap, faded, under the
    voice. Yocum's horn, dogs and scooters are all things the picture implies (night street, dogs everywhere). Rules 11
    to 14 apply. 4cGCL4KVXhA 19:01, 23:46 ("turning it down even further"), 24:45 (dog "too loud, also too much verb")
20. **As a story beat:** a horn heard before the cut is a J cut that says urgency (Baby Driver, horn over the end of
    the previous scene). eyH-a964kAs 02:46, 03:06

### Cuts: outside to inside, scene changes, bridges
21. **Change the sound on the picture cut** ("cut on the cut"). Inside a car or behind walls, highs are gone, "almost
    just the bass"; far = less high end, a few dB down, more reverb. -t0KxVOyAX0 00:34, 00:51, 01:57, 04:40
22. **Fade on every cut, even hard ones:** two-frame crossfade centred on a hard picture cut (a flat cut "creates a
    tick"); longer for a dissolve. Equal gain for scene transitions, equal power inside a file. GHlnEhnvXQc 53:41,
    54:07, 57:41
23. **A bed that continues across a scene change goes on a second track set (A/B)** so each scene can have its own
    level and EQ and they crossfade smoothly. GHlnEhnvXQc 58:14
24. **Inside a scene the BG must be smooth across reverses:** no audible change in fill head to tail; when a noise
    level must change, glide it ("gradually hear the noise floor come up"), never a step. GHlnEhnvXQc about 29:23;
    XBsPONPk0LY 28:17
25. **J and L cuts** make conversation flow (without them it feels "colder, machine-like"); J = next sound arrives
    before the picture (urgency, cutting short); L = sound carries over (drags the scene on). eyH-a964kAs 00:32,
    02:03, 03:16

### Space and glue
26. **One shared reverb glues a scene:** a little of the same room reverb on every voice (send around -30 dB, -15 to
    -20 was "way too much") makes everyone sound in one space. XBsPONPk0LY 45:08, 46:39
27. **The same interior and exterior reverbs on BGs, foley and FX** as on the dialogue: interior about 880 ms decay,
    exterior with slap; far sirens and dogs get EQ plus exterior verb. NtalWiwYiYA 02:44, 05:28, 22:36, 28:58
28. **Noise is not the enemy:** the floor gives warmth and grounding like film grain; over-cleaned dialogue sounds
    "anemic, naked". XBsPONPk0LY 05:48
29. **Off-screen people as a quiet group layer** (a family at the table behind camera). XBsPONPk0LY 14:05

### Levels
30. **Pros refuse a number:** "there's not really a rule for how loud your backgrounds should be, as long as they're
    not distracting", matched by ear against the dialogue. Loud "proud" BGs "get dropped 20 dB" by the mixer.
    4cGCL4KVXhA 17:25; GHlnEhnvXQc 43:55
31. **Measured (4cGCL4KVXhA audio, ebur128 momentary, relative only: a screen recording through YouTube normalisation):**

    | Window | What plays | p50 | p90 |
    |---|---|---|---|
    | 16:35 to 16:41 | "city air" bed auditioned alone, before he says "pull it down" (17:06) | -46.4 | -44.7 |
    | 17:47 to 17:57 | "city night" bed alone, before "let's pull this down" (18:19) | -43.4 | -41.4 |
    | 17:07 to 17:24 | scene playback, dialogue over beds | -23.1 | -19.8 |
    | 37:06 to 38:10 | full scene playback, all layers | -23.3 | -19.2 |

    So a bed **auditioned** alone already sat about 20 to 23 dB under the dialogue's median, and he then pulled it
    down further: the street bed under close dialogue lands roughly 22 to 28 dB under speech. The 38:11 tail (-31) is
    the designed "drug" section with an added motorcycle, not a reference. No clean measurement of a single specific
    (the -10 spike at 24:44 is the dog he called too loud), so event levels stay unmeasured here.

## Versus our reel-sound skill

What matches: specifics in gaps never on words, a cause for every SFX, room 25 to 35 dB under, festival base 18 to 25
under, no looped hum. The real deltas:

1. **Noise as room sound.** The skill builds room sound "from fresh seeded noise". Boykin: noise layers are what gets
   muted and recut (rule 5). Proposal: real unlooped recordings (CC0) with slow drift as the base; synthesized noise
   only as a last resort. Sourabh accepted the current trial ("fine"), so this is a proposal to A/B, not a fix.
2. **No density arc.** The skill sets one level per layer for a whole scene. Pros run dense at the head (establishing
   wide), thin through close dialogue, and swell back in transitions and wides (rule 2). Add a density rule per shot
   type.
3. **No mono-centre / stereo-world split** (rule 8). Add: one mono room layer centre, world layers stereo and panned
   off centre.
4. **Cuts.** The skill's 0.3 to 1.2 s crossfade is for location changes. Add: two-frame centred crossfade on every
   hard cut where the bed changes, A/B tracks when a bed continues, and glide (never step) level changes inside a
   scene (rules 22 to 24).
5. **Reverb only on voices.** Our IR per location goes on voices only. Send the same IR at a lower amount to foley, SFX
   and close specifics so the world sits in the same room (rules 26, 27).
6. **Story-turn pauses.** The skill protects only emotional face holds. Add: a pause that is a story turn (the comic
   button, the awkward beat) gets no specific even if it is a gap (rules 13, 14).
7. **Centre never empty** when a voice is panned off (rule 17).
8. **Numbers are starting points, not gates.** Pros set BGs by ear: "not distracting". Keep our dB rows as starting
   points and let the phone check and his ear decide.
9. **Place truth.** Our search step should include "what does this exact place sound like" (Indian market at Navratri
   evening: two-wheelers, rickshaw bells and horns, shop calls, no western sirens) (rule 9).

## Inside a shop during a conversation: what street sound is right?

Reel five's shop has an **open front** (SCENES.md), so the street is heard through an opening, not through a wall.

- **Filter:** mild high roll-off only, like an open doorway (4 to 8 kHz lowpass, `docs/research/sound-engineering.md`),
  plus the shop's own short room reverb on any close-ish specific. Not the heavy "almost just bass" muffle of a car
  interior or closed room (-t0KxVOyAX0 04:40); that would read as a closed shop.
- **Bed:** a continuous street wash that drifts (two-wheeler traffic, far crowd, a far dhol now and then), real
  recordings, never looped noise, matched to an Indian evening (no sirens, no western horns). About 22 to 28 dB under
  speech while people talk (measured row 31), up a few dB in long gaps and on wides.
- **Room layer:** a mono centre shop layer (fan, hangers, packets, low chatter inside) separate from the street.
- **Specifics:** horn, rickshaw bell, shop boy's call only in pauses, peak landing in the pause, panned slightly off
  centre toward where the front is, faded in and out, 10 to 15 dB under speech (our skill's row; not measured here).
  Pull one if the pause is a story turn (Beta's deadpan, Mummy's "Toh?" win).
- **Density arc for this reel:** it opens on the curtain hook, not an establishing wide, so the street is first
  established by the scripted horn in S1 shot 3 ("Pause: a scooter horn outside"), stays thin under S2 to S3 talk,
  and peaks on the shot 15 pull-back over the whole busy shop. The reverse of Yocum's usual "dense at the head".
- **Across cuts:** the bed stays constant through reverses (Beta left, Mummy right); its level shifts only when the
  camera actually faces the open front (window rule: a street specific when a character looks toward the front).
