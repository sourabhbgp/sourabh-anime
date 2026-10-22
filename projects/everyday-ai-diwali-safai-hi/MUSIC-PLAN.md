# Reel six "Agli Diwali": music plan (spotting sheet), 2026-10-22

Against `media/sfx/v5/timeline.json` (radio cut, 85.673 s). Rules and sources: `docs/research/music-for-emotion.md`.
Candidate files and licences: `media/music/candidates/CREDITS.md` (that folder is gitignored; the credits are
repeated in section 5 so git keeps them).

## 0. What changes and why

- Sourabh, 2026-10-22: version B (with music) is much better, music gives the feeling, we need 90%. This overrides
  the script's "No music until the final push" (SCENES-v5 header) and S8's "no music" note for the coda. The hook
  rule stays (PROVEN): no music in S1.
- Version B's problems: (1) Sad Trio is reel four's track (banned for reuse); (2) it fades out at 65.98 to 68.38,
  so the flame-out silence lands on the tanpura only, not on the music; (3) it never comes back, so S7 is silence and
  a bird; (4) nothing returns, so there is no recognition moment; (5) it plays a melody under her lines.
- The plan: ONE track, three blocks, one silence. Music lives only in HER world: it never plays in their house, it is
  swallowed by their noise when it floods her courtyard, and it comes back when she is alone again.

## 1. The shape in one line

Silence (hook) > her theme planted when she sits alone with twenty diyas > it carries 2022 and 2024 low, drowned by
the platform, back for the one bowl > it fades away as the phone screen goes dark (the broken promise) > 2026 with
no music, "rehne do" lands on the breeze alone > it returns as she ends the call, the tanpura joins on the same note,
the diya leans > flame out: everything stops, the reel's one true silence > "Agli Diwali": the SAME first notes from
2019, solo piano, over the empty step and the dusty bag, left to ring out > narrator dry.

## 2. Spotting sheet (reel seconds from timeline.json; levels relative to the speech reference SP in radio_v5.py)

Track offsets are for the top pick, **Home Was You** (Scott Buckley). Its first notes fall at 0.60, 3.76, 6.01,
10.31 s (sparse solo piano, about -28 dB RMS); from about 199 s it restates the opening with a pulse, and from
about 221 s it ends on a sparse piano solo (notes at 226.14, 227.42, 230.95, 235.82 s). Measured with onset
detection, to be confirmed by ear before building.

| Cue | Scene | Reel in > out | Track offset | Entry | Level | Exit | What it does |
|---|---|---|---|---|---|---|---|
| M0 | S1 hook | 0 > 15.141 | none | | | | No music (PROVEN hook rule). The hard cuts in and out of the flat stay pure sound. The drained smile and the bag sliding under the charpai play in birds and the far radio only |
| M0 | S2 their Diwali | 15.141 > 16.141 | none | | | | Their house never gets her music |
| M1 | S2 her lighting | 17.09 > | 0.30 (first note lands 17.39) | on her act: bangles as she sits back and LOOKS at twenty diyas. 2.0 s fade-in, so nobody hears it start | -12 under SP (wordless) | | The plant: her theme, heard first while she still has hope. Same piano phrase must come back in S7 |
| M1 | S3 her line | 19.39 > 26.04 | (running) | | -20 under SP | | Sparse piano only (one note every 2 to 4 s), no new phrase starting under a word |
| M1 | S3 the flood | 26.04 > 31.565 | (running, muted) | | ducked to -40 with the swell (0.7 s) | | Their platform drowns her music too. Do NOT stop the track: it keeps running underneath |
| M1 | S3 one bowl | 32.50 > 34.165 | (running) | back on her act: the ladle to one small bowl. 1.5 s rise | -12 under SP | | Her world returns after the drop. If the track's second layer (strings or accordion, about 16 s into the file, lands at about 32.8) enters here, keep it: new texture on her lonely act. If it is the accordion, cut it with EQ or change offset |
| M1 | S4 tick, comb, her line, Beta | 34.165 > 45.03 | (running) | the paper tick plays over it, no restart | -20 under SP; under Beta's tiny phone voice -20 | | Continuity across the year card: same cue, she is the same woman two years on |
| M1 | S4 waiting | 45.38 > 47.08 | (running) | rise 2 s from the "later" cut | -11 under SP | 1.2 s fade, from 45.9, gone exactly when the screen goes dark at 47.082 | Up's move ("Carl nearly stops the music" when the promise is broken): the music leaves with the screen light; then the hum stops dead. Two layers of her world leave in a row |
| M2 off | S5 2026 | 47.08 > 63.733 | none | | | | The year with one layer fewer, and no music. "Rehne do... Sabko Happy Diwali kehna" lands on the breeze alone (Jollibee "Vow": the key line in silence). About 16.6 s without music: tested in variant B below |
| M2 | S5 thumb > S6 | 63.90 > 69.783 | 225.80 (notes land 64.24, 65.52, 69.05) | on her act: the thumb click ends the call, music enters 0.15 s after it. 2.5 s fade-in. Check by ear that the note at 69.05 is not a resolving chord; the flame must cut an open phrase | -11 under SP, -9 from the slow push (65.98) | HARD STOP at the flame-out 69.783 (20 ms fade), mid-phrase, together with tanpura, breeze and flutter | She is alone with her world now. Solo piano, sparse (the track's own ending). The tanpura Sa joins at 65.983 on C, the same tonic, so drone and piano are one sound. At the lean (67.98) no new note: the music holds its breath with the flame |
| SIL | S6 flame out | 69.783 > 71.823 | | | true digital zero | | The one silence, strong because music was playing a moment before it. Nothing ends gently here |
| M3 | S7 "Agli Diwali" | 72.00 > about 79.5 | 0.30 (the S2 notes again: 72.30, 75.46, 77.71) | after the paper tick, never through the silence. 0.3 s fade (only the attack) | -10 under SP; the far dove stays audible over it | let the last note ring; fade 1.5 s starting on that note's decay. Check by ear: if note 3 (77.71) lands a full C major chord, cut after note 2 and let it ring (a sad ending leaves open, no comforting cadence) | The return: the exact phrase from her first lighting, now over the empty step, the stick, the folded shawl, the dusty bag. The viewer recognises it and she is not there |
| M3 off | S8 narrator | from about 79.5 | none | | | | 1 s quiet (the tail under -45 dBFS), then the narrator dry. No music under the ask: the theme stays hers, not the CTA's |

### Push back: S7 needs about 7 s, not 3

The theme's first three notes take about 5.4 s (0.60 to 6.01 in the file). In a 3.0 s S7 (71.78 to 74.78) only two
notes play before the narrator's silence, and a return that is cut short reads as a sting, not a memory. Hold the
empty step and the bag for about 7 s (S7 71.78 to 78.8; narrator moves from 75.78 to about 79.8; total about 89.7 s).
Picture-wise this is the same frame with the slow pan down to the bag held longer. If Sourabh wants 3 s, use only
note one and let it ring into the narrator's silence (weaker).

### Levels and moves (to build, all [obs] starting points)

- SP and the ride as in `radio_v5.py` (down fast 30 dB/s, up slow 4 dB/s, dip 0.2 s before a word).
- Wordless beats -11 to -12 under SP (B used -14): Sourabh asked for more feeling, and these beats carry it.
- S6 slow push and S7 -9 to -10 under SP: music alone carries the picture.
- Under speech -20 (B used -19): the melody, not the level, was the risk; this track is sparse.
- The S3 flood: duck to -40, not the -4 dB tuck of B.
- Hard stop only at 69.783. Every other exit is a fade on a note's decay.

### The tanpura

Freesound 35476 as built in `radio_v5.py` sits on about 131 Hz (C3). Home Was You and Promises to Keep are in C, so
the tanpura stays as is. For Disquiet (F minor) keep C: it is the fifth (Pa), the classic tanpura tuning. For
Echoes Of Home retune to A (down 3 semitones, rate x 0.84 of the current build); for the bansuri alap
(E) retune to E (x 1.26). Keep the drone entering at 65.983 and stopping with the flame.

## 3. Variants for the listening page (all built from the same timeline)

- **C (plan):** as above, Home Was You.
- **C2 (S5 scored):** the same, plus M2 entering at 55.03 (her decision hold) at -24 under SP, under "rehne do",
  instead of 63.90. Tests whether 16.6 s without music loses the feeling.
- **D:** Promises to Keep in the same slots (S2 offset 0.0, S6 offset about 168 to 175, its quietest passage, to pick by ear; S7 offset 0.0). All
  solo piano, in C; no instrument changes inside the track, so nothing can surprise.
- **E:** S6 the bansuri alap pitched down 4 semitones to C (asetrate plus atempo) over the tanpura, instead of the
  piano; S7 still the piano phrase. Indian voice at the death beat; tests if an instrument change at the turn helps.
- **L:** the Lyria cues below, once generated, in the M1 and M3 slots.

## 4. Candidates (none used in an earlier reel; downloaded to `media/music/candidates/`)

| # | Track | Artist | Licence | Length | Why | Where |
|---|---|---|---|---|---|---|
| 1 | Home Was You | Scott Buckley | CC BY 4.0, https://www.scottbuckley.com.au/library/home-was-you/ | 4:29 | **Top pick.** Opens on sparse solo piano (safe under her lines), in C (the tanpura's Sa), restates its opening near 3:20 and ends on a quiet piano solo: a built-in theme and goodbye. "Peaceful, folksy and nostalgic", the title is the story. Risk: accordion and folk percussion in the middle (avoid about 1:04 to 3:20) | M1, M2, M3 |
| 2 | Promises to Keep | Kevin MacLeod | CC BY 4.0, https://incompetech.com/music/royalty-free/index.html?isrc=USUAN1200004 | 5:04 | Solo piano impromptu, "a little hopeful, a little sorrowful"; centred on C for its first 3.5 min; the title is Mummy's "pakka" | variant D |
| 3 | Disquiet | Kevin MacLeod | CC BY 4.0, https://incompetech.com/music/royalty-free/index.html?isrc=USUAN1500036 | 3:05 | One-take solo piano, "fear and hope and apprehension"; the sparsest (1 to 3 notes per 6 s), darkest; F minor over a C drone | darker M1 under lines |
| 4 | Echoes Of Home | Scott Buckley | CC BY 4.0, https://www.scottbuckley.com.au/library/echoes-of-home/ | 4:52 | Warm, nostalgic orchestral, "Studio Ghibli"; quiet first 50 s, swells after; A minor | a bigger S6 if C is too small |
| 5 | Bansuri sample E bass (raga Bhairav alap) | Prithoo, Wikimedia Commons | Public domain, https://commons.wikimedia.org/wiki/File:Bansuri_sample_E_bass.ogg | 1:39 | The only real bansuri with a clean licence; slow, free-time, solemn; Bhairav is a dawn raga with komal re and komal dha (built-in clashes that resolve) | variant E, S6 |

Credit lines: see `media/music/candidates/CREDITS.md`. Scott Buckley: `"Home Was You" by Scott Buckley - released
under CC-BY 4.0. www.scottbuckley.com.au`. Kevin MacLeod: title, "Kevin MacLeod (incompetech.com)", "Licensed under
Creative Commons: By Attribution 4.0 (creativecommons.org/licenses/by/4.0)".

## 5. Lyria prompts (Gemini in Sourabh's Chrome, instrumental only)

The free Gemini app makes 30 s tracks; Lyria 3 Pro (paid, or the thinking/pro mode) makes up to 3 min
(https://www.androidauthority.com/gemini-lyria-3-pro-rollout-3652057 , search summary). Both prompts work at 30 s.
Key, tempo and the timing of sections are requests, not guarantees: check the key with
a chroma key estimate (numpy, as used for this plan) or by ear against the tanpura, and cut on note onsets.

**Prompt 1: "Nani's theme" (M1 plant and M2), 30 s**

> Instrumental only, no vocals, no choir, no percussion, no drums. A tender, sad Indian film background score cue
> for an old grandmother alone in her village courtyard on Diwali night. Key: C minor, Phrygian colour
> (flat 2, 3, 6 and 7), the feel of raga Bhairavi. Tempo free and slow, about 60 BPM. Instruments: a tanpura drone on C
> throughout, very soft; a soft felt upright piano; one bansuri flute. Structure: 0 to 4 seconds, tanpura drone
> alone. 4 to 16 seconds, the piano plays one simple, singable four-bar melody, sparse, one note at a time, lots of
> space between notes. 16 to 24 seconds, the bansuri answers with the same melody, breathy and quiet, ending on a
> held note that leans on the flat second before falling to C. 24 to 30 seconds, the piano plays the melody's
> first three notes once more and stops on the second note of the scale, unresolved, left to ring over the drone.
> Intimate, close, dry room, no reverb wash, no swells, no strings, no build. Quiet throughout, like a memory.

**Prompt 2: "Agli Diwali", the return (M3), 30 s**

> Instrumental only, no vocals, no percussion. Solo soft felt upright piano, nothing else. Key: C minor (flat 2, 3, 6, 7, raga Bhairavi feel). Very slow, free
> time, about 50 BPM. Play the same simple four-bar melody as a gentle Indian lullaby, but
> slower and barer than before: single notes, no chords, long silences between them. Structure: 0 to 1 second
> silence; 1 to 18 seconds, the melody once, each note left to ring; 18 to 24 seconds, the last phrase ends on a
> low C played very softly; 24 to 30 seconds, only the natural decay of that note into silence. Sad, still, empty,
> like a house after someone has gone. No reverb tail beyond the room, no fade-in, no swell, no resolution chord.

Note: two separate Lyria runs will not share a melody exactly. Best path: generate Prompt 1 until the melody is
right, then for M3 cut the bare piano opening of that same file (4 to 16 s) rather than trusting Prompt 2; use
Prompt 2 only if the first file has no clean piano-alone phrase. If he has the 3-minute mode, add to Prompt 1:
"Length 90 seconds. Structure by time: 0 to 30 s as above; 30 to 60 s, piano alone, even sparser, very quiet;
60 to 70 s, tanpura and one held bansuri note; 70 to 72 s, silence; 72 to 82 s, the piano melody's first phrase
alone, slow; 82 to 90 s, decay to silence." Lyria adherence to timecodes is untested; cut by ear.

## 6. Build notes (for the mix agent)

- `radio_v5.py` `MUSIC_B` handles one in, one fade-in, one out. This plan needs a cue list: M1 (in 17.09, out-fade
  45.9 to 47.08, flood duck 26.04 to 31.565 to -40, back 32.5), M2 (in 63.90 at offset 225.8, hard out 69.783),
  M3 (in 72.00 at offset 0.30, ring and 1.5 s fade). Write it as `radio_v6.py` with a `MUSIC_C` list, not by editing v5.
- Level each cue's file section by itself before the ride (B's two slow compressors are fine); Home Was You's
  opening is about -28 dB RMS and its ending piano about -23, so match them.
- Everything else (voices, beds, events, the S6 silence) stays as in v5, except that a longer S7 shifts S8, the
  narrator, the dove if moved, `total` and the last two `digital_zero` windows: recompute them from the new S7 end.
