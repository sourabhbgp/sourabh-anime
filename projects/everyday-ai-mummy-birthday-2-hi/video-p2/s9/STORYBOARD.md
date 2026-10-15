# Part 2, S9 storyboard v3: the march song in quick cuts, his faces change every line, her ears, the ear pull, the close

Director: 2026-10-07. **v3 re-plans S9 for three changes from Sourabh (2026-10-07):** (1) the NEW approved audio, the
fast school-band-march take (17.01 s); (2) MORE ANGLES, quick cuts on the sung beats: five camera angles on him and
her (two NEW: a low HERO angle and a SIDE profile); (3) HIS FACE CHANGES every line (v1 kept him eyes shut with one
expression the whole song). S9 still ends on the ear pull with the approved S11 narrator over it and the approved END
CARD exactly as built in v1 (`make_s9.py`, only its times shift with the narrator).

Inputs: "S9 v2" lyric text in `../../script-roman.txt`; the approved audio `../../media/voice/s9/approved/s9-audio.mp3`
(= `fast/song-march-2.mp3`, 17.01 s: his ONE take `fast/march-2.wav` 12.02 s with the throat clear at the start, then
her laugh + line `lines/short-S1-n-m1-2.wav` laid at file **11.32**, 0.70 s before his take ends); the S11 narrator
`../../media/voice/s11/approved/s11-audio.mp3` (take 1, used to 9.43 s); v1 render `render/s9-v1.mp4` and
`snap/v1-cuts-sheet.jpg`; `../../media/art/ART-MAP.md` "S9"; `.claude/skills/reel/SKILL.md`.

S9 follows S7 directly (S8 and S10 are cut). Mode: shots 1 and 2 quiet sad mode; from the throat clear on, comedy, the
jokes on HIM (his card, his drawing, his singing), never on her hurt. No tears anywhere. No stickers (the words are
sung). Sine easing, max push 1.10, characters about half the frame (the spoon insert is the one exception). Everything
moves: every shot has a push or a hard pose swap.

## Duration: 29.83 s (895 frames), 25 shots

LEAD = **2.90 s** (silent screen time before file 0.00, unchanged: her welling, his panic, the spoon, the mic pose).
Scene time = file time + 2.90. His take ends file 11.82 (scene 14.72); her last sound ends file 16.48 (scene **19.38**).
**NARR_AT = 19.55** (her last sound + 0.17, v1's offset): the S11 narrator's soft laugh lands on the ear pull while they
are still laughing. His last word ends S11 file 9.28 = scene 28.83; the END CARD holds 1.00 s more: **DUR = 29.8333**.
Sum: the silent lead 2.90 + song and her line 16.48 + 0.17 to NARR_AT + the narrator and end card 10.28 (9.28 + 1.00) = 29.83. The audio is never re-cut.

## Voice: measured windows

Method (2026-10-07, this take): 20 ms RMS at -38 and -30 dBFS (gaps <= 60 ms merged) on the approved mp3 AND on each part
(`fast/march-2.wav` alone, `lines/short-S1-n-m1-2.wav` alone), autocorrelation pitch per 40 ms; Whisper large-v3-turbo
(mlx, hi) on `march-2.wav` and on the mix for the word order (all 20 words found in order). Word starts are the **-30 dBFS
onsets**; these syllable onsets ARE the march beat the cuts land on (no BPM is claimed). Her part offset **11.32** is
confirmed: her local 0.62 to 1.00 lands at mix 11.94 to 12.32 exactly. Her word windows are v2's measured ones on the
same part file, shifted (+11.32 file).

Pitch above about 550 Hz in the tracker is the lag floor (a consonant or noise), never a real note. This take has **no
high held note in line 4**: the highest sustained note is "-my" in line 1 (about 348 Hz).

| Word / sound | File | Scene | Notes |
|---|---|---|---|
| THROAT CLEAR | 0.00 to 0.60 | 2.90 to 3.50 | two bursts (0.00 to 0.22, 0.30 to 0.60), the voiced "ahem" gliding 270 down to 116 Hz; peak -15 dBFS = the take's loudest: no gain change |
| [silence] | 0.60 to 1.06 | 3.50 to 3.96 | |
| "Hap-" | 1.08 to 1.34 | 3.98 to 4.24 | ~270 Hz |
| "-py" | 1.48 to 1.54 | 4.38 to 4.44 | short; the 0.14 s gap before it (4.24 to 4.38) takes the knee thump |
| "birth-" | 1.64 to 1.86 | 4.54 to 4.76 | ~305 Hz |
| "-day" | 2.00 to 2.40 | 4.90 to 5.30 | ~267 Hz held |
| "Mum-" | 2.46 to 2.66 | 5.36 to 5.56 | |
| "-my..." | 2.88 to 3.56 | 5.78 to 6.46 | the grand held note, ~348 Hz, the song's highest sustained note |
| [gap] | 3.56 to 3.94 | 6.46 to 6.84 | 0.38 s |
| "Class" | 3.94 to 4.20 | 6.84 to 7.10 | |
| "2" (do) | 4.34 to 4.58 | 7.24 to 7.48 | |
| "mein" | 4.66 to 4.90 | 7.56 to 7.80 | |
| "jo" | 5.00 to 5.16 | 7.90 to 8.06 | |
| "banaya..." | 5.16 to 6.20 | 8.06 to 9.10 | "-ya" held ~286 Hz from about 8.58 |
| [gap] | 6.20 to 6.70 | 9.10 to 9.60 | 0.50 s, the song's longest |
| "Aaj" | 6.70 to 6.96 | 9.60 to 9.86 | |
| "bhi" | 7.10 to 7.36 | 10.00 to 10.26 | |
| "wahi" | 7.46 to 7.82 | 10.36 to 10.72 | |
| "banaya..." | 7.94 to 8.98 | 10.84 to 11.88 | "-ya" falls 250 down to 210 Hz from about 11.34 |
| [gap] | 8.98 to 9.14 | 11.88 to 12.04 | 0.16 s |
| "Kyunki" | 9.14 to 9.42 | 12.04 to 12.32 | |
| "drawing" | 9.50 to 9.88 | 12.40 to 12.78 | |
| "kar-" | 10.00 to 10.18 | 12.90 to 13.08 | |
| "-na" | 10.28 to 10.60 | 13.18 to 13.50 | ~296 Hz held; "karna" is line 4's LONGEST word (the strain face goes here) |
| [pause] | 10.60 to 10.86 | 13.50 to 13.76 | 0.26 s |
| "ab" | 10.86 to 10.98 | 13.76 to 13.88 | |
| "tak" | 11.12 to 11.22 | 14.02 to 14.12 | |
| "na aaya!" THE CRACK | 11.34 to 11.82 | 14.24 to 14.72 | "na" from 14.24; "aaya" glides DOWN 232 to 154 Hz (14.26 to 14.46), then **the voice breaks and goes breathy from file 11.60 (scene 14.50)** to its end 14.72 (builder confirms by ear) |
| HER LAUGH | 11.58 to 12.08 | 14.48 to 14.98 | bursts 14.48 to 14.56 and 14.64 to 14.74 (both OVER his crack), 14.84 on. **BRIGHT MUSIC IN 14.48** |
| "Bas" | 12.10 to 12.40 | 15.00 to 15.30 | laughed |
| "karo" | 12.50 to 12.94 | 15.40 to 15.84 | |
| "beta..." | 13.10 to 13.38 | 16.00 to 16.28 | |
| [laughing] breaths | 13.42 to 13.94 | 16.32 to 16.84 | |
| "isse achha" | 14.06 to 14.86 | 16.96 to 17.76 | isse 16.96 to 17.24, achha 17.32 to 17.76 |
| "toh tum" | 14.94 to 15.14 | 17.84 to 18.04 | |
| "game hi" | 15.22 to 15.86 | 18.12 to 18.76 | |
| "khel lo!" | 15.92 to 16.48 | 18.82 to 19.38 | her last sound |
| file end | 17.01 | 19.91 | silence after 19.38 |
| S11 narrator (file 0.00 at NARR_AT 19.55) | S11 0.02 to 9.28 | 19.57 to 28.83 | soft laugh 0.02 to 1.12 (RMS 0.30 to 0.94); words 1.42 to 3.44 ("Sourabh ki kahani abhi baaki hai"), 4.06 to 4.74 ("Comment mein batao" = CARD_Q 23.61), 5.20 to 7.76, 8.26 to 9.28 ("Aur follow karo", "follow" at 8.74 = CARD_F 28.29) |

## The space, the card, the spoon (fixed)

- **Hall-side shots** (`kneel`, `low` set, `ears`, `pull`, NEW `side`): he is screen LEFT, she screen RIGHT. The camera
  is on the hall side of the him-her line in every one of them; never crossed.
- **Her side** (her POV `panic`, `mic`, `sing` set; NEW `hero` from low near her feet): his RIGHT hand (the spoon) is
  screen LEFT. **Correction of v2:** the art draws the chest of drawers and the covered plate at screen RIGHT in every POV
  panel (`pov-grin`, `panic`, `mic`; `panic-look` darts right to it). `hero` keeps the chest of drawers out of frame (it
  stands beside her door, beside the camera).
- **Him:** from shot 6 down on one knee, kneeling exactly as in `p2s9-kneel` (same knee down, same foot forward; v2's
  "right knee is the near knee in side views" is dropped: in a true profile facing right his LEFT side is toward us).
  **The spoon in his RIGHT hand** from shot 3 to the end, bowl just below his chin, never across his lips. His LEFT palm
  on his heart, except where his LEFT hand acts: it POINTS at the card (shot 11, `side`) and scratches the back of his
  head (shot 17, `side-wince`).
- **Her:** on her threshold, braid and the mint-green dupatta with the maroon border as drawn in `p2s7-ots2-v4` and
  `p2s9-kneel`.
- **The card:** hers from the cut into shot 1 (the hand-back, heard). Both hands (1) -> RIGHT hand alone at lower chest
  (5) -> RIGHT hand, waist (the `low` set) and held LOW at her waist toward him in `side` (11, 17, so the card is IN the
  pointing shot) -> flat on her RIGHT ear (`ears`) -> the pull (art accepted mirrored in v1: card in her LEFT, pinch
  with her RIGHT). Its FRONT never faces the camera: no composite.
- **The plate:** spoon on the rim only in shot 3; no spoon on the plate in any later panel that shows it.
- **End state:** both laughing at her doorway, he on one knee, the ear pull, the narrator and the END CARD.

## Shot table (scene time)

TALK = lip flap. O.S. = the voice is off screen. Push = whole-panel `.kb` scale, sine; a family's push CONTINUES across
its returns (store the last scale, never restart). Every cut lands on a measured -30 dBFS sung onset or in a line gap.

**His face per line (Sourabh's note):** L1 grand, eyes SHUT (the opening); L2 eyes POP OPEN, proud grin, then he POINTS
at the card; L3 a cheeky WINK, eyebrows up, at her; L4 a sheepish WINCE (scratching his head), the STRAIN on "karna"
(eyes squeezed), then on the crack ONE EYE PEEKS at her to check if she is laughing; then CAUGHT. **His angle per line:**
L1 wide `kneel` -> close `sing` -> NEW `hero`; L2 close (`sing-pop`) -> NEW `side`; L3 `hero` (wink); L4 `side` (wince)
-> close (strain, peek). **Her reactions** (the `low` set, over his kneeling shoulder) sit between them: confused,
glance at the card, twitch (twice), eyebrow, break, then the laugh with ears shut.

| # | Start | End | Panel | Angle | Expression / action | Move | Sound |
|---|---|---|---|---|---|---|---|
| 1 | 0.00 | 1.10 | `p2s9-ots2-well` (reuse) | OTS over his standing shoulder | her eyes down at the card, welling, no drop | 1.00 to 1.03, her eyes | card between fingers 0.03; S7 bed holds |
| 2 | 1.10 | 2.00 | `p2s9-panic`, swap `p2s9-panic-look` 1.55 (reuse) | her POV | his grin gone, small panic; eyes dart to the plate (screen right) | 1.00 to 1.03 | sad bed fades out 1.00 to 2.20 |
| 3 | 2.00 | 2.60 | `p2s9-spoon`, swap `p2s9-spoon-up` 2.30 (reuse) | INSERT | his right hand takes the spoon, lifts it | 1.00 to 1.03 | spoon clink 2.32 |
| 4 | 2.60 | 3.50 | `p2s9-mic`, swap `p2s9-mic-ahem` 2.88 (reuse) | her POV | singer's pose, eyes shut; the swap = the pompous "ahem" | 1.00 to 1.03 | THROAT CLEAR 2.90 to 3.50 |
| 5 | 3.50 | 4.30 | `p2s9-ots2-up` (reuse) | OTS (he is standing) | CONFUSED 1: she looks up at him, fingertip at her eye | 1.00 to 1.03 | "Hap-" 3.98 to 4.24 (O.S.) |
| 6 | 4.30 | 4.86 | `p2s9-kneel` (reuse, TALK) | **WIDE** side two-shot | THE REVEAL: he has dropped to one knee; L1 face: eyes SHUT, grand; she stares down confused | 1.00 to 1.02, between them | KNEE THUMP 4.31 (in the 4.24 to 4.38 gap, on the cut); flap "-py" 4.38 to 4.44, "birth-" 4.54 to 4.76 |
| 7 | 4.86 | 5.34 | `p2s9-sing` (reuse, TALK) | **CLOSE** on his face and spoon, her POV down | L1: eyes squeezed SHUT, head back, filmy | 1.00 to 1.02, his face | flap "-day" 4.90 to 5.30 |
| 8 | 5.34 | 6.40 | NEW `p2s9-hero` (TALK) | **HERO**, low, looking up at him | L1: chest out, chin up, eyes SHUT, the grand held note, a film hero | 1.00 to 1.04, his face | flap "Mum-" 5.36 to 5.56, "-my..." 5.78 to 6.40 (cap WIDE on the held note; its -38 dB tail to 6.46 plays O.S.) |
| 9 | 6.40 | 6.84 | `p2s9-low` (reuse) | OTS low, over his kneeling head | CONFUSED 2: brows knit, mouth pulled sideways | 1.00 to 1.01 | the "-my" tail and the 0.38 s gap |
| 10 | 6.84 | 7.86 | NEW EDIT `p2s9-sing-pop` (TALK) | CLOSE | L2: on "Class" his eyes POP OPEN, brows high, a huge PROUD grin up at her | 1.02 to 1.04 (continues 7) | flap "Class 2 mein" 6.84 to 7.80 |
| 11 | 7.86 | 8.56 | NEW `p2s9-side` (TALK) | **SIDE** profile, him LEFT facing right, her waist-down at the RIGHT edge | L2: eyes open, proud grin, his LEFT hand POINTS at the card held low in her right hand | 1.00 to 1.03, his face to the card | flap "jo bana-" 7.90 to 8.56 |
| 12 | 8.56 | 9.60 | `p2s9-low-glance` (reuse) | OTS low | following his finger her eyes DROP to the card: recognition, lips pressed | 1.01 to 1.03 | "-ya..." held 8.58 to 9.10 (O.S.), the 0.50 s gap |
| 13 | 9.60 | 10.34 | NEW EDIT `p2s9-hero-wink` (TALK) | HERO | L3: a big cheeky WINK at her, eyebrows up, sly grin | 1.04 to 1.05 (continues 8) | flap "Aaj bhi" 9.60 to 10.26 |
| 14 | 10.34 | 10.84 | `p2s9-low-twitch` (reuse) | OTS low | LIPS TWITCH: one corner pulling up against her will (the same card, again) | 1.03 to 1.035 | "wahi" 10.36 to 10.72 (O.S.) |
| 15 | 10.84 | 11.40 | `p2s9-hero-wink` (TALK) | HERO | wink held, eyebrows bouncing on the beat (push only) | 1.05 to 1.06 | flap "bana-" 10.84 to 11.40 |
| 16 | 11.40 | 11.90 | `p2s9-low-twitch` (reuse) | OTS low | the twitch held, eyes narrowing | 1.035 to 1.045 | "-ya..." falling to 11.88 (O.S.) |
| 17 | 11.90 | 12.40 | NEW EDIT `p2s9-side-wince` (TALK) | SIDE | L4: SHEEPISH WINCE: LEFT hand scratching the back of his head, eyes squinted sideways up at her, an awkward "eek" grin | 1.03 to 1.05 (continues 11) | flap "Kyunki" 12.04 to 12.32 |
| 18 | 12.40 | 12.90 | `p2s9-low-brow` (reuse) | OTS low | EYEBROW UP: "really? drawing?" | 1.045 to 1.06 | "drawing" 12.40 to 12.78 (O.S.) |
| 19 | 12.90 | 13.76 | `p2s9-sing-strain` (reuse, no flap) | CLOSE | L4: the STRAIN: eyes squeezed, teeth bared, fist tight on the spoon | 1.04 to 1.07 (continues 10) | "karna" 12.90 to 13.50 on the grimace; the 0.26 s pause |
| 20 | 13.76 | 14.24 | `p2s9-low-break` (reuse) | OTS low | SHE IS ABOUT TO BURST: lips clamped, cheeks puffed, eyes crinkling | 1.06 to 1.07 | "ab tak" 13.76 to 14.12 (O.S.) |
| 21 | 14.24 | 14.80 | NEW EDIT `p2s9-sing-peek` (no flap) | CLOSE | THE PEEK: on "na aaya" and the crack, one eye still squeezed, the other cracked OPEN peeking up at her, that brow cocked: is she laughing? (her first two bursts answer him, O.S.) | 1.07 to 1.09 | "na aaya!" 14.24 to 14.72, voice breaks 14.50; HER LAUGH 14.48, 14.64 (O.S.); BRIGHT MUSIC IN 14.48 |
| 22 | 14.80 | 16.30 | `p2s9-ears` (reuse, TALK) | OTS low (same camera as `low`) | she laughs out loud, both ears shut, card flat on her right ear | 1.00 to 1.04, her face | bangles 14.78; flap the burst 14.84 to 14.98, "Bas karo, beta..." 15.00 to 16.28 |
| 23 | 16.30 | 16.94 | `p2s9-sing-caught` (reuse) | CLOSE | CAUGHT: both eyes open, sheepish frozen grin, spoon lowered | 1.09 to 1.095 | her laughing breaths 16.32 to 16.84 (O.S.) |
| 24 | 16.94 | 19.40 | `p2s9-ears` (TALK) | OTS low | the punchline, laughing through it | 1.04 to 1.07 | flap "isse achha toh tum game hi khel lo!" 16.96 to 19.38 |
| 25 | 19.40 | 29.83 | `p2s9-pull`, swaps `p2s9-pull-b` 19.90 to 20.75, then 21.50 held (reuse) | WIDE side two-shot | the ear pull, both laughing; held under the narrator; END CARD as built | 1.00 to 1.10, her hand to between their faces | bangles 19.43, slide scuff 19.55, bangles 21.52; NARR_AT 19.55; CARD_Q 23.61; CARD_F 28.29; end 29.8333 |

Rhythm: sad 2.0 s -> spoon 0.6 -> mic and "ahem" 0.9 -> her puzzled look 0.8 -> the song in 16 shots of 0.44 to 1.06 s
(average 0.66 s, every cut on a sung onset) -> her laugh and line 1.5 + caught 0.64 + 2.46 -> the pull and the close
10.4 s (as v1, which Sourabh approved for the end card). His five angles in the song: wide, close, hero, side, close; no
two adjacent shots share a camera except the face-only swaps inside one shot.

## Geography across every cut

| Cut | From -> To | Why it reads continuous |
|---|---|---|
| 0.00 to 4.30 | as v2 (ots2-well, panic, spoon, mic, ots2-up) | unchanged shots, unchanged reasons (reverse on the S7 line; the POV eyeline darts to the plate at screen right; the hand leaves the insert upward and arrives at his chin) |
| 4.30 | ots2-up -> `kneel` | cut on action: the knee lands on the cut (thump 4.31) between "Hap-" and "-py"; she looked up, finds him low; him LEFT, her RIGHT |
| 4.86 | kneel -> `sing` | her eyeline down = the POV angle; spoon screen LEFT in POV |
| 5.34 | sing -> `hero` | same side of the line (her side), the camera drops to the floor: the spoon stays screen LEFT, his face lifted toward her just above the lens; the held note "Mum-my" starts on the cut |
| 6.40, 8.56, 10.34, 11.40, 12.40, 13.76 | his angles -> `low` set | reverse on the line, camera behind his kneeling head (lower LEFT), she RIGHT, card in her right hand at the waist |
| 6.84, 12.90, 14.24, 16.30 | `low`/`ears` -> close (`sing` family) | her POV down again; the close push continues from where it stopped |
| 7.86 | sing-pop -> `side` | he finishes "mein" looking up at her proud; the side view shows WHAT he is proud of: his near (LEFT) hand points at the card in her hand at the right edge. Hall side: him LEFT facing right, her RIGHT |
| 8.56 | side -> `low-glance` | eyeline match: his finger points at the card, her eyes drop to the card |
| 9.60, 10.84 | `low` set -> `hero` | her side again, low; the wink goes to her just above the lens |
| 11.90 | low-twitch -> `side-wince` (in the 11.88 to 12.04 line gap) | his near hand goes from his heart to the back of his head: caught being honest ("Kyunki...") |
| 14.80 | sing-peek -> `ears` | he peeks to check; the cut answers him: she is laughing, ears shut |
| 16.94 | caught -> `ears` | same camera as shot 22 |
| 19.40 | ears -> `pull` | cut on action (a hand leaves her ear for his ear); the side axis of shot 6 |

## Mouth list

| Panel | Lines | Shapes | Status |
|---|---|---|---|
| `p2s9-kneel` | "-py", "birth-" 4.38 to 4.76 | closed, slightly open, open, wide "aa" | EXISTS |
| `p2s9-sing` | "-day" 4.90 to 5.30 | closed, open, wide "aa", round "oo" | EXISTS |
| `p2s9-hero` | "Mum-my..." 5.36 to 6.40 | closed, slightly open, open, wide "aa"; eyes shut and chin up kept | NEW grid |
| `p2s9-sing-pop` | "Class 2 mein" 6.84 to 7.80 | closed proud grin, open, wide "aa", round "oo" (do) | NEW grid |
| `p2s9-side` | "jo bana-" 7.90 to 8.56 | profile: closed grin, slightly open, open, round "oo" (jo) | NEW grid |
| `p2s9-hero-wink` | "Aaj bhi" 9.60 to 10.26, "bana-" 10.84 to 11.40 | closed sly grin, slightly open, open, wide "aa"; the wink kept | NEW grid |
| `p2s9-side-wince` | "Kyunki" 12.04 to 12.32 | profile: closed teeth grin, slightly open, open, round "oo" (kyun) | NEW grid |
| `p2s9-ears` | the burst 14.84 to 14.98, "Bas karo, beta..." 15.00 to 16.28, "isse achha ... khel lo!" 16.96 to 19.38 | closed smile, slightly open, open, wide laugh | EXISTS |

No flap on `sing-strain` ("karna" on the grimace) or `sing-peek` (the cracking "aaya" on an open wobbly mouth), nor on
the `low` set, `sing-caught`, `mic*`, `ots2-*`, `pull*`. mouth0 everywhere outside the windows. Her flap never runs on
his crack (her array and his are separate files).

## SOUND LIST

| Time | Cue | File | Level | Notes |
|---|---|---|---|---|
| 0.03 | card between fingers (the hand-back) | P1 `paper-fold-crease.mp3` first 0.12 s, hp 600 | 0.075 (as v1) | |
| 2.32 | spoon off the steel plate | `s9/sfx/spoon-clink.wav` | 1.0 (as v1) | |
| 2.90 to 3.50 | the throat clear | the approved audio | no change | the take's loudest burst; no gain lift |
| 4.29 | his track pants as he drops | P1 `swish-soft.mp3` 0.15 s, lp 2500 | 0.04 (as v1) | |
| 4.31 | knee on tile | `s9/sfx/knee.wav` | 1.0 (as v1) | in the 0.14 s gap between "Hap-" and "-py", on the cut |
| 14.78 | her bangles, hands to her ears | `../s7/sfx/bangle.wav` | 2.1 (as v1) | on the cut into `ears` |
| 19.43 | her bangles at the ear pull | `../s7/sfx/bangle.wav` | 2.4 (as v1) | |
| 19.55 | his slide scuffs the tile as he tips | P1 `swish-soft.mp3` 0.15 s, lp 600 | 0.024 (as v1) | |
| 21.52 | her bangles, the second tug | `../s7/sfx/bangle.wav` | 1.6 (as v1) | |

No other foley: the song is a cappella (the march is in his voice), so the cuts carry the beat, not added drums.

## MUSIC

| Time | What | Notes |
|---|---|---|
| 0.00 to 1.00 | S7's bed (strings "Unraveling", Scott Buckley; piano "Sad Trio", Kevin MacLeod; both CC BY 4.0) at S7's end levels | continued from S7's end file position (S1 v12 numbers in the builder notes) |
| 1.00 to 2.20 | sad bed fades OUT (sine) | |
| 2.20 to 14.48 | SILENCE | the spoon, the "ahem", the whole a cappella march |
| **14.48** | **BRIGHT CUE IN on her first laugh burst**, 0.20 s fade-in from the cue's downbeat | it lands while he peeks and his voice cracks: the cue belongs to HER laugh |
| 14.94 to 15.24 | full until "Bas" minus 0.06, ducked about 8 dB by "Bas" plus 0.24 | |
| 15.24 to 19.38 | ducked under her line | |
| 19.38 to 19.55 | up for the ear pull, -3 dB at NARR_AT | |
| 19.55 to 29.83 | ducked under the narrator (S11 windows), small rises in his two longer gaps, faded out over the last 1.5 s | as v1, shifted with NARR_AT |

`MUSIC` is one constant at the top of `s9/music.py`. **Default: "Heartwarming", Kevin MacLeod (CC BY 4.0), from 2.10 s
(its first full-band entry)**, as v1. Sourabh can swap it (path + downbeat) by ear; `None` renders silence from 2.20.
Caption credit last line.

## ART LIST

### Reused unchanged (all S9 v1 art, ART-MAP "S9")
`ots2-well`, `ots2-up`, `panic`, `panic-look`, `spoon`, `spoon-up`, `mic`, `mic-ahem`, `kneel` (+ mouths), `sing` (+
mouths), `sing-strain`, `sing-caught`, `low`, `low-glance`, `low-twitch`, `low-brow`, `low-break`, `ears` (+ mouths),
`pull`, `pull-b`. Not used in v3: none dropped from v1's art.

### Art chat (fresh), Sourabh's Chrome. Uploads (first message)
`brand/characters/mummy-beta-sheet.png`; `media/art/edits/ref-hall-up-900.png`; `edits/s9ref-ots2v4-941.png`,
`edits/s9ref-povgrin-941.png`, `edits/s9ref-twostepv4-941.png`, `edits/s9ref-doorv4-941.png` (existing); NEW 941 px copies
`edits/s9ref-kneel-941.png` (of `p2s9-kneel-hd`: his exact kneel, which knee is down, the spoon hand, her card hand) and
`edits/s9ref-sing-941.png` (of `p2s9-sing-hd`: his exact look, hair, t-shirt and spoon at this distance). 3 tries per
image at most. Both new panels are SINGLE 9:16 images (grids drew people too big in v1). Record every panel, edit and
mouth box in ART-MAP under "S9".

### Style wrapper (prefix both new panels, VERBATIM as S9 v1 used it): S7 v4's wrapper, written out in full

> Make ONE image: a clean 2x2 grid of four EQUAL vertical 9:16 panels with thin white gutters, same cartoon style as the
> uploaded character sheet and night panels (modern 2D Indian animated short, bold clean outlines, soft cel shading).
> It is NIGHT, 11:55 pm, in the same house as the uploaded hall and bedroom panels. MUMMY exactly as in the uploaded
> bedroom panel: pale lavender cotton nightie, long soft black braid over one shoulder, thin gold bangles, small gold
> studs, a small red bindi; at 11:55 she has not slept yet but was just about to, so she looks a little SLEEPY: heavy,
> half-lowered eyelids, soft drowsy eyes, a little puffy, hair slightly loose from the pillow (braid a bit messy), the
> look of someone woken from almost-sleep; still awake and alert enough to talk, not yawning, not eyes closed; in the
> emotional beats her eyes still shine, with that drowsy weight (Sourabh, 2026-10-06); she was in bed without a dupatta and has just GRABBED one to answer the door: a plain pale mint-green cotton dupatta with a thin maroon border, no buttis, soft cotton, the exact colour and border of
> the saree in the uploaded doorway panel, worn as a shawl round BOTH shoulders with both ends hanging down her front, exactly as in the uploaded over-the-shoulder panel; the SAME dupatta in every panel. BETA exactly as in the uploaded hall panel: navy t-shirt, grey track pants with two white side stripes, black
> slides with white stripes on his feet, messy curly black hair, black over-ear headphones resting round his NECK (both
> cups on his neck, both ears bare and normal, never on his ears). The hall is dark and cool blue (tiles, framed flower
> prints, a long red patterned rug, a low dark-wood chest of drawers beside her bedroom door with a steel plate under a
> closed steel domed cover on top of it). Her bedroom is lit only by her bedside lamp, ON but LOW, a warm small pool;
> when her door is open the warm light spills out onto the hall tiles and onto him. The handmade card is ONE flat landscape card, a little wider than tall (about 1.15 to 1), about the size of a large
> postcard, never folded: its BACK is the red-and-gold floral print of an old Indian wedding card (he cut it from one);
> its FRONT is plain cream and completely BLANK (a drawing will be added later). There is NO ribbon, NO bow, NO gift paper
> anywhere. Absolutely no text, letters, numbers or logos anywhere: every card face and page is BLANK, the phone
> has no logo. No phone screen faces the viewer. No tears, no wet streaks, no shine dots on the cheeks: sadness only in
> the eyes, brows, pressed lips and chin. In panels that show a person they take at most about HALF the panel height,
> the room visible above the head and on both sides, faces at least 15 percent in from both edges. Close inserts of hands
> and objects are the one exception.

S9 sentence added after the wrapper (as v1): "In this scene the mood turns FUNNY: big, clear cartoon comedy
expressions in the style of the sheet, never grotesque. The steel spoon is a plain steel tablespoon. When Beta holds it as
a microphone, it is in his RIGHT hand with its bowl just BELOW his chin, never covering his lips. Five fingers on every
hand."

Single-image line, added after the wrapper and the S9 sentence for both new panels: "This time make ONE single vertical
9:16 image, not a grid (the grid words above describe only the style)."

#### New panel 1, `p2s9-hero` (HIM, the low HERO angle, her side; TALK)

"A LOW HERO ANGLE looking UP at Beta from near the floor on her side: the camera is just in front of her feet on her
lamp-lit threshold, low and tilted up. Beta is down on one knee one arm's length in front of her, kneeling exactly as in
the uploaded kneeling picture (same knee down, same foot forward), seen from below so he looks grand like a film hero:
from his knee to the top of his head about HALF the panel height, his head in the upper middle of the panel and at least
20 percent below the top edge. Above and behind him the dark blue hall ceiling, the framed flower prints on the walls and
the hall running back to his blue-lit room; her warm door light falls on him from the front and below. The steel
tablespoon like a microphone in his RIGHT hand, which is on the LEFT of the panel, its bowl just below his chin, never
covering his lips; his LEFT palm flat on his heart, on the RIGHT of the panel. Chest out, chin up, face lifted toward her
just ABOVE the camera, eyes SHUT, brows high, mouth OPEN wide on a big grand held note: full filmy pride. No card in his
hands. Mummy is not in this panel. No chest of drawers and no plate in this panel. Headphones round his neck, both ears
bare. Not crying. Five fingers on every hand."

#### New panel 2, `p2s9-side` (HIM in profile, her at the edge; TALK)

"A SIDE VIEW from the dark blue hall at his kneeling head height, square to the line between them, on the same side of
them as the uploaded kneeling two-shot. Beta in clean PROFILE on the LEFT half of the panel, facing RIGHT toward her,
down on one knee exactly as in the uploaded kneeling two-shot (same knee down, same foot forward); from the top of his
head to the floor about HALF the panel height, room above his head. At the RIGHT edge, Mummy on her threshold from the
waist down only (the lavender nightie, the maroon-bordered ends of the mint-green dupatta hanging down), her head and
shoulders out of the top of the panel; she holds the card LOW at her waist in her RIGHT hand, the same hand as in the
uploaded kneeling two-shot, red-and-gold back outward, the card clearly visible. Warm light from her door on the right
lights his face; the dark hall behind him on the left. The steel tablespoon like a microphone in his RIGHT hand (the FAR
hand, away from us), its bowl just below his chin in front of his face, never covering his lips. His LEFT hand (the NEAR
hand, toward us) is lifted and POINTS with the index finger up at the card in her hand. His face in profile: eyes wide
OPEN, looking at the card, a big PROUD grin, eyebrows up, mouth open singing: 'see, I made this!'. Headphones round his
neck, both ears bare. If the chest of drawers shows behind her, the covered steel plate on it has NO spoon on it."

### Single edits (Version B: square crop, edit, `fitpaste.py` back, feathered; masked, diffed against the base; never chained)

Each edit's chat message starts "Edit the uploaded picture." and uploads only its square crop.

1. `p2s9-sing-pop` (base `p2s9-sing`, FACE ONLY; crop as v1's `edits/s9-sing-crop-200-200-1200.png`): "The same
   picture, only his face changes: both eyes POP wide OPEN, looking straight up at us, eyebrows high, a huge PROUD grin
   with the mouth open singing: 'Class 2, remember?'. The spoon, the hands and everything else exactly the same. Not
   crying." Ellipse 470,330 to 910,830 (v1's sing face ellipse).
2. `p2s9-sing-peek` (base `p2s9-sing`, FACE ONLY; same crop): "The same picture, only his face changes: he is straining
   on a high note that has just cracked: his right eye (on the LEFT of the picture) still squeezed shut, his LEFT eye (on
   the RIGHT of the picture) cracked OPEN and peeking up at us, that eyebrow cocked high, the mouth open in a wide wobbly
   'aa', a cheeky 'is she laughing?' look. The spoon and everything else exactly the same. Not crying." Same ellipse.
3. `p2s9-hero-wink` (base `p2s9-hero`, FACE ONLY): "The same picture, only his face changes: a big cheeky WINK up at her
   just above the camera: his LEFT eye (on the RIGHT of the picture) shut in a wink, the other eye open and twinkling,
   both eyebrows lifted, a sly grin with the mouth open singing. The spoon and everything else exactly the same." Ellipse
   over the face (measured on the art).
4. `p2s9-side-wince` (base `p2s9-side`, FACE + LEFT ARM): "The same picture, only his face and his LEFT arm change: a
   SHEEPISH wince: his LEFT hand has stopped pointing and scratches the back of his head, his eyes squinted and glancing
   sideways up toward the card, teeth showing in an awkward 'eek' grin, brows pulled up in the middle, mouth a little
   open singing. The spoon hand, Mummy, the card and everything else exactly the same. Five fingers." Mask: polygon over
   his head and the whole left arm (both the pointing arm of the base and the new arm position).

### Mouth grids (5)
`scripts/align_mouths.py crop` on each face box, then in the edits chat: "four versions of this same face in a 2x2 grid,
only the mouth changes: ..." then `cut`. mouth0 must cover the base's open mouth (check.png). Boxes and centres in ART-MAP.
1. `p2s9-hero`: "closed, slightly open, open, wide open on a big sung 'aa'; eyes shut, brows and the lifted chin kept
   exactly; the spoon bowl below the chin untouched".
2. `p2s9-sing-pop`: "closed in a proud grin, open, wide open on a big sung 'aa', rounded 'oo'; the wide open eyes and high
   brows kept exactly; the spoon untouched".
3. `p2s9-side` (profile): "closed in a proud grin, slightly open, open, rounded 'oo'; the side view, the open eyes and
   brows kept exactly; the spoon untouched".
4. `p2s9-hero-wink`: "closed in a sly grin, slightly open, open, wide open on a sung 'aa'; the wink and the lifted brows
   kept exactly; the spoon untouched".
5. `p2s9-side-wince` (profile): "closed with the teeth showing in an awkward grin, slightly open, open, rounded 'oo'; the
   side view, the squinted eyes and brows kept exactly; the hand on his head untouched".

### Image count
New panels 2 (`hero`, `side`) + single edits 4 (`sing-pop`, `sing-peek`, `hero-wink`, `side-wince`) + mouth grids 5
(`hero`, `sing-pop`, `side`, `hero-wink`, `side-wince`) = **11 new ChatGPT images**. Fallback if the art day runs out: drop the `side-wince` mouth grid (its flap is only
0.28 s): draw the wince with the mouth open on "kyoon" and play shot 17 with no flap, as strain and peek (10 images). Order: the two panels first (the
edits and grids depend on them), then the four edits, then the five mouth grids.

### Gate before scenes
Framing on both new panels (him about half the height, room above, face at least 15 percent in from both edges and below
the y 230 safe line after the build crop). `hero`: spoon in his RIGHT hand on the panel's LEFT, no chest of drawers, his
face looks just above the lens, low angle reads clearly. `side`: true profile facing RIGHT, the spoon in the FAR (right)
hand under his chin, the NEAR (left) hand pointing, the card visible in HER RIGHT hand at the right edge, red-gold back out,
the same knee down as `kneel`. Five fingers; headphones on his neck, ears bare; no tears. Every edit diffed against its
base (outside the mask identical). Background stability: no part warps; every move is a whole-panel push or a drawn
pose swap.

## Builder notes

- **`s9/make_s9.py`:** LEAD 2.90 (unchanged); `NARR_AT = 19.55` (her last sound 19.38 + 0.17); NARR_LAST 9.28, NARR_USE
  9.43, TAIL 1.00, `DUR = round((NARR_AT + NARR_LAST + TAIL) * 30) / 30` = 29.8333 (895 frames); `CARD_Q = NARR_AT + 4.06`
  (23.61), `CARD_F = NARR_AT + 8.74` (28.29); the END CARD block itself unchanged. `KNEEL_END` goes (shot 6 ends 4.86 by
  the table). SHOTS = the 25-row table above. Push continuity per family: close (`sing`, `sing-pop`, `sing-strain`,
  `sing-peek`, `sing-caught`) 1.00 -> 1.02 -> 1.04 -> 1.07 -> 1.09 -> 1.095; `hero` family 1.00 -> 1.04 -> 1.05 -> 1.06;
  `side` family 1.00 -> 1.03 -> 1.05; `low` family as the table; `ears` 1.00 -> 1.04 -> 1.07; `pull` 1.00 -> 1.10.
  Pull swaps: `pull-b` 19.90 to 20.75, then from 21.50 held. New PLANNED names `hero`, `hero-wink`, `side`,
  `side-wince`, `sing-pop`, `sing-peek`; stand-ins until the art exists: `hero`, `hero-wink` -> `sing`; `side`,
  `side-wince` -> `kneel`; `sing-pop`, `sing-peek` -> `sing`. Measure the crops and view centres (`CROP`, `PT`) on the
  new art; `hero`/`side` crops keep him about half the frame.
- **FLAPW** (scene s, cap 3): `kneel` him [(4.38, 4.76)]; `sing` him [(4.90, 5.30)]; `hero` him [(5.36, 6.40)];
  `sing-pop` him [(6.84, 7.80)]; `side` him [(7.90, 8.56)]; `hero-wink` him [(9.60, 10.26), (10.84, 11.40)];
  `side-wince` him [(12.04, 12.32)]; `ears` her [(14.84, 14.98), (15.00, 16.28), (16.96, 19.38)]. MOUTHSETS gains the
  five new names.
- **`s9/flap_states.py`:** PARTS him = `media/voice/s9/fast/march-2.wav` at 0.00; her = `lines/short-S1-n-m1-2.wav` at
  **11.32**; N = 17.02 s (the `L` dir changes for his part).
- **FOLEY** (make_s9.py): 0.03 card; 2.32 spoon; 4.29 swish; 4.31 knee; 14.78 bangles; 19.43 bangles; 19.55 scuff;
  21.52 bangles (levels as v1).
- **`s9/mix.sh`:** unchanged logic: the approved mp3 at LEAD (no gain change inside it), the S11 take to 9.43 at NARR_AT.
- **`s9/music.py`** (coordinator, S1 is now v12, 29.70 s): `S1_DUR = 29.70`, `TAIL_DB = 5.0`,
  `S1_LAYERS = [("unraveling.mp3", 35.62, 15.37, -29.3, 1.5, 1.5), ("sad-trio.mp3", 36.99, 18.69, -28.8, 1.2, 1.5)]`
  verbatim. The old `4.90 + LEAD` term in the sad-trio tuple is gone (the new tuples give t0 directly); the `LEAD = 15.07`
  constant is no longer used by S1_LAYERS. S2 to S7 durations unchanged. `B_IN = 14.48`. BRIGHT =
  `[(14.48, OFF), (14.68, 0.0), (14.94, 0.0), (15.24, DUCK_HER), (19.38, DUCK_HER), (NARR_AT, -3.0), (N(0.30), -4.0),
  (N(1.20), DUCK_NARR), ...]` with the N() narrator ducks and gap rises exactly as v1, then `(DUR - 1.50, DUCK_NARR),
  (DUR, OFF)`. `MUSIC` stays Heartwarming from 2.10 by default.
- Join: S9 after S7 in the join script (5 ms crossfade on the bed at the S7/S9 cut).
- Shortest shots are 9 (0.44 s, starts in the "-my" tail) and 17 (0.50 s, starts in the L3/L4 gap): both already took
  their time from the dead air BEFORE them. Never move a cut off a sung onset by more than 0.06 s; never shorten the peek
  below 0.50 s.

## Decisions for the producer

1. **Five angles, 16 shots in the song** (average 0.66 s), every cut on a sung onset: wide `kneel`, close `sing` family,
   NEW low `hero`, NEW `side` profile, and her `low` set between them.
2. **His face changes every line** (Sourabh's note): grand eyes shut (L1), eyes pop open + proud grin + he POINTS at the
   card (L2), the WINK (L3), the sheepish WINCE with a head scratch, the STRAIN, and the PEEK on the crack (L4), then
   CAUGHT.
3. **This take has no high note in line 4:** the strain goes on "karna" (the line's longest word); the crack is the voice
   breaking on "aaya" (from 14.50). Her laugh bursts in at 14.48 over his peek, so the peek is answered by the sound
   before the cut to her face.
4. **The bright cue at 14.48** on her first burst (Heartwarming by default; his pick by ear).
5. **Length: S9 = 29.83 s** (lead 2.90, song + her line 16.48, 0.17 to NARR_AT, the narrator and end card 10.28).
6. **11 new ChatGPT images**; all 20 S9 v1 images reused.
