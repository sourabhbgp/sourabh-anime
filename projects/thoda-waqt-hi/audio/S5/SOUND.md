# Scene 5 sound sheet (the tea stall months later, just after rain; he starts the talk; 12.0 s)

Built by `mix_s5.py` (plan: `../../board/S5-PLAN.md` "Sound"; clock: `timing.json`). File = S5 t -0.35 to 12.35.

- **Place and mode:** the same roadside tea stall, spring, about 5:30 pm, just after a shower (nothing falls). LIGHT
  mode, the film's first: no pops, stings or comic sounds; real stall sounds only; nothing new on his line.
- **Layers** (dB vs speech; under talk in brackets): stall street, Scene 4's lead-in continued, -23 (-26) | kettle: the
  old boil's end crossed to a steady soft boil 1.6 to 3.4, -33 (-31 in S5-04) | drips on wood (tarp edge, tree) -27
  (-30) | tin-roof drips, picture right, -35 | mynas and sparrows -27 in the lull (-33 under his line, -31 to -32
  under A, -30 in S5-04) | one far koel 0.80, -34 | one far wet-road pass, peak 0.95, out by 2.15, -30.
- **Spotting:** the lull (S5-01, 0 to 2.3): koel, the wet-road pass, the uncle's glass set down on steel (1.45, picture
  right), the bed at its densest. His turn (2.05): no sound (a body turn on a bench; cloth would be noise under the
  first syllable). S5-02 blink (4.7): silent. The smile swap (7.0): silent; the music's full entry (7.6) is its sound.
  S5-04 the owner's pour: no pour sound (the laugh owns that moment); one glass touch at 11.15 after the first burst.
  Steam: silent (the kettle bed carries it).
- **Cleared beats:** his line (2.30 to 4.16): nothing enters; the street and birds sit lower, the kettle swap finishes
  before 3.4 under the bed. The smile (7.0 to 7.6): nothing new but the music.
- **Music cues:** Simple Duet "the lift", source = t + 140.82, one cue, no stop. In under the dissolve from -70 (its
  phrase-end note at 140.5 to 141.3 eased in, not cut in); soft passage -14 (-15 under his line); full entry source
  148.42 = t 7.6 at -16 (0.6 s after the smile); a slow ride to -19 (9.3) and -22 (9.8 to 10.9) under the punch line
  and the laugh; back to -17 by 12.0 and on into Scene 6 (source = t + 140.82; sub-phrase end about t 13.2). Scene 4's
  M3 sits in its own near-silent dip at the join and leaves by 0.03 (before its 42.75 phrase): never two musics.
- **Perspective:** his line close, pan -0.15, the stall slap -17 | A: S5-02 face-on pan +0.30; from the S5-03 soft cut
  his back is to us: low-passed 3.2 kHz, wetter, pan +0.38; S5-04 face-on again, pan +0.10; all -8 | B's chuckle off
  screen (S5-03): pan +0.60, -15, low-passed 5 kHz | the laugh (S5-04 three-shot): B on the stool +0.45 at -6
  (biggest), A +0.10 at -9, him -0.40 at -12 (his small two-note laugh under the friends').
- **Joins:** in: this file's first 0.7 s carry Scene 4's stems-v3 sample-exact; Scene 4's room, window birds and
  music hand over between -0.15 and 0.35; the stall street and kettle Scene 4 led in with continue from the same file
  positions at gains fitted on Scene 4's stall stem. Out: the music keeps playing; the stall bed runs to 12.35.

## QA (`check_s5.py`, v1)

- Master -15.5 LUFS integrated (a busier scene than 3 and 4: speech is on Scene 1's master gain, so speech is level
  across the joins), true peak -1.9 dBTP, max short-term -14.3; after AAC -15.5 / -1.8.
- Join with Scene 4: the same level under the 0.2 s crossfade (-35.2 / -35.2 dBFS); the only difference is this
  scene's layers beginning to enter (-23 dB).
- His line 23.8 dB over the music, 22.3 over music + bed (phone band); Whisper exact on full range and on a 300 Hz to
  3.4 kHz phone band. A's murmur 8.1 dB over the music (background by design). The laughs 6 to 9.5 dB over the music.
- Music vs bed (300 Hz to 4 kHz): -5 and 0 in the dissolve (fading in), +3 to +5 in the soft passage (as 3F's +1.5 to
  +6), +10 to +15 from the full entry.
- Clicks 0, dropouts 0, mono fold-down loss 0.40 dB.
