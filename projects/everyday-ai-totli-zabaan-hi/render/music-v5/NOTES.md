# Reel 8 music v5: a pain arc for Scenes 1, 2 and 4 (2026-11-08)

Page: `listen.html` (12 candidates, then the two top picks under Scene 1). Nobody has heard these: every call below is
measured, not listened. Sourabh picks by ear.

## The brief

One continuous score: Scene 1 (36.5 s) slow build of pain, pity for her, anger at him; Scene 2 (about 10 s) more build,
helplessness; Scene 4 (night, dead bell, dry swallow, "Be...ta") the explosion. The pick replaces "In This Moment" in
Scenes 1 and 2 and "Wounded" in Scene 4. All twelve are new: none is in music/v2, v3, v4, lyria, previous or MUSIC-OPTIONS.

## How they were measured

- **Like your 3.2M reel:** CLAP (laion larger_clap_general) on 10 s windows; per window, the mean of the 5 best
  similarities to Sad Trio + Touching Moments Two windows, minus the same against In This Moment + Wounded. References:
  Sad Trio +0.12, Touching Moments Two +0.27, In This Moment -0.23, Wounded -0.17. It measures sound (instrument,
  recording, texture), not feeling: the two acoustic recordings (Chopin, Massenet) score highest.
- **Pain:** CLAP z against 12 neutral prompts for "deeply sad mournful music, sorrow and pain, someone is suffering".
- **Arc:** 3 s loudness curve; "quiet to full" = build section level vs explosion section level.
- **Key:** chroma, Krumhansl profiles. **Vocals / applause:** AST tags, none found in the twelve.
- Clips: `clips/`, cut by `build/music_v5_sections.py` (spec `build/music_v5_sections.json`), cut points snapped to the
  quietest 100 ms within 1.5 s, 1 s fades, each clip at -18 LUFS. Full tracks: `full/`. Sources: `music/v5/tracks/`.
- Page: `build/music_v5_page.py`. Scratch measures (an.json, refsim.json, ast.json) stayed in the session scratchpad.

## Round 1: the twelve (superseded by round 2 below; Pathetique, There Was A Time, Rumination, The Parting are gone)

| # | Track | Arc | Key | Build section | Explosion section | Like 3.2M | Pain | Credit (caption last line) |
|---|---|---|---|---|---|---|---|---|
| 1 | **Tchaikovsky, Pathetique IV, Adagio lamentoso** (Musopen Symphony) TOP PICK | one track, all three | B minor | 0:00 to 0:46 | 4:05 to 4:38 (+16 dB) | -0.02 | 1.01 | Music: Tchaikovsky, Symphony No. 6 "Pathetique", IV. Adagio lamentoso, performed by Musopen Symphony (Musopen, public domain) |
| 2 | There Was A Time (Scott Buckley) | one track | A minor | 0:20 to 1:05 | 4:19 to 4:52 (+8 dB) | -0.04 | 1.42 | Music: "There Was A Time" by Scott Buckley, released under CC-BY 4.0. www.scottbuckley.com.au |
| 3 | Rumination (Kevin MacLeod) | one track (short build) | C major | 0:15 to 1:00 | 1:21 to 1:51 (+12 dB) | 0.00 | 0.96 | Music: "Rumination" by Kevin MacLeod (incompetech.com). Licensed under Creative Commons: By Attribution 4.0 (creativecommons.org/licenses/by/4.0) |
| 4 | The Parting (Kevin MacLeod) | one track | C major | 0:36 to 1:22 | 2:24 to 2:56 (+7 dB) | +0.01 | 1.15 | Music: "The Parting" by Kevin MacLeod (incompetech.com). Licensed under Creative Commons: By Attribution 4.0 (creativecommons.org/licenses/by/4.0) |
| 5 | Immersed (Kevin MacLeod) | one track | unclear (E) | 0:00 to 0:45 | 3:26 to 3:56 (+7 dB) | -0.05 | 1.46 | Music: "Immersed" by Kevin MacLeod (incompetech.com). Licensed under Creative Commons: By Attribution 4.0 (creativecommons.org/licenses/by/4.0) |
| 6 | Massenet, Meditation from Thais (Bomsori Kim, live) | one track | D major | 0:00 to 0:45 | 1:53 to 2:24 (+6 dB) | +0.14 | 1.09 | Music: Massenet, "Meditation" from Thais, Bomsori Kim (violin), Premiere Performances of Hong Kong (Wikimedia Commons), licensed under CC BY 3.0 (creativecommons.org/licenses/by/3.0) |
| 7 | **Laura (Lifeless, Jamendo via Openverse)** SECOND PICK | build, joins Hiraeth | C minor | 0:00 to 0:46 (alt 2:09 to 2:55) | none (flat) | -0.06 | **1.79** | Music: "Laura" by Lifeless (jamendo.com), licensed under CC BY 3.0 (creativecommons.org/licenses/by/3.0) |
| 8 | Hiraeth (Scott Buckley) | explosion for 7 or 9; or alone | C minor | 0:01 to 0:45 | 4:25 to 4:56 | -0.10 | 1.45 | Music: "Hiraeth" by Scott Buckley, released under CC-BY 4.0. www.scottbuckley.com.au |
| 9 | Promising Relationship (Kevin MacLeod) | build, joins Hiraeth | C minor | 0:02 to 0:51 | none | -0.07 | 1.05 | Music: "Promising Relationship" by Kevin MacLeod (incompetech.com). Licensed under Creative Commons: By Attribution 4.0 (creativecommons.org/licenses/by/4.0) |
| 10 | Dark Times (Kevin MacLeod) | build, joins There Was A Time | A minor | 0:01 to 0:49 | none | -0.12 | 1.29 | Music: "Dark Times" by Kevin MacLeod (incompetech.com). Licensed under Creative Commons: By Attribution 4.0 (creativecommons.org/licenses/by/4.0) |
| 11 | Chopin, Nocturne in C-sharp minor, Op. posth. (Musopen) | build only | C# minor | 0:00 to 0:45 | none | **+0.16** | 0.23 | Music: Chopin, Nocturne in C-sharp minor (Op. posth.), recording by Musopen (Wikimedia Commons), licensed under CC BY 3.0 (creativecommons.org/licenses/by/3.0) |
| 12 | Colorless Aura (Kevin MacLeod) | build only | D minor | 0:00 to 0:47 | none | -0.11 | 1.01 | Music: "Colorless Aura" by Kevin MacLeod (incompetech.com). Licensed under Creative Commons: By Attribution 4.0 (creativecommons.org/licenses/by/4.0) |

Why the top two: Pathetique is the only one that does the whole arc inside one piece with a big real change (16 dB, a
real orchestra opening up), and its opening is a lament built on clashing lines that resolve. Laura scores the most pain
of all and sits in C minor with strings, so Hiraeth's cello climax (same key, same family) can take Scene 4 after the
Scene 3 gap. The Chopin is flagged on the page because it sounds most like his 3.2M reel music, though its measured pain is low.

Licence notes: Pathetique is a Musopen recording released to the public domain; Chopin and Massenet are CC BY 3.0 on
Wikimedia Commons; Laura is CC BY 3.0 per Openverse (Jamendo). Well-known classical pieces can still draw a Content ID
claim on the YouTube twin from someone else's recording: keep the Commons pages. Dropped: At Rest, Heart of Nowhere,
What We Don't Say (voices or choir), Trio for Piano Violin and Viola (its piano part is in Long Note Four, used before),
Man Down, Bittersweet, Disquiet, Dissappointment, Falling Together, The Reveal, Mahler Adagietto, When You Are Alone,
Dusty Violin (flat, romantic, or weak on pain), Albinoni Op. 9/2 Adagio (gentle), Nimrod (Barbirolli recording, licence
of the recording not clear), Faure Elegie, Rachmaninoff Vocalise, Dvorak "Songs My Mother Taught Me" (CC BY-SA only).
Openverse (license=by,cc0) returned mostly songs and rock; Laura was the one strong find.

## Scene 1 bed (no music)

`build/s1_bed_j2_nomusic.py` rebuilds `s1s2_j2.py`'s pre-limiter sum from the C17 stems (code copied unchanged) and
takes the music out: bed = nomusic minus the Scene 2 and pat layers, spliced as J2, plus J2's Scene 2 foley and pats.
Null test (rebuilt J2 with music through J2's bus vs `mix-S1S2-J2-final.wav`, 0 to 36.5 s): residual -59 dB RMS,
bit-exact (about -135 dB) everywhere except two short spots under voice peaks, 10.92 to 11.07 s (peak -27.7 dB) and
22.61 to 22.86 s (peak -18.7 dB), where the limiter's gain differs slightly. Outputs:
`audio-s1-test/s1-bed-J2-nomusic.wav` (through J2's bus, 1 s fade at 36.5), `...-prebus.wav` (source for the mixes),
`audio-s1-test/s1-music-J2-prebus.wav` (J2's music alone, the level reference).

## Scene 1 mixes (top two)

`build/s1_music_v5_mix.py <name> <track> <start>`: music silent under the first lines, enters at 16.00 s (0.4 s after
the pill box hits at 15.60) from the section start with a 1.2 s fade in; 11 dB down under his lines (20.6 to 23.15,
25.46 to 27.98; dip 0.3 s before the word), 6 dB down in the 2.3 s gap between them, back up after "Nurse didi aa jayengi"
(29.2) and 2 dB higher into the door and the pats (32.5); 1 s fade to 36.5. Gap level = J2's In This Moment level in
28.5 to 35.0 s plus 2 dB. Then J2's bus, makeup tuned to -15 LUFS.

| Mix | File | Integrated (MP4) | True peak | Voice over music under his lines | Music in the end gap / at entry (vs J2) |
|---|---|---|---|---|---|
| Pathetique (track 0:00.1) | `s1-pathetique.mp4`, `audio-s1-test/s1-music-v5-pathetique.wav` | -14.9 LUFS | -2.3 dBTP | 26.5 / 22.2 LU | -28.2 / -26.1 LUFS (J2 -30.2 / -37.9) |
| Laura (track 0:00.1) | `s1-laura.mp4`, `audio-s1-test/s1-music-v5-laura.wav` | -14.7 LUFS | -2.3 dBTP | 25.0 / 25.7 LU | -28.2 / -30.2 LUFS |

Comparison: `../s1-redo-R1.mp4` (current, In This Moment). It is the approved J2 at -13.5 LUFS, about 1.5 dB louder
than the v5 mixes, which are at the asked -15: judge the music, not the volume. The entry is much clearer than J2's
(J2's music crept in over 3 s and sat 12 dB lower in the stunned hold). Not yet done: phone and mono check, and a real ear.

## Round 2 (after his note, 2026-11-08)

His note: "explosion" does not mean loud. In Scene 4 she cries quietly alone in a dim room; the music opens emotionally
(a solo cello, violin or piano line rising, strings swelling softly, a held clash that resolves), with no drums,
percussion, brass, timpani or big orchestral climax.

Check added: AST tags on every 10 s window (drum, percussion, timpani, cymbal, brass, horn, trombone, trumpet, choir,
singing) and an HPSS percussive share per 10 s. Peak sections re-picked as the window with the most "sad" + "tender" +
solo-string tag among windows with no struck or brass sound, not the loudest window.

Gone: Pathetique (brass tag 0.72 and timpani at the climax), There Was A Time (7 to 12 percent percussive energy from
1:30, under its climax), Rumination (brass 0.38 at the swell), The Parting (low brass in its rise).

New (3): String Impromptu Number 1 (Kevin MacLeod, strings only, C minor; credit: Music: "String Impromptu Number 1" by
Kevin MacLeod (incompetech.com). Licensed under Creative Commons: By Attribution 4.0 (creativecommons.org/licenses/by/4.0)),
Bach Cello Suite No. 2 Sarabande by Ivan Dolgunov (Jamendo via Openverse, CC BY 3.0; credit: Music: J. S. Bach, Cello
Suite No. 2, Sarabande, performed by Ivan Dolgunov (jamendo.com), licensed under CC BY 3.0
(creativecommons.org/licenses/by/3.0)), SCP-x6x "Hopes" (Kevin MacLeod, piano and cello, D minor; credit: Music:
"SCP-x6x" by Kevin MacLeod (incompetech.com). Licensed under Creative Commons: By Attribution 4.0
(creativecommons.org/licenses/by/4.0)).

| Rank | Track | Build (S1, S2) | Soft peak (S4) | Key | Why the peak fits |
|---|---|---|---|---|---|
| 1 TOP | Hiraeth (Scott Buckley) | 0:01 to 0:45 | 1:51 to 2:25 | C minor | a lone cello rises over hushed strings, about +1 dB: the feeling opens, the volume does not; no struck or brass sound in the track |
| 2 | String Impromptu Number 1 | 0:00 to 0:46 | 1:47 to 2:19 | C minor | strings only, a soft swell (+6 dB) |
| 3 | Meditation (Massenet, violin + piano) | 0:00 to 0:45 | 1:53 to 2:25 | D major | one violin pleading over piano |
| 4 | Bach Sarabande (one cello) | 0:00 to 0:46 | 1:18 to 1:50 | D minor | a single cello line climbing |
| 5 | SCP-x6x Hopes (piano + cello) | 0:00 to 0:46 | 1:11 to 1:41 | D minor | the cello comes forward |
| 6 | Immersed | 0:00 to 0:45 | 1:55 to 2:25 | unclear | a slightly fuller piano and strings |
| 7 | Chopin Nocturne C# minor | 0:00 to 0:45 | 1:28 to 2:00 | C# minor | the piano line opening |
| 8 | Laura + Hiraeth or String Impromptu | Laura 0:00 to 0:46 (peak 3:19) | partner's peak | C minor | darkest build, same key as both partners |
| 9 | Promising Relationship + Hiraeth | 0:02 to 0:51 | Hiraeth 1:51 | C minor | |
| 10, 11 | Dark Times, Colorless Aura | build only | none | A minor, D minor | |

Scene 1 mix of the new top pick: `s1-hiraeth.mp4` (`audio-s1-test/s1-music-v5-hiraeth.wav`, same recipe as above,
track from 0:00.6): -14.9 LUFS, -2.2 dBTP, voice over music 31.7 / 24.0 LU under his two lines, end-gap music -28.2 LUFS,
entry -33.1 LUFS (Hiraeth's own first seconds are soft). The Pathetique mix was deleted; the Laura mix stays.

## The pick: String Impromptu Number 1 (Sourabh, 2026-11-08)

Credit (caption last line): Music: "String Impromptu Number 1" by Kevin MacLeod (incompetech.com). Licensed under Creative Commons: By Attribution 4.0 (creativecommons.org/licenses/by/4.0)
Source: https://incompetech.com/music/royalty-free/index.html?isrc=USUAN1300004 (file `music/v5/tracks/km-string-impromptu-number-1.mp3`, 6:14, C minor, strings only).

Mix on the P4 picture (Scenes 1 + short 2, 42.1 s): `build/s1s2_p4_impromptu.py` -> `audio-s1-test/mix-S1S2-P4-impromptu.wav`,
`render/s1s2-polish-P4-impromptu.mp4` (P4 video copied). Bed = J2 with no music (`audio-s1-test/s1s2-bed-J2-nomusic-prebus-full.wav`),
cut exactly as `build/s1redo/s1s2_audio.py` (J2 0-38.1, 38.6-41.1, 43.0-44.5, 0.25 s crossfades, bed fade 41.3-42.1).

- **Section used: track 0:02.0 to 0:28.1** (its first note to mid-phrase), one continuous cue entering at mix 16.00 (0.4 s after the pill box hits). Mix time t = track time + 14.0 s.
- **Track position at 42.1 s: 0:28.1.** The phrase is not resolved there (the track's own phrase ends with a near silence at 0:28.5 to 0:30.5). Scene 4 / the time pass should continue from 0:28.1, faded up from where this ends (music is 12 dB down at 42.1, not silent).
- Track breath at 0:16.5 to 0:17.5 falls at mix 30.5 to 31.5, just as he leaves through the door; its next phrase starts at mix 32.0, rising into the pats.
- Levels: 11 dB under his lines (voice over music 26.8 / 22.6 LU), 6 dB in the short gap between them, back up from 29.2, +2 dB into the door and pats, Scene 2 +3.5 dB with only 3 dB dips under her breaths (36.65-37.65, 37.92-38.1, 39.68-40.56), then a 12 dB fall over 41.1 to 42.1.
- Measured on the MP4: -15.0 LUFS integrated, true peak -2.3 dBTP. Music in Scene 2 -23.3 LUFS against the bed's -32.1 (pre-bus).
- Not yet done: phone and mono check, and his ear.

## P5: two shaped mixes after his 2:26 note (2026-11-08)

His note: at film-FINAL3 2:26 to 2:29 the music sits about -18 LUFS momentary and swells about 7 dB to about -11 on a high
phrase; Scenes 1 and 2 did not let him feel it, and In This Moment may have been better. Script `build/s1s2_p5_mix.py A|B`
(bed as P4; music ridden to momentary targets: gain = target minus the track's own 1.2 s smoothed level). Section picked by
`build/s1s2_p5_find_section.py` (pitch height and level at the entry lift and on the swells vs the settle windows).
Page: `compare-P5.html`.

| Mix | Track section (mix 16.0 to 42.1) | Track at 42.1 | Entry / lift | Swells (finger, leave, pats, close-up) | Between | Under his lines | MP4 |
|---|---|---|---|---|---|---|---|
| A `s1s2-polish-P5-A-inthismoment.mp4` | In This Moment 0:17.1 to 0:43.2 | **0:43.2** | -22.0 then -15.6 (pitch up 0.28 oct) | -11.3 / -11.5 / -10.6 / -11.3 | -17.3 to -19.1 | 16.0 / 14.8 LU | -15.0 LUFS, -2.4 dBTP |
| B `s1s2-polish-P5-B-impromptu.mp4` | String Impromptu 2:33.1 to 2:59.2 | **2:59.2** | -23.9 then -14.9 (pitch up 0.53 oct) | -11.4 / -10.9 / -11.2 / -11.4 | -18.2 to -20.1 | 17.6 / 15.4 LU | -15.0 LUFS, -2.9 dBTP |

All loudness numbers are momentary LUFS of the final mix (music alone in the gaps). Both end low (about -22 to -24) mid-phrase.
Audio: `audio-s1-test/mix-S1S2-P5-A-inthismoment.wav`, `audio-s1-test/mix-S1S2-P5-B-impromptu.wav`.
B's section has a near-silent breath in the track at about mix 22.5 to 23.5, under his earbud line.
Credits: A: Music: "In This Moment" by Scott Buckley, released under CC-BY 4.0. www.scottbuckley.com.au  B: as above (String Impromptu Number 1).
