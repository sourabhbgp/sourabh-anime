# Edits music tools, and the Scene 2 music cut v2 (2026-11-17)

Worker report for `EDITS-BRIEF-S2-MUSIC-DESIGN.md`. Nothing was exported, shared, posted or committed. No settings
were changed. The projects "Thoda Waqt S2 music", "Thoda Waqt S1 music test" and "Example project" were not edited.
Nobody has listened to either option yet: I can't hear, I can only read Edits' numbers.

## What Edits can do with a library song

| Feature | Where | What it does |
|---|---|---|
| Popular segments | Music picker; MCP `getMusicTrackDetails`, `listMusicTracks` (`highlights`) | Three start times per song, no lengths. For the violin instrumental: 1.5, 16.5 and 37 s. This is very likely the yellow segment on the mini player bar (I couldn't see the picker: this MCP build has no screenshot or mouse tool). Treat them as the song's own section starts. |
| Fit to length | Adding a song (`addSongToComposition`) | The song goes in at the playhead from source 0 and its end is cut at the end of the timeline. Seen: added at 13.37 s on a 38.75 s timeline, it arrived 25.38 s long. It is a plain cut: no remix, no loop, no re-arranged ending. |
| Beat markers | "Beats" tool on the clip; `beatMarkers`, `setBeatDensity`, `addBeatMarker` | An automatic beat grid for the whole song, with downbeats flagged. Six densities (off to extreme), plus hand-placed markers. Works on licensed songs. Violin instrumental: 95 beats, one every 0.67 s, a bar every 2.67 s. |
| Waveform | On the timeline clip | Licensed songs show a rough outline only (64 points, one per second). The values can't be read through MCP. |
| Sound panel | "Sound" tool on the clip; `setVolume`, `setFade`, `setDucking` | Volume (silent to +20 dB), fade in, fade out, auto ducking (under voiceover, video sound or any). |
| Edit moves | `trim`, `slipClip`, `move`, `splitClip`, `duplicate` | All work on licensed songs. Trimming the left edge moves the start and the source point together, so a trimmed copy stays in sync with its twin. Duplicate can put the copy on a new track at the same time. |
| Playback meter | `sampleOutputLevel` | Peak level of what is playing over N seconds. The only measurement that works on a licensed song. |
| Copy a project | Home screen only: `duplicateProject` | Makes "name copy" sharing the same media. The tool list changes between home and editor. |

Not there, or not usable:

- **No volume keyframes.** Keyframes are opacity and transform only. A rise is made by adding a second copy in sync.
- **No remix, smart trim or extend.** `expandMusicClip` and `trimMusicClip` are a plain lengthen and a plain trim by their own descriptions (not tested).
- **No speed or pitch for music in the app.** A music clip offers two tools only, Sound and Beats; Speed says "tool not eligible". The MCP `setSpeed` call still changed the clip (0.8 turned 64 s into 80 s), but that is outside what the app offers and I can't tell what it does to pitch. Not used, set back to 1.
- **Analysis tools refuse licensed songs.** `audioLevels` and `audioChords` both answered "no readable source file" (`loudness` did the same in the Scene 1 test). So chords, notes and loudness of the song can't be read.
- **Ducking is no help here**, same reason as Scene 1: the video's sound has room tone all the way, so the song would stay ducked.

What the meter showed: the violin instrumental peaks at about 0.55 to 0.64 of full scale everywhere from 0 to 32 s. There
is no quiet passage by peak level, so "soft" has to come from the clip volume, not from the choice of passage.

Other versions of the song in the library (all licensed, Instagram only):

| Title | Artist | Length | Popular segments |
|---|---|---|---|
| Snehithane x Chupke Se Violin (Instrumental) | Adharsh Arjun | 1:04 | 1.5, 16.5, 37 |
| Snehithane Snehithane - Rendition | M.S. Senthil Kumar, Srinidhi | 3:23 | 1.5, 16.5, 48.5 |
| Snehithane - Whistle Cover | Ann Mariya, Alvin Bruno, A.R. Rahman | 1:46 | 12.05, 28.05, 53 |
| Snehithane - Afropop | Jeruson, Sadhana Sargam, Srinivas | 1:25 | 8.5, 26.5, 46.05 |
| Chupke Se (From "Saathiya") | A. R. Rahman, Sadhana Sargam, Murtuza, Qadir | 6:04 | 2.05, 52.05, 198.5 |
| Snehithudaa - Duet | Sadhana Sargam, Sreenivas | 6:07 | 52.5, 103, 170.5 |

## What was built

Both are copies of "Thoda Waqt S2 music" made with Edits' own project duplicate. Same video (35.75 s), same Scene 1
clip. File time = Scene 2 time + 5 s.

### Option A: "Thoda Waqt S2 music v2" (open in Edits, playhead at 0)

| Track | Song | Timeline | Source in/out | Volume | Fades |
|---|---|---|---|---|---|
| Scene 1 part (unchanged) | Violin instrumental | 0 to 8.0 s | 42.47 to 50.47 | 0.70 | out 3 s |
| Bed | Violin instrumental | 13.37 to 38.75 s | 0.4 to 25.78 | 0.08 | in 3 s, out 3 s |
| Lift (same samples, in sync) | Violin instrumental | 28.47 to 38.75 s | 15.5 to 25.78 | 0.05 | in 2 s, out 3 s |

- **One continuous stretch, nothing repeats.** The three old clips (22.4 to 32, then 18.2 to 25.7, then 24.2 to 32) are gone.
- **Why this part:** it is the song's opening. 0 to 15.2 s was never used in Scene 1. 15.2 to 25.8 s was only heard
  low under Scene 1's dialogue and rain. It stays clear of Scene 1's loud main melody (from about 30 s).
- **The rise:** the bed plays at 0.08 the whole way. The lift adds 0.05 on top from 28.47 s and is fully in by 30.47 s,
  so the total goes 0.08 to 0.13 (about +4 dB, the same sizes as the old cut). Head to shoulder (29.46 s) sits in the
  middle of it. The song's own second marked section (16.5 s in the source) lands at 29.47 s, on the same beat.
- **The end:** the song runs to the end of the picture, then fades over 3 s of black (35.75 to 38.75 s) so it doesn't
  chop when he listens. The old cut stopped dead at 35.75.

### Option B: "Thoda Waqt S2 music v2 option B"

Same three tracks, times, volumes and fades. The bed and lift are "Snehithane Snehithane - Rendition" (source 0.4 to
25.78 and 15.5 to 25.78). The Scene 1 clip is still the violin. Its second popular segment is also at 16.5 s, so it
lands on head to shoulder the same way. Meter peaks match the violin (0.55 to 0.69 of full scale), so the same volumes fit.

## Checks run

- Clip data read back from Edits after saving both projects: matches the tables above.
- Bed and lift have the same timeline-minus-source offset (12.967 s) in both options, so they are in sync on paper.
- Meter, option A, 31 to 34 s, picture sound off for the test then put back to 1.0: bed alone peaks 0.048, bed plus lift
  0.072. That is 1.5 times, against 1.63 for a perfect sum and 1.18 for two unrelated sounds. The two test windows
  don't start at exactly the same instant, so this fits "in sync" but doesn't prove it to the sample.

## Unsure / not done

1. **Nobody has heard either option.** Whether the opening really has "different notes" from Scene 1's main melody is
   a guess from the section marks. Songs often open with their main tune.
2. **Option B may have singing.** The Rendition credits two singers. I don't know whether a voice comes in during the
   first 26 s. If it does and it's wrong for the scene, drop B.
3. **The picker was not seen.** The "yellow segment" answer comes from the data, not from looking at it.
4. **Song previews were not played.** The meter tests ran at very low clip volume (0.03 to 0.13) because it was 2:30 at night.
5. **Stray clip in the original project.** "Thoda Waqt S2 music" had a 3 s clip of the song at full volume (1.0) right
   after the picture ends (35.75 to 38.75 s, source 1.5 to 4.5) when I opened it. I didn't add it and didn't touch
   that project. It isn't in v2 or option B. If he plays the old project to the end he'll get a loud burst.
