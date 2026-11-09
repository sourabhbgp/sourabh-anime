# Reel 8 hook, Scene 1 v3: complete audio (2026-11-03)

Mix **v3d**, 20.1 s, `hook-audio-v3-final.wav` (48 kHz 24-bit stereo, md5 d38b32b2692ef9680be441917e093b72).
Nobody has listened yet: every pick is by measure plus Whisper plus AST. Sourabh judges by ear on `listen.html`.
Script and timing: `concepts/scene1-v3.md`. The old hook files (`hook-test/render/`, `mix_hook.py`, `cues-v*.json`) are untouched.

## Files
- `hook-audio-v3-final.wav`: the mix. `hook-audio-v3-events.json`: every event with its mix time (for the picture builder).
- `cues.json`: every placement and level (version v3d). It was revised in place (v3a to v3d) rather than one file per version: v3b raised A 0.7 dB, set the limiter to -2.4 dBFS and the open street to A-19 (v3a measured -15.3 LUFS and -1.3 dBTP after AAC); v3c lifted Mummy 1 dB and made her drier; v3d is the Codex fixes below. `mix_v3.py`: the mix (helpers copied unchanged from `hook-test/mix_hook.py`:
  synthesized IRs, constant-power pan, raised-cosine envelopes, BS.1770 meter, stem peak limiter; STFT lowpass sweep for the glass).
  Rebuild: `.venv-voice/bin/python projects/everyday-ai-totli-zabaan-hi/hook-test/audio-v3/mix_v3.py [--no-whisper]`.
- `stems/`: buses `voices`, `outside`, `inside`, `foley`, `pre-limiter` (pre-limiter; the four buses sum to it) and `layer-<id>.wav`
  for every layer as it sits in the mix (end fade applied). All 24-bit PCM.
- `picks/`: the five voice picks (copies of `media/voice/hook-v3/picks/`). `qa.json`: all measures of the last run.
- `check-phone.wav` (phone-speaker chain: mono, HP 500 Hz, LP 8 kHz, +4 dB at 6 kHz), `check-mono.wav`.
- New foley stems: `media/sfx/hook-v3/` (`make_stems.sh` cuts them from `src/`). Beds reused from `media/sfx/hook/` (v1, `SOURCES.md` there).
- Voice takes: `media/voice/hook-v3/` (`req/` request files, `takes/` raw, `cuts/` line and try cuts, `picks/`).

## Timeline (mix seconds; voices placed by speech onset)
| t | event | level (A = -13.6 LUFS, Beta close) |
|---|---|---|
| 0.00 | street from above fades in over 0.12 s; crow caw 0.23; scooter peak 0.35; far road | open street A-15.9 (0 to 0.9 s) |
| 0.50 to 2.88 | BETA 1 (take B3). Through-the-window chain (HP 200, LP 3 kHz, house IR wet 9 under, A-4) crossfaded equal-gain into close (HP 80, light 2:1 comp, bedroom IR wet 19 under) over 0.90 to 1.50 | line A-0.4 |
| 0.90 to 1.50 | the glass: outside bus lowpass 16 kHz to 700 Hz (exponential, sine-eased) and -12 dB; crows, road, scooter gone by 2.2 | no glass sound, no whoosh |
| 0.95 to 1.60 | fan pre-laps in under the glass move; fan rattle from 1.2 | fan A-28 in gaps |
| 3.00 | plate scrape (her weak push), 0.55 s | A-21 |
| 3.36 | pat 1 beside her | A-24 |
| 3.62 to 5.57 | MUMMY (N1d), tries at 3.62, 3.97, 4.53, 5.21; bedroom IR wet 16 under, pan -0.10 | A-3.0 |
| 5.00 | pat 2, between her bai tries, tail faded out by 5.17 | A-28 |
| 5.88 to 10.00 | BETA 2 (take B1), close | A+0.5 |
| 10.00 to 10.60 | fan and wash dip 5 dB (down by 10.12, back by 10.60) | |
| 10.16 | CLATTER (737401) + tray thud (Kenney, +5 ms), tails faded out 10.62 to 10.84 | clatter A+2.0 momentary, stem peak capped -3 dBFS; thud A-8 |
| 10.89 to 13.56 | BETA 3 (take B3), pan +0.08 | A-1.0 |
| 13.76 | call button into her palm | A-22 |
| 13.95 to 16.25 | BETA 4 (take B2), pan +0.10 | A-1.5 |
| 16.30 | door creak, pan +0.35, room wet 9 under | A-19 |
| 16.70, 17.12, 17.55 | pats on the empty bed | A-25, -28, -31 |
| about 17.8 to 19.75 | room only: fan rises 2 dB (16.6 to 17.6), wash drops to A-37 (16.2 to 17.0) | all non-voice A-26.7 |
| 19.75 to 20.10 | end fade on everything (Scene 2 decides the real join) | |

Background under Beta (rides drawn from his phrase spans): fan -2 dB, window wash -3 dB, 0.12 s down before each line,
0.35 s back after. Measured background (outside + inside) under each line: b1 A-21.8 (the first second is outside),
Mummy A-27.5, b2 A-30.6, b3 A-30.4, b4 A-30.0. Fan under b2 A-31.5, in gaps A-27.9, in the hold A-27.0. Window wash A-33.7, hold A-37.4.

## Measures (v3d)
- Integrated **-14.8 LUFS** (after AAC 192k also -14.8), LRA 5.8 LU, short-term max -13.4 LUFS.
- True peak **-2.4 dBTP** (-2.3 after AAC). Bus: 4x oversampled alimiter, ceiling -2.4 dBFS, attack 1 ms, release 150 ms.
  Pre-limiter peak -0.3 dBFS (+2.1 dB over the ceiling, rule at most 3); worst gain reduction 2.0 dB at 6.22 s (start of "Ab kya").
- Mono fold: mix -0.06 dB, outside -0.36, foley -0.15; L/R correlation 0.97.
- Phone sim, each voice over everything else: b1 +27.3, Mummy +25.3, b2 +35.5, b3 +34.0, b4 +32.1 dB. Clatter on the phone A-1.2.
- Whisper large-v3-turbo (hi) on the mix, mono and phone: every Beta word heard, except "kuch" in b2 heard as "ucha" in mix/mono/phone.
  The voice stem alone in a 1.1 s window also gives "puCha" and a 1.5 s window of the mix gives "kuCha": the "k" release is weak
  in the take, the beds are not masking it. Mummy: dry "ba ba ba bAI bAI?"; in the mix Whisper hi loops "ba ba ba..." (its failure
  on non-words); en mode gave "B-bye?" on the phone sim and "B...bye...bye?" on the mix in one run, "B...B..." in another (unstable).

## Voices
Cast: BETA Chinku, MUMMY Kahani, eleven_v4 Text to Dialogue, stability 0.0, narrator guard line at the end of each request (thrown away).
**Credits: 6,523 used before, 7,673 after: 1,150 used** (3 Beta + 9 Mummy requests).

### Beta (3 takes: `req/beta-B1.txt` = B2, `beta-B3.txt` with different tags)
Tags (the pace field in `eleven_dialogue.py` is ignored, so speed went into the bracket text): B1/B2 line 1 annoyed
[loudly, quickly, eyes on his phone]; line 2 frustrated [raising his voice, impatient, quickly]; line 3 annoyed [quickly, into
his earbud, venting to a friend]; line 4 deadpan [flat, quickly, already walking away]. B3: careless [loudly, quickly, not looking
up from his phone], annoyed [louder, impatient, talking fast], casual [quick, to a friend on the phone, venting], plain
[dismissive, flat, quickly]. No angry or shouting tags.

| line | B1 | B2 | B3 | pick |
|---|---|---|---|---|
| 1 | 2.05 s, 287 Hz (p10-p90 216-330) | 2.11 s, 279 Hz | 2.17 s, 255 Hz (171-317) | **B3**: least shouty raised voice |
| 2 | 3.18 s active, 252 Hz (150-339) | 3.03 s, 278 Hz; **"samajh mein aa raha"**: nahi lost, rejected | 3.27 s, 249 Hz | **B1**: fastest valid, widest push |
| 3 | 2.55 s, 245 Hz | 2.47 s, 247 Hz | 2.42 s, 207 Hz | **B3**: drops to a talking-to-a-friend register |
| 4 | 2.09 s, 163 Hz | 2.04 s, 172 Hz | 2.34 s, 173 Hz | **B2**: fastest, flat |
(active = loud frames; medians are f0.) Whisper heard every word of every pick. Picks: inner pauses over 0.22 s cut to 0.22 s
(scratch `tight.py`, 15 ms crossfades): line 1 lost 0.08 s, line 2 0.12 s; lines 3 and 4 had none. No tempo change.

### Mummy (9 requests: `req/mummy-M1..M5`, `N1..N4`)
v7 recipe exactly: mood plain, tag [trying to call someone, words come out broken, short syllables], no "louder", no [inhales],
no "low voice". Cut into tries with v7's `group.py` (gaps of 0.4 s), shaped with `shape.py` (final syllable capped 0.42 s, inner
gaps 0.22 s, 40 ms fade out).
- **Round 1 (M1 to M5), bai written with the Hindi ai sign:** Kahani reads it as a flat "beh" (standard Hindi ai), so no try had an
  audible "bai": Whisper hi "ba ba ba", "be be be?", en "B... B...". 14 tries, 206 to 293 Hz.
- **Round 2 (N1 to N4), spellings that force the glide:** N1 "ba-i" (with a hyphen) gave Whisper "bAI bAI" in Hindi mode and "bye"
  in English; N2 "bai" joined, N3 short-a-i, N4 Latin letters "bai" mostly fell back to "ba ba".
- **Pick: N1 try d, `mummy-be-bai-N1d.wav`**, PSOLA-softened above 290 Hz to 35% (v7's `clamp.py`, no shift): 2.02 s, median 229 Hz,
  p10-p90 198-294, p98 357, fry 0.00, HNR 17.4, four tries at 0.04, 0.38, 0.94, 1.62 s, ends on a rise (like the approved v7 W62c
  "Be.. be.. eh?"). Whisper hi "ba ba ba ba bAI bAI?", en "B-bye-bye?". Raw try before softening: p98 479 Hz (a squeak).
- Runner-up: N1b lowered 1.5 st (`N1b-low.wav`): 1.75 s, three tries "be.. bai.. bai", 236 Hz, p98 271, Whisper "be.Da bAi bAi".
- Rejected: N3d (fry 0.36, moan risk), M4c (falling end, -7 st), M2c and M3b (293 and 268 Hz), N4a and M1b (8 to 9 tries, too long).

## New foley (all CC0, licence read on each Freesound page; Freesound HQ previews; AST = MIT AST AudioSet on the stem)
| stem | source | edits | AST |
|---|---|---|---|
| `fx-plate-scrape` | "steel plate dragging on wooden floor B", MeanRaccoon, https://freesound.org/s/844755/ | 1.00 to 1.55 s, HP 250, LP 5 kHz | Zipper 0.15, Bang 0.11, Scrape 0.10 |
| `fx-plate-clatter` | "potlid_clatter", noisymichael, https://freesound.org/s/737401/ | 5.70 to 6.65 s (strike, two bounces, ring), HP 90; tail faded 10.62 to 10.84 in the mix | Breaking 0.23, Chink 0.07, Cutlery 0.05, Glass 0.05 |
| `fx-tray-thud` | Kenney Impact Sounds `impactPlank_medium_002`, https://kenney.nl/assets/impact-sounds | -3 st, LP 1.2 kHz | Door 0.24, Knock 0.13 (a dull knock) |
| `fx-button-palm` | "plastic case pickup handling handle rattle", kyles, https://freesound.org/s/454115/ | 8.78 to 9.08 s, HP 250, LP 5 kHz | weak (Sound effect 0.13, Chopping 0.05) |
| `fx-door-creak` | "Squeaky Wooden Door Open Close", CapsLok, https://freesound.org/s/181259/ | 8.48 to 9.43 s (creak only, no close) | Creak 0.59 |
| `fx-pat-1/2/3` | "misc fabric pats", hemogobblin, https://freesound.org/s/660851/ | 6.32, 7.32, 5.33 s; LP 3 / 3 / 2.6 kHz | pat 1 Knock 0.21 (others too short to score) |
Beds reused from v1 (`media/sfx/hook/SOURCES.md`): street 404900 (seventhsamurai), main road 439218 (bkowshik), crows 249567
(Calcuttan), scooter 450702 (kyles), fan air 455671 (kyles), fan rattle 651321 (omardesigner); all CC0. Street, fan and rattle
re-cut longer from the same sources (`*-long.wav`, 19.6 to 22 s) because this hook is 20 s and nothing is looped.
Tried and dropped: scrape 389425 (its quiet scrape reads Gasp 0.15, too close to a breath); clatter candidates 580564 (reads
Music/Timpani), 418460 (contact mic, Clang 0.17), 784156 (Ding 0.44, a single ring), 757910 (Coin dropping 0.82), 272244 (long
church-bell ring); pats 720071 and 802602 (Finger snapping); door 399924 (Knock/Slam). No earbud tap (optional, it would crowd
the beat after the clatter). No hall sound at the exit: the creak alone.

## Independent check (Codex, read-only, given the measures; it cannot listen): 6/10
What it flagged and what I did:
1. **Length 20.1 s vs the 12 to 15 s asked.** Not changed. The dialogue alone is 13.4 s of speech, so 15 s needs script cuts
   (Codex suggests dropping "Kya be-be, kya bol rahi ho?" and shortening lines 3 and 4). The script is locked and cuts are Sourabh's call.
2. **Mummy's p90 294 / p98 357 Hz above the 190 to 240 target, rising end may read as a question or "bye".** Not changed: the
   median is 229 Hz and the approved v7 pick also ends rising. Ear check.
3. **Foley identity (clatter reads Breaking, scrape Zipper).** Not changed (no better CC0 match found); ear check.
4. **Clatter tail into line 3.** Fixed: tails faded out by 10.84 (before: ring 22 dB under his first syllable).
5. **Final hold shorter than 2 s after the last pat tail.** Fixed: pats moved earlier (16.70 / 17.12 / 17.55), about 1.95 s of room before the fade.
6. **Pat 2 label and tail.** Fixed: relabelled "between her bai tries", tail out by 5.17 (her next try starts 5.21).
7. **Beta's escalation unproven by numbers; "kuch" k weak.** Ear check (see Measures).
Measures above are v3d, after the fixes.

## Doubts (listen for these first)
- **Length:** 20.1 s, about 5 s over the 12 to 15 s target. Only script cuts can fix it.
- **Mummy's bai:** clear in the dry pick, unstable in Whisper once mixed. If it does not read as "bai" in the mix, lift her 1 to 2 dB or use N1b-low.
- **Moan or call:** cannot be measured. N1d is voiced and rough-free (fry 0, HNR 17), but the rising end may sound like "bye?".
- **The clatter** is a pot lid, not a thali: Breaking 0.23 on AST. Alternate built, not in the mix: `media/sfx/hook-v3/fx-plate-clatter-strike.wav` (first strike plus ring, 0.30 s), AST Breaking 0.03, Hammer 0.11, Dishes, pots and pans 0.04. On listen.html under the stems; swapping it in is one cue line.
- **Line 2 vs line 1 escalation:** pitch is the same (252 vs 255 Hz); line 2 is 0.9 dB louder in the mix and pushed wider. Lines come from three takes; listen for a voice jump between lines.
- **Line 1 starts outside:** its first 0.4 s is band-limited (through the glass) with the street 12 dB under; the phone and Whisper still get every word.
- The fan air reads Vehicle on AST (v1 doubt, still open).

## Independent sound review and mix v3b (2026-11-03)

Reviewer did not build v3d and has not listened (no one has): all calls are from measures, Whisper and AST. Name clash: this
**v3b** is the reviewer's version (`cues-v3b.json`, `hook-audio-v3b.wav`), not the builder's earlier in-place v3b revision.
`hook-audio-v3-final.wav` (v3d) is untouched (md5 still d38b32b2692ef9680be441917e093b72). `mix_v3.py` now names every output by
the cue version (v3d keeps its old names; v3b writes `hook-audio-v3b.wav`, `hook-audio-v3b-events.json`, `stems-v3b/`,
`qa-v3b.json`, `check-phone-v3b.wav`, `check-mono-v3b.wav`) and takes an optional per-voice `eq` ffmpeg chain.
Rebuild: `.venv-voice/bin/python projects/everyday-ai-totli-zabaan-hi/hook-test/audio-v3/mix_v3.py projects/everyday-ai-totli-zabaan-hi/hook-test/audio-v3/cues-v3b.json`.
Analysis scripts (scratch, librosa pyin in `.venv-parler`): per-take, per-phrase, join timbre, band SNR, phone drop.

### Emotion (measures only; Sourabh's ear is the gate)
| take cut | f0 med | p10-p90 | centroid | tilt 1-4k vs 0.1-1k | onsets/s |
|---|---|---|---|---|---|
| B1-L1 / B2-L1 / **B3-L1** | 297 / 298 / **264** | 263-335 / 260-333 / 208-320 | 1247 / 1240 / **1079** | -0.4 / +0.5 / **-1.1** | 4.7 / 5.1 / **4.5** |
| **B1-L2** / B2-L2 / B3-L2 | **302** / 304 / 274 | 132-483 / 131-369 / 141-339 | **1244** / 1175 / 1039 | **0.0** / 0.0 / -1.2 | **5.7** / 5.9 / 4.7 |
| B1-L3 / B2-L3 / **B3-L3** | 256 / 265 / **212** | | 1177 / 1161 / **1100** | | 5.4 / 4.8 / **6.0** |
| B1-L4 / **B2-L4** / B3-L4 | 166 / **179** / 178 | | 820 / **776** / 791 | -2.9 / **-3.6** / -3.6 | 6.9 / **6.6** / 6.2 |
| Mummy N1d pick | 233 | 200-282 | 388 | -11.3 | 4.8 |
- **Line 2 is more annoyed than line 1 (Pass).** Per phrase: line 1 "Khana kyun..." 285 Hz tilt -0.9, "Dawai bhi..." 264 Hz tilt -1.4;
  line 2 "Ab kya chahiye aapko?" 240 Hz but 1.3 dB louder (a flat exasperated opener), "Kya be-be, kya bol rahi ho?" 312 Hz p90 357
  tilt +0.3, "Kuch samajh nahi aa raha!" 295 Hz tilt -0.1; rate 5.4 vs 4.5 onsets/s. The builder's doubt came from a whole-line
  median that the low opener drags down. B1-L2 is the strongest valid line 2 (B2-L2 loses "nahi", B3-L2 is darker and slower).
  Line 1 B3 is the least pushed of the three line-1 takes, which is what makes the step to line 2 audible; B1/B2-L1 would flatten it.
- Line 3 B3: lowest, quickest register (venting to the friend). Line 4 B2: flat, low, fast (dismissive). Mummy: fry 0, HNR 17.4 (not a
  moan), four broken tries; risk = the rising last "bai" reading as "bye?" (performance, not mix).
- Grades: b1 Pass, b2 Pass, b3 Pass, b4 Pass, Mummy Pass with the "bye?" risk. **No regeneration** (0 credits): no pick is beaten by
  another take on the measures that track the brief, and a new take judged without an ear would be a coin flip, not a fix.

### Voice jump between takes
MFCC (c1-c12) distance, last 0.8 s of one line to first 0.8 s of the next. Same-take joins (natural): 21.8 to 44.6. Mix joins:
B3-L1 to B1-L2 32.3, B1-L2 to B3-L3 31.8, B3-L3 to B2-L4 41.5: inside the same-take range. No smoothing (the L1 to L2 brightness
step is the escalation). Ear check.

### Fixes in v3b (no timing, no pause and no script change)
1. **Clatter:** v3d's `fx-plate-clatter.wav` has a second hit at +0.34 s as loud as the strike (-17.7 vs -16.4 dB RMS), then a third at
   +0.60: a dropped lid bouncing. AST on the mix window 10.0 to 10.9 s: v3d Breaking 0.34, Glass 0.06; v3b (strike only,
   `fx-plate-clatter-strike.wav`, same thud) Clang 0.07, Breaking 0.04, Hammer 0.03. Strike momentary A+1.6 (cap -3 dBFS on its
   stem), phone A-1.2 (same as v3d). Room tail of strike and thud faded 10.60 to 10.80, pre-hit dip back by 10.60. Strike plus thud fall 30 dB in 0.21 s
   (v3d: 0.50 s, the bounces); in the final mix window AST reads Hammer 0.05, Breaking 0.05, Clang 0.04 (nothing dominant: a short
   event). Whether it is a bang or a tap is an ear call; the v3d clatter stays on the page.
2. **Mummy:** band SNR over the beds under her bai tries is 24 to 30 dB in every band (100 Hz to 8 kHz), so the beds did not mask her.
   The loss is the phone: her tilt is -11 dB, so the phone chain cut her 4.3 dB vs Beta 0.3 to 0.8 (file level). v3b: `treble=g=4:f=1200`
   and A-3 to A-2. Phone loudness: Mummy -22.5 to -20.7 LUFS vs line 2 -16.1 to -15.6 (gap 6.4 to 5.1 LU); phone over rest +25.3 to
   +27.3 dB. After the shelf she stays dark: centroid 388 to 487 Hz, tilt -11.3 to -8.4 dB, last try 2-4 kHz +4.1 dB (the shelf,
   no squeak regained). Whisper hi on the mix window 3.5 to 5.7: v3d "ba" loop, v3b "ba ba ba ba bAI bAI?" (en still "B...B..." both; unstable).
3. **"Kuch" k:** in B1-L2 the k burst is about -63 dBFS against a -18 dB vowel (40 dB under; line 4's own "kuch" is 25 dB under), which
   puts it below the room bed. New pick `media/voice/hook-v3/picks/beta-2-ab-kya-B1-k.wav` (copy in `picks/`): line 4's burst
   (0.022 to 0.039 s of B2-L4, 3/4 ms fades, -2 dB) added at 3.222 s, just before the voicing. Whisper: mix, mono and phone now all
   "kuCha samajha nahIM A rahA" (v3d "ucha"); the pick alone 0.95 to 1.00.
4. **Line 2 level:** A+0.5 to A+1.0 (1.4 dB over line 1 in the mix).

### Checked and left as is
- **Pauses (Sourabh: keep every pause the emotion needs):** b1 to Mummy 0.74 s (scrape and pat inside), Mummy to b2 0.31 (he cuts her
  off), b2 to the hit 0.16, hit to b3 0.73 (hand to earbud), b3 to b4 0.39, end hold about 2.2 s after the last pat. No dead air, no
  overlap. Length stays 20.1 s.
- **Street to room:** outside above 2 kHz falls smoothly from -45 to -80 dB over 0.9 to 1.5 s, outside bus -30 to -48 dB, the voice
  rises coherently through the crossfade (no comb dip seen in 50 ms RMS). Open street A-15.9 before the glass, specifics gone by 2.2.
- **Background:** under Beta A-30 to -31 (b1 A-21.8, the street part), under Mummy A-27.5, gaps A-28, hold A-26.7: inside the 25 to 35 rule.
- **Loudness v3b:** -14.6 LUFS (AAC -14.6), LRA 5.4, short-term max -13.0, true peak -2.4 dBTP (AAC -2.3); pre-limiter +2.6 dB over the
  ceiling (rule 3), worst gain reduction 2.4 dB at 6.22 s ("Ab kya", from the line 2 lift; at the limit of comfort, not over).
- **Mono:** mix -0.06 dB, outside -0.39, foley -0.18, correlation 0.97. **Phone, voice over rest:** b1 +27.3, m1 +27.3, b2 +36.0, b3 +34.0, b4 +32.1.
- **Whisper v3b** (dry | mix | mono | phone): every Beta word in all four ("roz" heard "rosa" in mix/mono, as in v3d; the z, not a mix issue).

### Left for Sourabh's ear
Mummy's last "bai" at 5.21 s (bai or "bye?"); the line 1 to line 2 brightness step (angrier, or a different voice?); the plate at 10.16
(hard enough, or too short?); the grafted k at about 9.1 s (natural, no click?); each Beta line careless and not a scold.

## Mix v3c (2026-11-03): Sourabh's three notes on v3b

`cues-v3c.json`, `hook-audio-v3c.wav` (23.6 s), `stems-v3c/`, `qa-v3c.json`, `check-phone-v3c.wav`, `check-mono-v3c.wav`. v3b and v3d untouched.
Rebuild: `.venv-voice/bin/python projects/everyday-ai-totli-zabaan-hi/hook-test/audio-v3/mix_v3.py projects/everyday-ai-totli-zabaan-hi/hook-test/audio-v3/cues-v3c.json`.

### 1. Mummy on the approved W62c
- "Be.. be.." = `media/voice/hook/variations-v7/01-W62c.wav` 0.00 to 0.56 s, unchanged except that its own silence between
  the two "be" is widened by 0.12 s (to 0.34 s). W62c's "eh?" (0.70 to 1.5 s) is not used.
- "bai.. bai..": 3 new requests, the v7 recipe tag exactly ([trying to call someone, words come out broken, short syllables], mood plain)
  with the "ba-i" spelling: `media/voice/hook-v3/req/mummy-P1..P3.txt` (P1 opens with W6's own "be... e-aa?" to put the voice in W62c's
  state). Raw `takes/P1-1..P3-1.mp3`, tries `cuts/praw/` (v7 `group.py`). **Credits: 7,673 to 7,887, 214 used.**
- Pick **P2d** (P2's last try, "be... ba-i... ba-i..."): two clean bai, Whisper hi "bAi, bAi", en "Bye, bye."; f0 207 to 290 and 208 to 363
  Hz (W62c's "eh?" tops at 367; no PSOLA needed). Others: P1b and P2b and P3a/b rise to 450 to 590 Hz (squeak), P1a "bahuta eyA" (word-like).
  Its "b" murmur sits at MFCC distance 45 to 48 from W62c's "be" (W62c's two "be" are 32.5 apart; N1d's 44 to 57; P3b's first b 33,
  but its second bai squeaks). Vowel brightness can't be compared with W62c directly (W62c has only "e" vowels).
- Built by `media/voice/hook-v3/build_mummy_v3c.py 0.12 0.50 0.60 1.0 <out>`: be, be, 0.50 s, bai (P2d 0.04 to 0.70, +1 dB), 0.60 s,
  bai (P2d 0.96 to 1.59). Every join is in silence (both floors about -58 dB, under the room bed in the mix). 3.07 s (N1d was 2.02).
  Pick `media/voice/hook-v3/picks/mummy-W62c-be-P2d-bai.wav` (copy in `picks/`). In the mix: shelf softened to +2 dB above 1.2 kHz, A-2.
- Whisper on the mix window 5.0 to 7.2 s: hi "bAi, bAi?" in mix and mono, "bAi? bAi?" on the phone; en "Bye. Bye." The "Be.. be.." part
  reads "aba aba" / "Mm-mm" (as soft as in W62c). Over the whole line Whisper hi still loops "ba ba ba" (its non-word failure).

### 2. Pace (no Beta line sped up, no line cut)
b1 0.50 to 2.88 | scrape 3.10, pat 3.55 | Mummy 4.00 to 7.00 (bai at 5.18 and 6.44, pat 2 at 6.05 between them) | b2 7.85 to 11.97 |
hit 12.13 | b3 14.40 to 17.08 | button 17.27 | b4 17.46 to 19.76 | door 19.81 | pats 20.21, 20.63, 21.06 | end fade 23.25 to 23.6.
Gaps: after line 1 1.12 s (was 0.74), Mummy's tries 0.34 / 0.58 / 0.68 s (were 0.2), after her 0.85 s (was 0.31).

### 3. The hit lands
- `media/sfx/hook-v3/fx-plate-ring.wav` (added to `make_stems.sh`): 737401's FIRST hit (0.02 to 1.20 s), one strike, then its own ring with
  rim wobble 12 dB under the strike, two small settle taps (18 dB under) at about 1.0 and 1.2 s, fade from 0.93 s. Not the 5.70 s bounce
  cluster of v3d. AST alone is unreliable here (Breaking 0.23 to 0.25 for any cut of this source, Music 0.08 on another cut); in the mix
  window 11.95 to 13.4 s it reads Breaking 0.11, Glass 0.04, Chink 0.04 (v3d 0.34). Level A+1 momentary (A+2 put the limiter at
  2.8 dB GR on the hit), stem peak -3 dBFS, phone A-1.5; thud unchanged.
- Hold: the room dips 5 dB at 11.97 to 12.09 and stays down through the ring and the hold; it returns only under line 3 (14.30 to 15.20),
  so nothing swells before he speaks. Mix 13.2 to 14.3 s: -45 to -53 dBFS (A-31 integrated over 13.1 to 14.25). So hit to line 2.27 s:
  about 1.0 s ring and settle, then about 1.2 s near-silence.

### Beds for 23.6 s
`amb-street-base-long2.wav` and `fan-air-long2.wav` (26 s, same sources and cuts as `-long`, never looped); the fan rattle source is only
19.6 s, so it now enters at 3.4 s (it is A-40, barely there) and lasts into the hold. Wash and fan hold-lift moved +3.5 s.
`mix_v3.py`: the final-hold QA window follows the end fade (v3c+), plus an optional `hold_after_hit` QA window.

### Measures v3c
-14.7 LUFS (AAC -14.7), LRA 7.8, short-term max -13.0, true peak -2.4 dBTP (AAC -2.3); pre-limiter +2.6 dB over the ceiling, worst GR 2.5 dB
at 8.19 s ("Ab kya"). Mono -0.05 dB, correlation 0.98. Phone voice over rest: b1 +27.3, m1 +28.0, b2 +35.9, b3 +33.6, b4 +31.0.
Background under Beta A-29.8 to -30.7, final hold A-26.5. Whisper: every Beta word in dry, mix, mono and phone, "kuCha" included. In
`qa-v3c.json`, b3's window (14.25 to 17.3) gives "A rahAoM" for "aa raha hoon" in mix and mono; windows 14.2 or 14.3 to 17.2/17.4 give
"hA.N bhAI A rahA hU.N" everywhere (a window-edge effect, the line is unchanged from v3b).

## Mix v3d (2026-11-03): Beta less frustrated

Sourabh on v3c: "make the son a little less frustrated" (careless, distracted, mildly irritated; only line 2 a little impatient).
`cues-v3d.json`, `hook-audio-v3d.wav` (23.84 s), `hook-audio-v3d-events.json`, `stems-v3d/`, `qa-v3d.json`, `check-phone-v3d.wav`, `check-mono-v3d.wav`.
**Name clash:** the builder's first mix (`cues.json`, `hook-audio-v3-final.wav`) is also called v3d inside its notes. `mix_v3.py` now keys
its legacy names on the cue FILE (`cues.json`), not the version string, so this v3d writes its own files; the builder's mix is untouched
(md5 still d38b32b2692ef9680be441917e093b72). Rebuild:
`.venv-voice/bin/python projects/everyday-ai-totli-zabaan-hi/hook-test/audio-v3/mix_v3.py projects/everyday-ai-totli-zabaan-hi/hook-test/audio-v3/cues-v3d.json`.

### Takes (`media/voice/hook-v3/takes-v3d/`, requests `req/beta-C1..C3.txt`)
Three requests, Chinku, eleven_v4, stability 0.0, narrator guard line. **Credits: 7,887 to 8,346, 459 used.** No annoyed, angry or loud tags.
C1: distracted [eyes on his phone, a bit quick] / impatient [a little impatient, quickly] / casually [into his earbud, to a friend, a little
weary] / deadpan [offhand, already walking away]. C2: casually [half-listening, scrolling his phone] / impatient [mildly impatient, quickly] /
casually [sighs] [to a friend on the phone, careless] / plain [flat, offhand]. C3: plain [mildly irritated, distracted, normal voice] /
plain [impatient, quickly] / casually [casually, venting to a friend] / plain [flat, offhand, leaving].
Cuts `C*-L*.wav` (Whisper word starts snapped to the quietest frame; `cut_measure.py`, needs `words.json`), measures `measures.json`.
`tight.py`: inner pauses over 0.22 s cut to 0.22 s with 15 ms crossfades, no tempo change.

| line | v3c pick (raw) | C1 | C2 | C3 (pick) |
|---|---|---|---|---|
| 1 | 2.48 s, 268 Hz, tilt -1.1, -19.4 LUFS | 2.38 s, 234 Hz, -4.3, -20.6; Whisper "rahe" | 2.61 s, 223, -4.2, -20.6 | **2.58 s (2.43 tight), 220 Hz, -4.0, -19.9** |
| 2 | 4.24 s, 288 Hz, -0.1, -19.8 | 4.06 s, 241, -2.8, -21.5 | 4.24 s, 236, -2.3, -22.1 | **4.47 s (4.12 tight), 207 Hz p90 324, -3.4, -21.7** |
| 3 | 2.67 s, 212 Hz, -0.4, -19.1 | 3.00 s, 166, -0.9, -20.3 (runs into the button) | 3.82 s, 199 (the sigh) | **2.76 s (2.71), 181 Hz, -0.7, -19.8** |
| 4 | 2.30 s, 187 Hz, -3.6, -20.8 | 2.57 s, 148, -4.0, -20.5 | 2.86 s, 153, -3.4, -21.5 | **2.54 s, 151 Hz, -3.1, -21.5** |
(tilt = 1-4 kHz vs 0.1-1 kHz, dB; pyin f0 median.) Pick: all four from **C3**, one request, so no voice jump between lines. It is the
only take whose lines 2 and 3 fit their slots (line 2 before the hit at 12.13, line 3 before the button at 17.27) and whose line 1 Whisper
hears as "rahi". Against v3c: pitch 2.7 to 5.7 st lower, 2.9 dB (line 1) and 3.3 dB (line 2) darker, raw 0.5 to 1.9 dB quieter. Line 2 keeps
an edge over line 1 (p90 324 vs 286 Hz, centroid 1144 vs 960 Hz, tilt -3.4 vs -4.0). Its "kuch" is its own (no graft): Whisper "kuCha" everywhere.
Picks: `media/voice/hook-v3/picks/beta-{1-khana,2-ab-kya,3-haan-bhai,4-button}-C3.wav` (copies in `picks/`).

### Cue changes from v3c (everything else identical)
- Voices: C3 picks; b2 level A+1.0 to A+0.0 (no push); b3 A-1.0 to -0.5, b4 A-1.5 to -1.0 and A -13.6 to -13.4 (global +0.2 dB) to
  keep the mix inside -14 to -15 LUFS after the softer line 2 (first pass measured -15.1).
- Onsets kept: b1 0.50, b2 7.86, b3 14.41, b4 17.46 (as v3c within 10 ms). Ends: b1 2.93 (v3c 2.88), b2 11.98 (11.97), b3 17.12 (17.08).
  **Moved:** line 4 ends 20.00 (v3c 19.76), past the door at 19.81, so the door, the three pats, the fan hold lift, the late wash and the
  end fade moved +0.24 s (door 20.05, pats 20.45 / 20.87 / 21.30, fade 23.49 to 23.84). The hand-beat window 17.1 to 18.3 and the button
  at 17.27 are unchanged.
- The plate is put down carelessly: clatter A+1.0 to A-2.5 and thud A-8 to A-11.5 (same ring and strike, 3.5 dB lower); it no longer
  reaches the -3 dBFS stem cap (peak -4.5). Phone A-5.0 (v3c A-1.5). Still the loudest non-voice event.

### Measures v3d
-14.8 LUFS (AAC -14.8; ffmpeg loudnorm reads -14.9), LRA 5.8, short-term max -14.0, true peak -2.4 dBTP (AAC -2.3); pre-limiter +3.0 dB
over the ceiling (at the rule), worst GR 2.9 dB at 8.13 s ("Ab kya", the take's opener). Mono -0.05 dB, correlation 0.98. Phone voice over
rest: b1 +26.6, m1 +28.0, b2 +34.0, b3 +34.0, b4 +30.5. Hold after the hit A-32.3, final hold A-26.5. Whisper: every Beta word in dry,
mix, mono and phone ("be-be" is never transcribed, as in v3c; line 4 phone "yaha" for "ye"). Mummy window 5.0 to 7.2: hi "bAi, bAi?", en "Bye. Bye." (as v3c).
Grades (measures only): b1 Pass, b2 Pass (risk: now too mild?), b3 Pass, b4 Pass, Mummy Pass with the "bye?" risk.
- "be-be" (Whisper never writes it): checked by syllable peaks in the C3 line 2 pick: after "kya" (1.45 s) two nuclei at 1.74 and 1.86 s
  (-17 and -23 dB, 0.12 s apart), then silence before "bol" (2.20). v3c's B1 shows the same two-peak shape (1.94/1.97, 2.09). Quick and
  the second "be" is 6 dB weaker: ear check.
- Mix level: the softening is in the voice, not the fader. In the mix b1 sits 0.2 dB, b3 and b4 0.7 dB above v3c and b2 0.8 dB below
  (A +0.2 plus the b3/b4 lifts to hold -14 to -15 LUFS). Line 4's 0.24 s inner pause was kept (tight.py run at 0.30 on it).

## Mix v3e (2026-11-03): Beta between v3c and v3d

Sourabh: "more annoyed than v3d, less than v3c"; line 2 keeps the most edge; careless, never a scold or a shout.
`cues-v3e.json` (from `cues-v3d.json`), `hook-audio-v3e.wav` (23.84 s), `hook-audio-v3e-events.json`, `stems-v3e/`, `qa-v3e.json`,
`check-phone-v3e.wav`, `check-mono-v3e.wav`. Rebuild: `.venv-voice/bin/python projects/everyday-ai-totli-zabaan-hi/hook-test/audio-v3/mix_v3.py projects/everyday-ai-totli-zabaan-hi/hook-test/audio-v3/cues-v3e.json`.

### Takes (`media/voice/hook-v3/takes-v3e/`, requests `req/beta-D1..D3.txt`)
**Credits: 8,346 to 8,832, 486 used.** D1: annoyed [distracted, eyes on his phone, quickly] / impatient [a bit fed up, quickly] / casually
[into his earbud, venting to a friend, quickly] / deadpan [flat, offhand, already walking away]. D2: plain [irritated but casual, not looking up
from his phone, quickly] / frustrated [impatient, a bit fed up, talking fast] / casually [quick, to a friend on the phone, venting] / plain
[dismissive, flat, quickly]. D3: casually [annoyed, half-listening, quickly] / annoyed [impatient, a bit fed up, quickly] / casually [quickly,
venting to a friend] / plain [flat, offhand, leaving]. Cut and measured with `cut_measure.py . takes-v3e` (now takes the folder).

| line | v3c | v3d | D1 (pick) | D2 | D3 |
|---|---|---|---|---|---|
| 1 | 268 Hz, tilt -1.1 | 220, -4.0 | **2.39 s, 229 Hz, -2.7** | 2.29 s, 234, -1.8 | 2.43 s, 234, -2.1; Whisper "rahe" |
| 2 | 288, -0.1 | 207, -3.4 | **4.00 s, 237 Hz p90 298, -2.5** | 4.90 s (4.74 tight), 225, -1.7: too long | 4.32 s, 231, -2.8 |
| 3 | 212, -0.4 | 181, -0.7 | **2.54 s, 214 Hz, -1.6** | 2.46 s, 221, +0.2 | 2.68 s, 205, -0.6; Whisper "rahAUM" |
| 4 | 187, -3.6 | 151, -3.1 | **2.56 s, 170 Hz, -4.2** | 2.38 s, 168, -3.5 | 2.51 s, 163, -3.4 |
Pick: all four from **D1**: every word right in Whisper ("bebe" included), every line fits its slot untightened. Vs v3c: line 1 2.7 st
lower and 1.6 dB darker (target 1.5 to 3 st, 1.5 dB); line 2 3.4 st and 2.4 dB (nearer v3d than asked; D2's line 2 is closer to the middle but
0.6 s too long for the slot before the plate); line 3 same pitch, 1.2 dB darker; line 4 1.6 st. Line 2 is D1's highest line (237 Hz, p90 298 vs
line 1 229/280, centroid 1145 vs 1067). Picks `media/voice/hook-v3/picks/beta-*-D1.wav` (pauses over 0.22 s cut to 0.22 s; copies in `picks/`).

### Cue changes from v3d
D1 picks; b2 A+0.5 (halfway between v3c +1.0 and v3d 0.0); clatter A-0.75 and thud A-9.75 (halfway between v3c and v3d). Onsets b1 0.50,
b2 7.85, b3 14.40, b4 17.46; ends 2.79 / 11.82 / 16.92 / 19.96; tail (door 20.05, pats, fade) as in v3d. No onset moved.

### Measures v3e
-14.8 LUFS (AAC -14.8, loudnorm -14.8), LRA 7.4, short-term max -13.5, true peak -2.4 dBTP (AAC -2.2); pre-limiter +2.8 dB over the ceiling,
worst GR 2.5 dB at 9.37 s. Clatter stem capped at -3.0 dBFS (raw -2.8), phone A-3.3. Mono -0.03 dB, correlation 0.97. Phone voice over rest:
b1 +26.8, m1 +28.0, b2 +34.5, b3 +33.9, b4 +31.4. Whisper: every Beta word in dry, mix, mono and phone; "roz ka" reads "rosakA" in mix and
mono (the z, as in v3b). Mummy window 5.0 to 7.2: "bAi, bAi?" mix, "bAi? bAi?" phone.
Grades: b1 Pass, b2 Pass (check by ear: a small step over line 1), b3 Pass, b4 Pass, Mummy Pass with the "bye?" risk.

## Mix v3f (2026-11-03): v3e plus the pill box knocked to the floor (final candidate)

Sourabh picked v3e's Beta. Story change: no plate. At 12.13 Mummy's trembling hand knocks her weekly PILL ORGANIZER (a long plastic
7-day box with flip lids, on the over-bed tray) off the tray edge; it hits the tiled floor, lids snap open, tablets scatter. No metal, glass or water.
`cues-v3f.json` (from `cues-v3e.json`), `hook-audio-v3f.wav` (23.84 s), `hook-audio-v3f-events.json`, `stems-v3f/`, `qa-v3f.json`,
`check-phone-v3f.wav`, `check-mono-v3f.wav`. Rebuild:
`.venv-voice/bin/python projects/everyday-ai-totli-zabaan-hi/hook-test/audio-v3/mix_v3.py projects/everyday-ai-totli-zabaan-hi/hook-test/audio-v3/cues-v3f.json`.
Voices, onsets, Mummy, every other sound and the hand-beat window are v3e's. Removed: clatter (fx-plate-ring) and tray thud at 12.13.
History: v3f was first built as a steel glass tipping over on the tray with water (stems `fx-glass-*`, `fx-water-*`, sources `src-v3f/`),
then a glass-on-the-floor version was asked for and put on hold before it was built; both were replaced by the pill box before anyone listened.
A plastic medicine BOTTLE option was also cut (`opt-pills-*.wav`, preview `opt-pills-preview.wav`), not mixed.

### The layers (stems in `media/sfx/hook-v3/make_stems.sh`, section "v3f FINAL story"; sources `media/sfx/hook-v3/src-pills/`, Freesound HQ previews)
| t | stem | source (all CC0, licence read on each page) | level |
|---|---|---|---|
| 11.88 | `fx-reach-rustle` her trembling reach | "Bed sheets and blanket rustling, body turning over, fabric friction", adina.trx, https://freesound.org/s/856380/ | A-30 |
| 12.13 | `fx-pillbox-knock` her hand on the plastic | "hollow plastic box, dropped (2)", Lemato, https://freesound.org/s/697091/ (first hit, 0.12 s, LP 3.5 kHz; AST Knock 0.38 on the source) | A-14 |
| 12.41 | `fx-pillbox-clack` THE HIT: box on the tile, hollow clack and two small bounces | "hollow plastic box, dropped", Lemato, https://freesound.org/s/697092/ (+5 dB at 2.5 kHz) | A-1.5, stem cap -3 dBFS (raw +1.3) |
| 12.42 | `fx-pillbox-lids` flip lids snapping open | three snaps (106.39, 301.94, 336.83 s) from "Weekly Pill Organizer Sounds", Nado, https://freesound.org/s/844671/ (AST Finger snapping 0.25 to 0.47), at 0 / 35 / 80 ms | A-9 |
| 12.44 | `fx-pills-skitter` tablets scattering over the tiles | "Pills hit floor_adams.wav", adafdf, https://freesound.org/s/523697/ (0.35 to 1.6 s) | A-9 |
| 12.47 | `fx-pills-spill` more tablets rattling out, settling | "small bottle of pills drops and spills - 2", FOSSarts, https://freesound.org/s/762395/ (spill part, 0.40 to 1.60 s) | A-13 |
Knock to clack 0.28 s. Clack tail out by 13.3; pills fade from 13.4, gone by 13.85 (into the hold, as asked). The clack is very short, so its
stem cap takes about 4 dB off the peak; its level is A-1.5 rather than the plate's A-0.75 to keep that cap moderate.
Also tried: 708647 (Khensi plastic bottle falling: Wood block / Percussion), 321294 (plastic boxes fall: reads Water / Rain), 623854 (tube lid
pop: Plop), 454107, 137413 and 594005 (pills; Crack / Crunch, kept as spares).

### Measures v3f
-14.7 LUFS (AAC -14.7, loudnorm -14.8), LRA 7.4, short-term max -13.5, true peak -2.4 dBTP (AAC -2.2); pre-limiter +2.8 dB over the ceiling,
worst GR 2.5 dB at 9.37 s (line 2, as v3e). Mono -0.03 dB, correlation 0.97. Phone, voices over rest: b1 +26.8, m1 +28.0, b2 +34.5,
b3 +33.9, b4 +31.4. The hit window (12.0 to 13.6) momentary max: mix -14.5 LUFS (v3e plate -14.2); phone sim -20.2 (v3e -17.2): plastic
carries 3 dB less than steel on a phone speaker. (Lifting lids and skitter 2 dB gained only 0.2 dB on the phone and pushed the bus limiter
to 3.1 dB on the hit, so they stayed.) AST on the mix window: Crack 0.15, Crunch 0.05, Crushing 0.05; no Clang, Glass or Water.
Hold: 13.1 to 13.85 -37.8 LUFS (the pills dying away; v3e -44.1), 13.85 to 14.3 -45.3 (same as v3e). Whisper: every Beta word in dry, mix,
mono and phone, except line 2's last "A rahA" read "ArA" in the mix and mono with the QA window 7.7 to 12.05 (it ends inside her rustle);
windows 7.7 to 11.9, 7.6 to 12.0 and 9.5 to 11.95 give "A rahA" everywhere (checked on the glass build; the rustle is unchanged).

### Beta's exhale: built, not used
`media/sfx/hook-v3/vx-beta-exhale.wav`: Chinku, one small request `media/voice/hook-v3/req/beta-E1.txt` (take `takes-v3f/E1-1.wav`,
the unvoiced exhale at 2.90 s, 0.75 s; AST Sigh 0.68, Gasp 0.31). **Credits 8,832 to 8,872, 40 used.** Skipped: the stunned hold runs to
0.15 s before line 3, so the exhale (13.58 to 14.33) would cut it to about 0.3 s. Its cue is in `cues-v3f.json` as `beta_exhale_cue_unused`.
