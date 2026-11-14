# Film 02 audio: notes (v5 current; v4, v3, v2 and v1 kept)

## v5 (2026-11-14): the QA trims, the sad bed back in the kitchen, -1.5 dBTP

`film-audio-v5.wav`: 189.67 s (picture ends 187.67, then the 2 s tail; v4 was 233.17). Integrated -14.2 LUFS, true peak
-1.7 dBTP measured as the worse of the wav and its AAC 256k encode (QA found the v3 render at -0.8 after AAC; the master
loop now encodes AAC and lowers the bus ceiling until the encoded file is at or below -1.5). v4 is kept
(`film-audio-v4.wav`, `timeline-v4.json`, `clips/v4/`, `scripts/v4/`).

### 1. The trims (render/QA-rough1.md section 2, fix 1, adapted to v4's S2)

Every trim in the QA table is applied, with the temple trip tightened as asked (S2-06 2.0, S2-07 2.0, S2-08 2.0, S2-09
2.0, S2-05 2.5, S2-10 3.5; S2-01 2.5, S2-02 2.5, S2-04 2.0). S2-03 and S5-15 are dropped. S3-02 is split into S3-02
(2.5, her "Lo beta, mandir ka prasad"), **S3-02b** (1.5, him laughing on the call, her line running on over him) and
**S3-02c** (2.0, her "...bhi laayi hoon"). `timeline.json` has every new start, length and frame count; each trimmed cut
carries its plan length and the trim in its `change` field.

Re-conformed: every cue keeps its place on its picture. Where a head was trimmed the cue moved back by the same amount
(door close in S2-04, the latch, step and his laugh in S3-01, his far laugh and the clock in S3-05, his far laugh and
the screen-off click in S4-03, the ladle in S5-01, steel and spoon in S5-12, the cover in S5-13, her line in S5-16:
now 0.36 s into the shot). Her S3 line starts 0.2 s into S3-02 so "prasad." ends inside it. Gone with the picture: the
S7-01 gunshot at 1.6 s, the two clock ticks in the cut head of S3-05. S5-15's sound (her leaving, now her sari: no bangles
at night) moves to the head of S5-16. Lines are untouched.

### 2. The sad bed in S5 (QA fix 3, within Sourabh's rule: never music under his game)

The bed no longer fades out at the end of S4: it runs from "Rakh do wahin" through S4 into the kitchen, and a gate takes
it out only where his game is heard (the track keeps its time underneath):

| Film s | What the music does | Picture |
|---|---|---|
| 84.75 to 86.75 | ducked deep (9 dB under its gap level) | S5-01, her back at the stove |
| 86.75 to 89.53 | fades out (2.8 s equal-power) under her call | S5-02 |
| 89.53 to 92.80 | **out**: his game | S5-03, S5-04 (his room, the shout) |
| 92.80 to 95.60 | back in (2.8 s), deep under the rest of the scold | S5-05, her face |
| 96.73 to 96.88, 96.88 to 97.88 | **the true 1 s hole** after "abhi game chal raha hai!" (0.15 s drop, as the posted reel's hole: the one quick drop in the film, because the QA fix asks for a true hole) | S5-06, the hand on the spoon |
| 97.88 to 100.88 | back in over 3 s, the hook's swell inside it on the fall | end of S5-06, S5-07, S5-08 |
| 100.20 to 101.24 | ducked under the clang and its ring | S5-09 |
| 101.24 to 102.54 | risen, under her still face | S5-10 |
| 102.54 to 105.34 | recedes (2.8 s), gone when the game beeps | end of S5-10, start of S5-11 |
| 105.34 to 106.24 | **out**: the beep, his hand moves on | S5-11 |
| 106.24 to 109.04 | back in (2.8 s), rising as she cooks alone | S5-12, S5-13 |
| 109.04 to 117.74 | the bed, ducked under "Khaana rakh diya hai" | S5-14, S5-16 |

For this the S5-14 gunfire and the headphone leak are dropped (with his headphones on we would not hear them), so the bed
can carry her setting down the plate; the game is still heard in S5-03, S5-04 and S5-11. Measured: the music stem is
digital silence under every game moment (S1-07, S5-03/04, S5-11 from the beep, S7-01 to the headphones) and in the hole.

### 3. Against the posted reel (build/COMPARE.md, dB relative to dialogue)

Music in the gaps, posted / ours: S1 -5.8 / -6.5, S3 -12.9 / -9.5, S4 -6.4 / -5.6, S5 -13.2 / -9.3 (the plan's rise
after the clang replaces the posted dip), S6 -6.5 / -6.6, S7 -9.3 / -7.6, S8 -14.1 / -7.1 (our long final holds).
Music under speech within about 1 dB of the posted reel everywhere music plays. S3-04/05's bed is now 5 dB down (the
plan's "sad bed low"; the posted sat low here), S6 back to the posted level.

### Every music in and out, v5 (2.8 s equal-power unless noted)

| # | Music | In | Out |
|---|---|---|---|
| 1 | Touching Moments Two | 13.90 (0.3 s) | 26.85 to 29.65, gone before the game in his ear (S1-07) |
| 2 | Touching Moments Two, resumed | 31.45 to 34.25 (S1-08) | 40.35 to 43.15, thins on the lane, gone before the auto |
| 3 | Touching Moments Two, resumed | 53.85 to 56.65, softly on her smile at the door (S2-10) | crossfade into Sad Trio 64.50 to 67.30 ("Rakh") |
| 4 | Sad Trio (from 35.6 s) | 64.50 to 67.30 | runs through S4 and S5 with the gates above, crossfade into her theme 124.34 to 127.14 (S6-04) |
| 5 | her theme slowed | 124.34 to 127.14 | 138.44 to 141.24, gone before the S7-01 game |
|   | no music | | 141.24 to 149.87: the game, the voice note |
| 6 | Sad Trio (from 121 s) | 149.87 to 152.67, as the headphones come off | crossfade 170.77 to 173.57 (S8-01) |
| 7 | her theme slowed | 170.77 to 173.57 | 186.67 to 189.67 (3 s), the end |

## v4 (kept)


## v4 (2026-11-14): the way to the temple and back, and the posted reel as the bar

`film-audio-v4.wav`, 233.17 s (picture ends 231.17, then the 2 s tail). Integrated -14.2 LUFS, true peak -1.5 dBTP.
v3 is kept (`film-audio-v3.wav`, `timeline-v3.json`, `clips/v3/`, `scripts/v3/`).

### 1. The S2 sequence (director/S2-STRUGGLE.md)

New order in S2: S2-01 to S2-04, **S2-06, S2-07, S2-08, S2-09**, S2-05 (the bell), **S2-10**, then S3-01. Lengths as the
sheet (2.5, 2.0, 2.5, 2.5, 3.0, 4.0); none needed changing for sound. Everything after S2-04 moves 13.5 s later
(S3 61.95, S4 80.95, S5 102.95, S6 146.24, S7 177.74, S8 214.17); `timeline.json` has every new id, start and frame count.

| Cut | Start | Sound |
|---|---|---|
| S2-06 out of the gate | 45.45 | the lane: Bengaluru street air (a JP Nagar recording, CC0), a far pressure cooker whistle from a neighbour's kitchen, one far horn; the theme thins out across the shot |
| S2-07 the auto | 47.95 | the auto's short horn, then the auto passing close left to right (a real CNG auto rickshaw, CC0); no music |
| S2-08 the road | 49.95 | far traffic in the heat, her bangles once as she wipes her forehead |
| S2-09 the temple steps | 52.45 | temple air and crows, two bell strikes far up the steps, a breath as she climbs |
| S2-05 the bell | 54.95 | as built: ONE clear ring; its tail now carries over into S2-10 |
| S2-10 her front door | 57.95 | the street behind her, her tired breath out, the pallu, her bangles as she fixes her hair and gajra; **the theme returns softly on her smile** (fade from 60.55, held 3 dB low through the door opening) |

Her breaths are a CC0 recording of a woman's breathing (AST: sigh), very low; no ElevenLabs. Crows were left out of the
lane on purpose: the only crow recording is already used in the hall and at the temple, and repeating it would be a loop.

### 2. Better than the posted reel: what I compared and what I took from it

`scripts/compare_posted.py` measures each scene against the posted reel's own stems (`video-v9b/mix/`): music and room
relative to each mix's dialogue (`build/COMPARE.md`). Taken from the posted mix where it sat better:
- **S1**: the theme fuller in the gaps (the S1-05 thinning now -1.5 dB, not -4) and 1 dB lower under speech: now -16.2
  under speech / -6.7 in gaps vs posted -16.6 / -5.8.
- **S3-05**: the sad bed low (3 dB down), as the plan says and the posted reel did.
- **S4**: the bed at the posted level (-5.4 vs posted -6.4; was -4.0).
- **"Khaana rakh diya hai"**: in v3 the bed was still fading in under her line. It now starts in the last 1.5 s of S5-15
  as her sari moves away (she is leaving his room; the headphone leak has already faded out, so music and game still
  never overlap). Music under her line: ours 15.4 dB under her voice, posted 15.0.
- **The game** (S5-03 and S7-01): 3 to 4 dB further back. The posted game sat far lower; ours stays the loudest thing in
  S7-01 as the plan asks, but no longer fights the far "halwa? Aaj toh..." (now 13.2 dB clear on the phone sim, was 7.9).
- **S8**: her slowed theme as loud under the narrator as the posted bed (-14.8, same as posted).
Kept where ours is the stronger choice: the room sound (the posted S3, S4 and S8 had almost none), the kitchen and the
game without music (Sourabh's v3 rule; the posted reel had music there), the louder guilt bed in S7.

### 3. Checked against DETAILS.md and EXPRESSION-ARC.md

- The hook and S5 are at NIGHT (about 8 pm): the crows and the evening road outside the kitchen window are replaced by
  far night traffic (no birds).
- No ornaments in S5 or S6: "her bangles moving away" in S5-15 is now her sari moving away. Bangles only where she is
  dressed to go out (S1, S2, S3/S4 have no bangle cues needing them).
- EXPRESSION-ARC's "a small breath" is now heard: S1-08 (she decides not to ask) and S5-10 (still at the stove), very
  low.

### 4. A bug found and fixed

The stem limiters were aligned by correlating a fixed window of programme; after the S2 insert that window fell in
silence and the voice stem came out shifted. They are now aligned by the limiter's measured latency (48 samples, on an
impulse), which cannot drift. v2 and v3 were checked: their windows held signal, so they were aligned correctly.

### Every music in and out, v4 (2.8 s equal-power fades unless noted)

| # | Music | In | Out | Where |
|---|---|---|---|---|
| 1 | Touching Moments Two | 13.90 (0.3 s fade, as posted) | 26.85 to 29.65 | S1; gone before the game in his ear (S1-07) |
| 2 | Touching Moments Two, resumed | 31.45 to 34.25 (S1-08) | 45.55 to 48.35 | the door beat; thins out on the lane (S2-06), gone before the auto |
|   | no music | | | 48.35 to 60.55: the auto, the road, the temple steps, the bell, her breath at the door |
| 3 | Touching Moments Two, resumed | 60.55 to 63.35, softly on her smile (S2-10) | crossfade 72.50 to 75.30 | back home, the sweets; the crossfade starts on "Rakh" |
| 4 | Sad Trio (from 35.6 s) | 72.50 to 75.30 | 100.15 to 102.95 | S3-05 (low) and S4; gone as the kitchen opens |
|   | no music | | | 102.95 to 138.74: the kitchen as the hook, his game, the scold, the swell, clang and quiet, the cover, the plate |
| 5 | Sad Trio, resumed | 138.74 to 141.54 (her sari moving away, end of S5-15) | crossfade 154.34 to 157.14 | "Khaana rakh diya hai", S6 |
| 6 | her theme slowed | 154.34 to 157.14 (S6-04) | 174.94 to 177.74 | S6; gone before the S7-01 game |
|   | no music | | | 177.74 to 187.87: the game and the voice note |
| 7 | Sad Trio (from 121 s) | 187.87 to 190.67, as the headphones come off | crossfade 212.77 to 215.57 | the echoes, the clang alone, the plate, the guilt |
| 8 | her theme slowed | 212.77 to 215.57 (S8-01) | 230.17 to 233.17 (3 s) | the narrator, the night wide, the tail |

Measured: the music stem is digital silence under every game moment, under the kitchen, and under the auto.

## v3 (kept): the note that made the music not continuous


## v3 (2026-11-14, Sourabh's note on v2): the music is not continuous

The music no longer runs for 3.5 minutes. Where an action carries its own strong sound, the music fades out smoothly (2.8 s
equal-power, never a hard stop) and the room carries it; it comes back smoothly where the feeling needs it. Never music and
his game together. Timeline, lines, voices, room, foley and loudness method are unchanged (cuts and lines in
`timeline.json` are identical to v2). Integrated -14.2 LUFS, true peak -1.5 dBTP.

**Every music in and out (film seconds; every fade is 2.8 s equal-power unless noted):**

| # | Music | In (fade from, full at) | Out (fade from, silent at) | Why |
|---|---|---|---|---|
| 1 | Touching Moments Two (from 0.8 s) | 13.90, full at 14.20 (0.3 s, as posted) under the narrator | 26.85 to 29.65 | fades under her held smile and "Beta," (S1-05/06) so it is gone when the game fills his ear (S1-07, 29.65) |
| 2 | Touching Moments Two, resumed where it faded | 31.45 to 34.25, on her held decision (S1-08) | crossfade into Sad Trio, 59.00 to 61.80 | carries the door beat, the bell and the sweets; the crossfade starts on "Rakh" as before |
| 3 | Sad Trio (from 35.6 s) | 59.00 to 61.80 (the crossfade) | 86.65 to 89.45 | carries S3-05 and S4; fades over the end of S4-05 so the kitchen opens with no music, as the hook did |
|   | (no music) | | | 89.45 to 126.74: S5-01 to S5-15. The kitchen (simmer, her call), his game and shout, the hook's swell, clang and ring, the quiet, the beep, the cover, the plate, her bangles leaving his room |
| 4 | Sad Trio, resumed where it faded | 126.74 to 129.54, on "Khaana rakh diya hai" (S5-16) | crossfade into her theme, 140.84 to 143.64 | she has left his game behind (the headphone leak ends at the S5-16 cut); carries S6 |
| 5 | her theme: Touching Moments Two slowed to 0.75 | 140.84 to 143.64 (S6-04) | 161.44 to 164.24 | fades out over the end of S6-07's long hold, gone before the S7-01 game |
|   | (no music) | | | 164.24 to 174.37: S7-01 to the headphones coming off. The game, the buzz, the tap, Neha's voice note |
| 6 | Sad Trio (from 121 s) | 174.37 to 177.17, as the headphones come off and the game goes muffled (S7-05) | crossfade into her theme, 199.27 to 202.07 | the echoes, the clang alone, the plate, his hands on his head (the guilt) |
| 7 | her theme, Touching Moments Two's opening slowed | 199.27 to 202.07 (S8-01) | 216.67 to 219.67 (3 s, the end) | under the S8 narrator, the night wide and the 2 s tail |

Other v3 changes, for the same rule: the faint game from his earbuds under the morning theme (S1-02, S1-04, S2-03) is
gone (with earbuds in we would not hear it anyway); the very low muffled game under his look down (S7-10) is gone (the
music carries the guilt); the game leaking from his headphones ends at the S5-16 cut. The muffled game at his neck in
S7-05 overlaps the music's return by about 0.6 s at -40, as the note allows.

Measured: the music stem is digital silence under every game moment (S1-07, S5-03 to S5-15, S7-01 to the headphones) and
under the kitchen S5-01/02. Her call is 1.0 LU over the hook's (v2 0.5). The ducking is unchanged wherever music plays.

v2 is kept: `film-audio-v2.wav`, `timeline-v2.json`, `clips/v2/`, its scripts in `scripts/v2/`. `listen.html` has v3 at
the top, then v2 and v1, and each scene beside the posted reel's and v2's.


## v2 (2026-11-14, Sourabh's notes on v1)

1. **Music: the reel four score.** Touching Moments Two - Higher is Mummy's theme (from 0.8 s, as posted); Sad Trio is
   the sad bed from "Rakh do wahin" (from 35.6 s, as posted). Same plan otherwise: one continuous bed, the 2.8 s
   equal-power crossfade starting on "Rakh", the same ducking, the theme returning slowed (Touching Moments Two at 0.75,
   rubberband R3) at S6-04 and under the S8 narrator. Sad Trio is long enough, but the leitmotif interlude still splits
   it: 35.6 to 120.4 s before S6-04, then 121 to 150 s from S7-05, so no part repeats. Touching Moments Two has long
   rests (only the piano's top notes); the posted reel bridged them with `light_fill.py` (a soft wash of the same music),
   so v2 runs that same tool (copied to `scripts/`) on every rest that would leave a hole, on the theme and on both slowed
   returns. Measured: the theme never drops under -27 LUFS (1 s) in a gap; the bed after "Rakh" never stops (lowest -46,
   deep under the S7-01 game, as planned). +2.5 dB on the theme as posted.
2. **Loudness: -14.1 LUFS integrated, true peak -1.5 dBTP.** One film gain (+2.9 dB over v1) on all three stems, the
   hook included, so the hook and the body keep their relation (her call: hook -9.8, S5 -9.3 LUFS). The hook is now built
   from its exact stems (null -74 dB against the posted `hook.wav`) and limited with everything else: its loudest peaks
   (the shout, the clang) come down by up to 2.9 dB, i.e. they stay where the posted hook had them while everything around
   them is 2.9 dB louder. Last transients are tamed on their own stems (oversampled peak limiter at -1 dBFS on voice and on
   room+foley); the bus limiter then works at most 2.7 dB (on Neha's voice note). Lines now sit about 1.5 LU over the
   posted reel. Only the hook's first 3 s window passes -10 LUFS short-term (-9.7).
3. **His laugh on the call.** One ElevenLabs take (Beta, Chinku, `scripts/eleven_dialogue.py`, 67 characters:
   `[amused] [laughs] Haha! [laughs] Hahaha... [chuckles] Haha.`), `src/voice/laugh-take1.mp3`; three variants cut at
   its silences. S3-01: near (he is close at frame right, his back to us), 9 dB down, 1.75 s in, before her line. S3-05:
   muffled and far (band-limited, mostly room), 3.0 s in as the pull reveals him. S4-03: far, 1.7 s in as she looks up,
   before the screen-off click. They never duck the music and never sit on her words. AST on the take: Gasp, Snicker,
   Chuckle, Laughter (a soft laugh, not a belly laugh).

v1 is kept: `film-audio-v1.wav`, `timeline-v1.json`, `clips/v1/`, and its scripts in `scripts/v1/`. The v1 notes below
are updated where v2 changed them.


v1 built 2026-11-14 from `BRIEF-sound.md`. Everything is rebuilt by `zsh scripts/run.sh` (about 80 s; add `--ast` for the
classifier check). One cue sheet, `scripts/cues.py`, holds every cut, line, room bed, foley cue and music cue; stems,
mix, `timeline.json` and the scene clips all come from it.

## What is here

| File | What |
|---|---|
| `film-audio-v5.wav` (v4, v3, v2, v1 kept) | the whole part 1 (v5: 189.67 s; the numbers in this row are v1's), 48 kHz stereo 24-bit, 219.67 s: picture to 217.67 s (end of S8-04), then 2 s of the bed tailing out (v1: `film-audio-v1.wav`) |
| `timeline.json` | (v2; cuts unchanged from v1, the three laughs added) every cut (start, length, `start_frame` and `frames` on the 24 fps grid, plan length and reason where changed), every line's audible in and out and the cut it starts on, hook events, every sound event, the music cues |
| `stems/` | v2 `voice.wav`, `room-foley.wav`, `music.wav`, 32-bit float (film gain and the stem peak limiters applied, before the bus limiter; the hook part is the posted hook's own stems). Their sum is the master before the bus limiter |
| `scripts/` | `cues.py` (the sheet), `build.py`, `hook_parts.py`, `game.py`, `music_prep.py`, `page.py`, `check.py`, `ast_check.py`, `run.sh` |
| `listen.html` | v2 at the top, v1 below; each scene as its own clip with the posted reel's same scene and v1 beside it |
| `CREDITS.md` | music credit line for the description; every sound's source and licence |
| `build/CHECK.md`, `build/AST.md` | the numbers below; `build/` is scratch otherwise (decode cache) |
| `parts/` | the hook's stems and the reused swell and clang (exact posted chains) |

## Read this first: the posted hook audio runs 0.148 s early

The posted `hook.wav` (and the posted reel C) is 7104 samples (0.148 s) AHEAD of its own `timeline.json`: cross-correlation
on the voice, the clang and the rewind all give the same lag. The clang is at 8.412 s, not 8.56. I kept the posted audio
untouched and moved every hook cut 0.148 s earlier so picture meets sound; H7 takes the time back so S1-01 still starts at
13.90 (the posted join point). My hook stems null against the posted `hook.wav` to -74 dB (`parts/hook-null.txt`), so the
stems are exact. The posted picture agrees: scene detection on `out/final-instagram-c.mp4` finds its hook cuts at 4.27,
7.17 and 9.47 s, which are the real audio times (4.252, 7.152, 9.452 here), not the old file's 4.40, 7.30, 9.60. So the
moved hook cuts reproduce the posted picture timing exactly. Picture builders: cut the hook to this `timeline.json`.

## Timeline: every change from the plan

Hook: H1 2.752 (plan 2.90), H2 to H6 as planned but 0.148 s earlier, H7 0.988 (plan 0.84). Then:

| Cut | Plan | Now | Why |
|---|---|---|---|
| S1-02 | 2.70 | 3.05 | the narrator take (as posted) ends at 19.23; her line starts 0.52 s later, 0.2 s into S1-03, as she steps out |
| S1-03 | 3.20 | 3.70 | her line is 2.80 s; his "Haan haan" starts 0.2 s after her last word, still on her settle; "theek lag rahi ho" lands on S1-04 |
| S5-02 | 2.40 | 2.78 | the take runs unbroken from "Beta!" to the split before "halwa" (2.98 s); "Beta!" starts 0.2 s before the cut, over her back in S5-01 |
| S5-03 | 2.70 | 2.27 | his shout comes 0.05 s after her "Aaj toh..." as in the posted take (he cuts her off) and starts 0.15 s before his face |
| S5-04 | 1.50 | 1.00 | the cut back to her lands right after "Mummy!"; the take runs on unbroken, no pause added. 1.0 s is short for a close: if the board wants 1.5, the shout must start 0.5 s earlier on S5-03 |
| S7-03 | 2.40 | 2.83 | Neha's "Bhaiya! ... wish kiya na?" is 2.28 s with no gap; the cut lands in her real 0.39 s pause before "Kya gift diya?" |
| S8-01 | 4.00 | 3.50 | so "bas ek ghanta bacha hai" lands on S8-03 with the narrator take unchanged |
| S8-02 | 4.00 | 3.50 | same |

Scene starts, plan vs now: S1 13.9 / 13.90, S2 34.1 / 34.95, S3 47.6 / 48.45, S4 66.6 / 67.45, S5 88.6 / 89.45,
S6 132.4 / 132.74, S7 163.9 / 164.24, S8 199.9 / 200.67; picture end 217.9 / 217.67.

Plan note: the plan's S5-06 says "about 1.2 s of silence" but its own lengths give 2.4 s; here his last word ends 0.57 s
before S5-06, so the held grip is 2.07 s of quiet before the fall (the hook has 1.2 s).

## Voices

All from the posted voice track (`video-v9b/voice/voice-full-b.wav`): the approved takes at the posted processing, which
already carries Neha's phone band and the grey echoes. No ElevenLabs calls. Splits sit in measured pauses (envelope), and
"gajar ka | halwa" in the take's -53 dB stop gap 2.98 s in (Whisper word times agree).

| Line | Treatment |
|---|---|
| Narrator S1 | exactly as posted: same take, starts at 13.90 as in the posted reel, dry |
| "Beta," / "mujhe mandir tak le..." | "Beta," clean in the hall; the rest low-passed (1.3 kHz), 8 dB down, from inside his earbud with the game in front |
| "...gajar ka" / "halwa? Aaj toh..." | on her face in the kitchen; then far through his door: band-limited, 7 dB down, mostly room |
| "Kya hai yaar Mummy!" / the rest | close in his room; the rest through the doorway with the posted hook's own chain, so S5 sounds like the hook |
| "Khaana rakh diya hai" | 1.5 dB down, a little of his room around it (she is at the door) |
| Neha, echoes, narrator S8 | as posted |

Level (v2): every body line sits about 1.5 LU over the same words in the posted reel, the cost of -14 integrated
(`build/CHECK.md` section 1; the far and muffled lines are quieter on purpose). Her S5 call sits 0.5 LU over the hook's
call (in v1 1.3; in the posted reel 1.6), because the hook's loudest words are now limited with everything else.

## Music (v2; v3 adds the fades listed at the top)

| Cue | Track | In | Out | Note |
|---|---|---|---|---|
| Mummy's theme | Touching Moments Two - Higher (from 0.8 s, as posted) | 13.90 S1-01, under the narrator | 61.8 | rests bridged as posted; thins under her held smile (S1-05), drops on S2-02, carries the door beat and the bell |
| sad bed | Sad Trio (from 35.6 s, as posted) | 59.00, on "Rakh" | S6-04 | 2.8 s equal-power crossfade starting on "Rakh do wahin"; the box tap stays dry |
| her theme returns | Touching Moments Two from 0.8 s, slowed to 0.75, darker, a long soft room | S6-04 (crossfade) | S7-05 | the morning melody, now sad; deep under the S7-01 game |
| bed comes up | Sad Trio continued from 121 s | S7-05, as the headphones come off | S8-01 | rises 2 s as the game goes muffled |
| her theme, S8 | Touching Moments Two's opening, slowed the same way | S8-01 (crossfade) | the end, 3 s fade | under the narrator, rings out over the night wide and the tail |

v1 used Danse Morialta, Heartbreaking and Memory Lane; Sourabh chose the reel four score for v2 (the old score is the
emotion floor).

Ducking (dB on cues levelled to -22.5 LUFS; voices at -18 before the body gain): -3.5 in gaps, -13.5 under speech before
"Rakh", -12 after, the dip starting 0.35 s before the word and coming back over 0.9 s; silent scenes S2, S4, S6 up 1.5
to 2 dB (about 6 dB under speech); deep, never stopped: under the hook's swell and clang (-10), the post-clang quiet (-12),
S6-07's hold (-8), the S7-01 game (-14), the clang alone in S7-09 (-12). The bed never drops out: its lowest one-second
reading after "Rakh" is -44 LUFS (deep under the S7 game), apart from the final fade.

## Room and foley

Morning hall: the ceiling fan (far, air not hum), birds through the north window, far crows and road; late morning the
birds thin out into the afternoon; the hall clock where the plan names it (single ticks, one a second, on S3-05 and S4-02);
one far pressure cooker whistle from a neighbour's kitchen on the S2-01 wide pan (Do Thaliyan's vetted recording, AST
Steam). Kitchen: the simmer, a steel ladle, the evening road
through the sink window. His room: our own battle game, mouse and keys. Her room at night: another fan, far crickets
through the closed window, one far dog and one far scooter in S6-02 only. Night hall: the same hall fan, crickets, the
clock. Beds breathe (a slow seeded drift of about 2 dB) and thin 3 dB under speech. Nothing loops: every bed fits inside its
recording (far layers fade out early instead), except the two fans, which play on in reverse from where their file ends
(stationary air, no loop point). `build.py` stops with an error if any other bed is too short for its stretch.

Seen actions: her bangles behind the door before the latch, silk and bangles on the twirl (under her line, seen, low), the
purse, the soft front door, ONE temple bell strike whose ring carries over the cut into S3, the front door latch, the
cardboard mithai box on the table, the screen-off click, gunfire in her pauses on S5-03, the hook's exact swell, clang,
bounces and ring in S5, one game beep, the mouse, the steel cover down, the plate on his desk, her bangles leaving, her
light switch, the phone buzz and tap, the headphones off, a muffled hit and "eliminated", the clang alone in the grey
(the hook's, 2 dB down), the cover lifted, the clock. Nothing on the tear, no footsteps, no notification sounds, no comic
sounds, nothing new on a face hold.

AST classifier on every new recording as cut (`build/AST.md`) replaced four first picks: a night-street file had people
talking (now Do Thaliyan's crickets), a simmer read as an engine (now sections that read Boiling and Water), one mouse
file had speech in it (another section), a koel read as whistling (dropped: S4-05 is "the bed alone").

## Loudness (v2)

Integrated -14.1 LUFS, true peak -1.5 dBTP, mono fold-down -0.7 dB. Every line clear on the phone sim (dialogue 8 to 24
dB over everything else; the far "halwa? Aaj toh..." 7.9 and the earbud line 8.8 are the lowest on purpose; the far
laughs sit under the bed by design). v1 was -16.3 with the hook untouched; Sourabh chose -14 for v2 (see v2 item 2).

## What may sound weaker than the posted reel, and what I did

- **I cannot listen.** Every judgement here is measured (line loudness against the posted reel, music over the bed in
  300 Hz to 4 kHz, phone sim, AST labels, limiter work). A fresh ear (reel-qa) should hear it before you do, then you.
- **"mujhe mandir tak le..." is muffled now** (the brief's split): in the posted reel it was clean. It is low-passed at 1.3
  kHz, not 750 Hz, so the words still read (8.9 dB over the game on the phone sim).
- **"Aaj toh..." is far now:** in the posted reel it was close. It is 7 dB down with the gunfire moved into her pauses so
  the words read (7.4 dB on the phone sim). If it reads too weak, raise `L07b` in `cues.py`.
- **The game is ours** (synthesized), not a real game; it may sound plainer than a real battle game.
- **The leitmotif is a slowed copy** (rubberband R3 at 0.75); piano can smear a little when slowed. If it does, 0.8 is
  the next try (`music_prep.py`).
- **v2: the hook's shout and clang peaks are limited** (up to 2.9 dB) to reach -14; the rest of the hook is 2.9 dB louder
  than posted. If the clang loses its bite, the fix is a little less film gain (about -14.5).
- **v2: the laugh is a soft one** (AST: gasp, snicker, chuckle). If it reads as a gasp, the take has two more variants
  unused (1.45 to 2.42 s and 3.70 to 4.45 s in the file).
- **The fans run on in reverse** where their file is shorter than the stretch (the hall fan in S4 and at night, her fan in
  S6). Stationary air hides it; if anything is heard, it would be in S4 or S6.

## Open requests

1. ~~His laugh~~ and ~~loudness~~: done in v2.
2. **S5-04 at 1.0 s** (above): fine for audio; the board may want it longer.
3. The ending is open: the bed tails out 2 s after S8-04; ending A or B continues from `cues.py`.
