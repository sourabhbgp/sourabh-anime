# Reel 8, Scenes 1 to 3: the complete audio (2026-11-03)

Two full mixes, 58.01 s each (Scene 3 now ends at 56.25; 56.25 to 58.01 is the head of Scene 4: dark room and his bike
pulling away, to be replaced when Scene 4 is built).

## Change 2026-11-03 (Sourabh's notes on the end of Scene 3)
1. Mummy no longer says a clean "Bai.." (it read as "bye"). She struggles: **"Be.. ba.. bai.. bai.."**, failed starts, every
   try pulling upward, in the approved W62c/P2d family (v7/P2 recipe, new takes J1 to J3).
2. **Beta cuts her off** in the middle of her second bai: **"Haan haan, bye!"** (dismissive, impatient, normal rude, not
   shouting; takes L1 to L3). He comes in 0.09 s into her second bai; her try fades under him and stops 0.15 s later.
3. "Ohho, Mummy!" removed (not in the locked script). Then replaced by note 4.

## Change 2 (2026-11-03): the spill and his line
Sourabh: "the audio is missing when the glass falls, and the son has to say something at that time."
- **The spill, 6 to 8 dB stronger, four parts:** 38.30 the steel glass tips in her shaking hand (knock, A-17); 38.42 water
  splashes on the tray (Braleven 319418, A-14); 38.50 the water pours onto the blanket (A-13, was A-20); 38.78 the empty
  glass lands on its side on the tray rim and rocks (EntoClash 569286 "Stainless steel clatter", the S1 v3f glass stem, A-13).
  On the phone sim the four peak at A-20 to A-16 (before: the spill A-22.7 alone). Real sounds, no sting.
- **BETA "Ohho, Mummy! Phir gira diya?"** at **39.50 to 41.73** (A-1.5, pan +0.22, piano 16.8 dB under), right after the
  splash, as he rushes in. Take N1 of 3 (N1 annoyed [distracted, eyes on his phone, quickly]; N2 plain [mildly irritated,
  careless, quickly]; N3 casual [a bit fed up, careless, not looking up from his phone, quickly]; v3e settings). All three
  Whisper-perfect; N1 picked as the closest to his Scene 1 voice (234 Hz, tilt -3.8 dB; S1 line 1: 229 Hz, -2.7), English
  Whisper "Oh, mommy, it fell again." Heard in dry, mix, mono and phone. Credits 9,454 to 9,570: 116 used (all-session total 698 of the 1,500 budget).
- **Moved to make room (inside S3-03 only):** door bump 39.50 to **39.30** and his clothes 39.62 to 39.38 (he is in before the
  line); dab 1 40.95 to **40.70** (in his pause after "Mummy!"); dab 2 41.25 to **41.80**; the empty glass set down 41.75 to
  **41.95**; the towel drop (A-31) removed. **Nothing from 42.15 on moved** (chirps, plug, time cut, her call, his cut-in,
  switch: all as in the table above).
Everything after his old line (switch, front door, bike, piano fade, end) moves **+2.01 s**.

**New times for the board (mix seconds):**
| event | was | now |
|---|---|---|
| pat on the bed (S3-10) | 50.35 | 50.30 |
| MUMMY "Be.. ba.. bai.. bai.." first sound | 50.55 ("Bai..") | **50.45** (be 50.45, ba 51.52, bai 52.41, second bai **53.34**) |
| BETA "Haan haan, bye!" | 51.31 ("Haan, bye Mummy!") | **53.43 to 54.31** |
| her voice stops (cut off; her last 0.12 s fades under him) | | **53.58** |
| light switch | 52.60 | **54.61** |
| front door far; bike | 53.30; 53.85 | 55.31; 55.86 |
| piano fades out | 52.7 to 54.4 | 54.71 to 56.41 |
| Scene 3 ends (S4-01) | 54.24 | **56.25** |
So S3-10 (Mummy single) should run about 50.24 to 53.43 and S3-11 (door frame, his line, the switch) from about 53.4 (or a
J-cut a little earlier) to 56.25. 48 kHz 24-bit stereo. Nobody has listened yet: every pick is by Whisper plus
measures. Sourabh judges by ear on `listen.html`.

- `mix-A.wav`: no music in the hook; the piano fades in at 24.6 s as her hand comes over the edge (S2-01b).
- `mix-B.wav`: the same piano from 3.1 s under Scene 1 (about A-30, 32 to 36 dB under his lines), out for the pill box hit
  and the stunned hold (12.1 to 14.3), back softly under the friend line, rising to the Scene 2 level over 24.6 to 27.6.
  Scenes 2 and 3 are the same in A and B, sample for sample in every bus but the music entry. So B's rise at Scene 2 is
  about 12 dB (A-24 to about A-11), more than "a little": a smaller rise would need a quieter Scene 2 in B, and then A and B
  stop being a clean test of the entry alone. His call.
- Her Scene 2 breath is Kahani (ElevenLabs, take K1), not a CC0 recording: the brief lists it under both Voices and Sound;
  her own voice keeps her timbre, and it is unvoiced (AST Groan 0.00).
- `mix-A-alt-adrift.wav`, `mix-A-alt-memorylane.wav`: Mix A with another unused track, same envelope, for the ear.

## Scene 1 is v3f, unchanged
`build_cues.py` copies `hook-test/audio-v3/cues-v3f.json` and changes only the length (end fade moved from 23.49 to 55.4),
and the street and fan files (longer cuts of the SAME recordings from the SAME start). `mix_s1s3.py` is `mix_v3.py` with
additions only. `null_test.py`: over 0 to 23.4 s every bus of Mix A matches `stems-v3f` (voices, outside, foley bit-identical;
fan -138.5 dBFS residual), and the final Mix A matches `hook-audio-v3f.wav` to -138.5 dBFS. Mix B: the same for every bus;
the difference is only its music (and -44.7 dBFS where the pre-limiter stem file clips at the pill box hit, as in v3f).

## Files
- `cues-A.json`, `cues-B.json` (built by `build_cues.py`, never edit by hand), `mix_s1s3.py`, `events-<V>.json` (every
  event with its mix time, for the picture builder), `qa-<V>.json`, `run-<V>.log`, `check-phone-<V>.wav`, `check-mono-<V>.wav`.
- `stems-A/`: buses `voices outside inside foley music pre-limiter` (they sum to pre-limiter), `nomusic.wav`, and every layer
  alone (`layer-<id>.wav`). `stems-B/`: buses only (layers equal A's except the music).
- `picks/`: the voice picks as placed (`mummy-s3-call-J1J2.wav`, `beta-7-haan-haan-bye-L3.wav`, the breaths). Takes, requests, cuts, measures: `media/voice/s3/` (`req/`, `takes/`, `cuts/`,
  `measures.json`, `cut_measure.py`, `ast_labels.py`). Stems and sources: `media/sfx/s2-s3/` (`make_stems.sh`, `fs.py`,
  `synth_phone.py`, `SOURCES.md` with every title, author, URL and licence).
- `codex-review.md`: the independent check. `grades.json`: the per-line grades shown on the page.
- Rebuild: `python3 build_cues.py`, then `.venv-voice/bin/python projects/everyday-ai-totli-zabaan-hi/audio-s1-s3/mix_s1s3.py cues-A.json` (and B).

## Voices (ElevenLabs eleven_v4 Text to Dialogue, stability 0.0, narrator guard line thrown away)
**Credits 8,872 to 9,218: 346 used** (3 Beta, 3 Mummy, 1 breath request); the 2026-11-03 change used 6 more requests,
9,218 to 9,454: 236 more. **Total 582 of the 1,500 budget.**
- **NEW, Mummy J1 to J3** (v7/P2 recipe, ending with "?" for the upward pull; J3 adds "pleading"). J1 "be.. ba.. bai.. bai..":
  be flat, ba +3 st, then both bai rise +11 to +13 st into a squeak (p98 430 to 490 Hz). J2 "be.. be.. bai.. bai..": first bai
  +5.1 st, p98 268 (the approved bai's shape). J3: too high (273 to 324 Hz, rising to 529). **Built by `build_mummy_s3.py`:**
  J1's be (with its failed start), J1's ba, J2's first bai, J1's second bai cut 0.24 s in (still climbing; its squeak never
  comes), gaps 0.30 / 0.32 / 0.28 s. Contours of the result: +0.8, +2.9, +4.5, +2.6 st: every try rises, none falls.
  AST Speech 0.44 to 0.68, Groan at most 0.05; the first piece reads Throat clearing 0.21 (a rough onset). Whisper on the
  mix: "ba ba ba..." loops (its usual failure on her non-words, as in Scene 1); the try alone reads "bAi" only on the last one.
- **NEW, Beta L1 to L3** "Haan haan, bye!": L1 impatient [dismissive, cutting her off, quickly]; L2 annoyed [impatient, not
  letting her finish, already walking out, quickly]; L3 plain [dismissive, a bit rude, cutting her off, quickly]. **Pick L3**:
  0.88 s, Whisper "hA.N hA.N bAI" alone and in the mix, mono and phone; tilt +1.7 dB (L2 +6.0, the brightest, risks a shout;
  L1's haan reads "hAhA"). Placed A-3.0, pan +0.30, wet 13 under (at the door). With a 0.20 s overlap Whisper lost both
  "haan" (her try masked the first), so the overlap is 0.15 s with her last 0.12 s fading.
- Old picks (G3 Ohho and bye, H1c bai) are no longer in the mix; their takes stay on the page for reference.
- (Earlier lines, now out of the mix.) BETA (Chinku), v3e-style bracket tags (speed in the bracket text). G1 annoyed [a quick irritated reflex at the spill,
  quickly] / warm [hurried, already at the door, cheerful, quickly]; G2 plain [mildly irritated, distracted, quickly] /
  casual [warm but in a hurry, leaving, quickly]; G3 distracted [mildly irritated, eyes on his phone, quickly] / friendly
  [in a hurry, warm, walking out the door, quickly]. G1 and G3 said each line twice, so 5 Ohho and 4 bye cuts.
  **Picks: both lines from G3 (second tries), one request, no voice jump.** Ohho G3b: 0.95 s, 259 Hz, tilt -7.3, Whisper
  "ho, mamI!" / "Oh, mommy!". Bye G3b: 0.91 s, 210 Hz, tilt +0.8, Whisper "hA.N, bAi mamI!" (the only cut with every word).
  Runners-up: Ohho G1b (0.78 s, 276 Hz, quickest), bye G2 (187 Hz, warmest low).
- (Earlier, now out of the mix.) MUMMY (Kahani): the approved P2 recipe (plain mood, [trying to call someone, words come out broken, short syllables],
  hyphenated ba-i). H1 exact recipe; H2 + "weak, hopeful"; H3 one bai. **Pick H1 try c**: 0.68 s, 262 Hz (approved S1 bai
  251 to 263 Hz), tilt -8.7 (approved -9.7), AST Speech 0.46 Groan 0.06, Whisper "bAI" / "Bye." Rejected: H3b (Groan 0.28,
  Wail-moan 0.10), H1a/b and H2 (breathy Gasp 0.46, or very dark, tilt -13 to -14: a murmur, moan risk).
- MUMMY breath, K1: [straining, breathing hard through her nose] ... [holds her breath] ... [exhales softly]. Unvoiced (pyin:
  no pitch), AST Gasp/Snort/Breathing, Groan 0.00. Four pieces placed in Scene 2 (a fifth, cut after the Codex review, is in picks).

## Timeline (mix seconds; board konte.json)
| t | event | level (A = -13.4 LUFS) |
|---|---|---|
| 0 to 23.84 | Scene 1 = v3f (see `hook-test/audio-v3/NOTES.md`) | |
| 23.84 | S2-01 empty floor: fan, faint window wash | fan A-28.6 |
| 24.6 to 27.6 | Mix A: piano fades in (B: rises from A-24 to the S2 level) | S2 music about A-11.5 (ridden 2.5 dB down under the breaths) |
| 25.05 | her hand over the mattress edge (sheet) | A-27 |
| 26.35, 26.50 | lean rustle; four strained nose breaths (to 28.5) | A-28; breath A-9 |
| 27.80 | the bed rail creaks once on her shoulder | A-21 |
| 29.60 | one smaller breath at her limit | A-13 |
| 30.15 | her nail on the tile: one tablet ticks | A-23 |
| 30.90 | once more: an inhale, held (silence to 32.35) | A-11 |
| 32.35, 32.40 | the effort gives out: small exhale; arm slack | A-10; A-29 |
| 33.45, 34.15 | hand back onto her chest; she lies back | A-27, A-26 |
| 35.3 to 37.0 | S2-05/06 hold: room, fan, the piano 1 dB up | |
| 37.30 | S3-01 the steel glass lifts off the tray | A-20 |
| 38.30, 38.42, 38.50, 38.78 | the glass tips in her hand; splash on the tray; water onto the blanket; the empty glass lands on its side on the rim and rocks | A-17, -14, -13, -13 |
| 39.30, 39.38 | he pushes the door, it bumps the wall; his clothes | A-21, A-31 |
| 39.50 to 41.73 | **BETA "Ohho, Mummy! Phir gira diya?"** (pan +0.22) | A-1.5, piano 16.8 dB under |
| 40.70, 41.80, 41.95 | towel dab (in his pause), dab 2, the empty glass set down | A-26, -27, -20 |
| 42.15, 42.62 | low-battery chirp, again (our own tone) | A-22, A-21 |
| 43.30, 43.56, 43.88, 44.10 | bell plug out; plug on the tile; his charger in; charging chirp | A-21, -23, -22, -24 |
| 44.60 | he rushes out (clothes, no footsteps) | A-29 |
| 45.3 to 47.4 | TIME CUT: window wash -6 dB (traffic falls away), night insects behind the glass, far dog 46.55, piano +3 dB (the bridge) | night A-41, dog A-31, piano about A-8 |
| 47.05, 47.55 | one deodorant hiss in the hall; he is back (clothes) | A-24 (house IR, LP 3.5 kHz), A-31 |
| 48.75, 49.70 | phone off the cable; the cable taps the wall | A-23, A-25 |
| 50.30 | one soft pat | A-27 |
| 50.45 to 53.58 | **MUMMY "Be.. ba.. bai.. bai.."**, second bai from 53.34, cut off | A-3.0, piano 23 dB under |
| 53.43 to 54.31 | **BETA "Haan haan, bye!"** cutting her off, at the door (pan +0.30) | A-3.0, piano 18 dB under |
| 54.61 | light switch off | A-17 |
| 54.71 to 56.41 | the piano fades out (no music under S4's first beat, as the board asks) | |
| 55.31, 55.86 | far front door; his bike starts outside and pulls away (runs into the S4 head) | A-27, A-30 |

## Music
"In This Moment" by Scott Buckley (CC BY 4.0, https://www.scottbuckley.com.au/library/in-this-moment/), solo piano, file 0.0 s
at mix 3.10 in both mixes (A hears it from 24.6). Never used in a posted reel (checked every project's notes, captions and
`MEDIA.json`; it was a reel four audition only). Width 0.7 (mono fold -1.1 dB on the music bus). Ducks 8 dB under Beta,
14 dB under Mummy (0.25 s in, 0.9 s out). Picked by measures, not by ear: the softest opening of the unused tracks (-31 dB rms,
building to -21 by 50 s), warm (centroid 442 Hz). Alternates: Adrift Among Infinite Stars (Scott Buckley), Memory Lane
(Kevin MacLeod). Lyria not needed.
**Caption credit line:** Music: "In This Moment" by Scott Buckley, released under CC-BY 4.0. www.scottbuckley.com.au

## Measures (both mixes)
- Integrated **-17.7 LUFS** (AAC -17.7), true peak -2.4 dBTP (AAC -2.2), short-term max -13.5, LRA 11.0 (A) / 12.8 (B).
  Pre-limiter +2.8 dB over the ceiling (at the pill box hit, as v3f), worst GR 2.5 dB at 9.37 s (v3f's).
- Per scene: S1 -14.7 (unchanged), S2 -23.1 (A), S3 -19.6 (37.04 to 56.25), dark room after the switch -33.4.
- **The -14 to -15 target is not met, on purpose.** Scene 1 is locked at -14.7; the wordless Scene 2 and the foley Scene 3
  pull the whole down. Reaching -14.5 needs +3.5 dB everywhere (true peak +1 dBTP, more limiting on the locked hook) or a
  loud silent scene. Codex agrees: leave the integrated number to the joined-reel master (two-pass linear loudnorm, measured
  after AAC), and only ride foley up if the phone loses actions.
- Mono fold: mix +0.04 dB, correlation 0.90. Phone sim, voice over everything else: "Phir gira diya?" +24.9, her call +24.6, "Haan haan, bye!" +28.0 dB
  (S1 lines +26.8 to +34.5). Piano 23 dB under her call, 18 under his line. Whisper: every Scene 1 line as v3f; "oho mammI phira girA diyA" in dry, mix, mono and phone; "Haan haan,
  bye!" reads "hA.N hA.N bAI" in the mix, mono and phone (the dry window loops "aba aba", Whisper's short-clip failure); AST on the spill window (foley): Water 0.21, Liquid 0.11, Slosh, Chink;
  her call loops "ba ba ba" (as Scene 1's does: she never says a clean word, which is the point). In S2 the breaths sit 3.4 to 6.1 dB above the piano over their own spans.

## Grades (measures only, strict)
- S2 breath: Pass, risk it reads as gasping (AST Gasp first). Her call: Pass, risk the rough first onset (AST Throat
  clearing 0.21). "Haan haan, bye!": Pass, risk not dismissive enough (L2, the more impatient take, is on the page).
- Against the skills: hook rule kept in A; B breaks "no music in the hook" (PROVEN) by design, entering after 3 s and leaving
  the hit's silence empty. Sad mode: no pops, whooshes or comic sounds; the phone chirps are diegetic story sounds. One continuous
  score through S2 and S3, louder in gaps. No footsteps, no hum bed, nothing looped (the fan's last 19 s are the same
  recording reversed).

## Independent check (Codex, read-only, `codex-review.md`): A 7/10, B 6/10
Fixed: piano ridden 2.5 dB down under the breaths; piano 20 dB under "Bai.." (was 18.3); the breath on the settled S2-05 hold
removed; sources file written (`media/sfx/s2-s3/SOURCES.md`). Kept and flagged: B changes the locked hook (needs his approval);
loudness. (Its notes on the old "Ohho" and bye J-cut no longer apply: both lines were replaced on Sourabh's notes.)

## Listen for these first
1. Does her call sound like a struggle to say "baitho" (not a farewell), and does his cut-in feel rude enough? 2. Do the strain breaths read as effort, not gasping or a moan?
3. Mix A vs B: does the soft piano under the hook help or soften the hook? 4. Is the piano too loud in Scene 2 (about A-11)?
5. The time cut: does the piano lift plus the night carry it? 6. The bike at the very end is cut by the 58 s fade (S4 joins there).
