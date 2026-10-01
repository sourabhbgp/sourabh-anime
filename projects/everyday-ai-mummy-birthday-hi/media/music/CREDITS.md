# Music credits: everyday-ai-mummy-birthday-hi

`music-bumbly-gymnopedie-agenda.mp3`, 69.783 s (the reel's exact length), built by
`../sfx/make/music.sh`. Three moods in one file:

- **A, light comic: "Bumbly March"** (tuba, trombones, pizzicato violas, snare; "lumbering brassy
  march"). 0.00 to 13.50, 19.85 to 27.15, 30.30 to 51.10.
- **B, soft: "Gymnopedie No. 1"** (MacLeod's piano recording of Satie; "elegant and slightly dark
  ... light and touching, pensive restraint"). 13.50 to 19.85, 27.15 to 30.30, 51.10 to 58.50.
- **C, playful suspense: "Hidden Agenda"** (cellos, violas, bassoon, xylophone, glockenspiel;
  "humorous, suspenseful ... intimate sneaking around"). 58.50 to the end, from its first note
  (0.48 s), which lands on 58.50.
- A and B each run on their own continuous clock (at reel time t, A plays Bumbly March at t + 0.07
  and B plays Gymnopedie at t + 0.02), so each return is the same piece coming back. Crossfades
  0.6 s, qsin (equal power), centred on 13.50, 19.85, 27.15, 30.30, 51.10, 58.50.
- Levels from ebur128 over the windows each track is heard in: A's body and B and C to about
  -16 LUFS; A's hook window (Bumbly's quieter first strain, -22.4 LUFS raw) lifted to about
  -18.5, kept 2 to 3 dB under the body so the march opens up on "Arre!". Limiter -1 dBFS. The last
  1.5 s dip 6 dB, not to silence; the mixer adds its own fade.
- Measured result: 69.783 s (ffprobe, wav and mp3), integrated -16.6 LUFS, true peak about
  -1.2 dBFS; per window A1 -18.5, B1 -16.3, A2 -15.2, B2 -14.5, A3 -16.8, B3 -17.0, C -16.7 LUFS.
  After `build_mix.py`'s silence trim it would be 69.779 s, but the mixer plays a file within 1 s
  of the reel as it is, with no trim and no loop.
- The `music-drop` cue (53.10 d 5.6) holds the music silent to 58.70 and eases it back by 59.30,
  so the B to C crossfade happens under the drop and C is what comes back.

Why these (you cannot pick a track by its title alone; measured on the windows used, share of
energy in the speech band 300 to 3400 Hz, less leaves more room for the voice):
- A must last to 51.4 s on its own clock: Hammock Fight (42 s) and Hamster March (36 s) are too
  short. Spazzmatica Polka (0.26) is a flat wall of synth at one level ("nearly obnoxious") under
  a hook that opens on a hopeful mother. Bumbly March (0.33): a quiet first strain under the hook
  (its one silent bar at 15.5 s falls in B's window), the full march for the panic and the making.
- B: Touching Moments Two - Higher (0.99, near-silent gaps) and Heartwarming (0.77, "bright,
  uplifting", wrong mood) out. Dreamer (0.27) is easier on the voice but "calming", a time-lapse
  bed. Gymnopedie No. 1 (0.63) is the sad, tender one; the mixer ducks it under the few lines in
  B's windows, and two of them are mostly silent picture.
- C: Hidden Agenda (0.23), "Humorous, Suspenseful", steady under the narrator. Investigations
  (0.40) has a dead stop at about 7 s; Sneaky Adventure (0.09) stops and starts every few seconds.

| File | s | Source | Licence |
|---|---|---|---|
| music-bumbly-gymnopedie-agenda.mp3 | 69.783 | built here from the three below | CC BY 4.0 (all) |
| src/Bumbly_March.mp3 | 58.4 | https://incompetech.com/music/royalty-free/mp3-royaltyfree/Bumbly%20March.mp3 | CC BY 4.0 |
| src/Gymnopedie_No_1.mp3 | 187.1 | https://incompetech.com/music/royalty-free/mp3-royaltyfree/Gymnopedie%20No%201.mp3 | CC BY 4.0 |
| src/Hidden_Agenda.mp3 | 135.0 | https://incompetech.com/music/royalty-free/mp3-royaltyfree/Hidden%20Agenda.mp3 | CC BY 4.0 |

All by Kevin MacLeod (incompetech.com). (`src/` is not kept in git; it also holds the auditioned
tracks not used.)

## Credit for the caption's last line (copy exactly)

```
Music: "Bumbly March", "Gymnopedie No. 1" and "Hidden Agenda" by Kevin MacLeod (incompetech.com)
Licensed under Creative Commons: By Attribution 4.0
http://creativecommons.org/licenses/by/4.0/
```
