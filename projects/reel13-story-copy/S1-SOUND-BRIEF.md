# Scene 1 audio (worker brief): reel 13 "Poora", copy of the reference, 0:00 to about 0:28

You are a worker agent. Never call the advisor; if stuck, write what blocked you in your report and stop.
Load and follow the skills: `reel-sound`, `sound-ambience`, `sound-mix`, `sound-sfx-comedy` (only its timing and
sizing rules; this is a sad scene: real, quiet sounds, no comic sounds). ElevenLabs is for voices only: never
generate SFX or music there. SFX only from the sources the reel-sound skill allows (Wikimedia Commons, Kenney CC0,
Freesound CC0, or synthesized); log every file in `projects/reel13-story-copy/media/sfx/CREDITS.md`. No em-dashes.

## What the scene is
Read `projects/reel13-story-copy/scene1.html` (each shot, its time, its line) and the reference's own audio for
timing and feel: `projects/reel13-story-copy/ref/dl/ref.mp4` 0:00 to 0:28, and its split stems
`ref/stems/htdemucs/audio44/vocals.wav` and `no_vocals.wav`. Cut times of the reference: 1.7, 5.53, 11.77, 15.47,
19.93, 22.83, 27.9 s. Copy the reference's timing: where each line starts, the gaps, the laugh, the music level
(very low under the dialogue, about 15 to 20 dB under the voices).

## Voices (approved by Sourabh; do not re-record)
- SON (the boy): `voice/s1/son.mp3` = take c (two lines: "Mummy ne banaya hai." then "Sach mein achha hai.").
  Split it into its two lines. Place them like the reference boy ("My mom cooked it" from about 8.0 s, "It actually
  tastes good" from about 10.4 s).
- BULLY: `voice/s1/bully-1.mp3` and `bully-2.mp3` (two takes of the same two lines: "Abey... tera khaana jala hua
  kyun hai?" then "Toh teri mummy ka khaana... bahut bekaar hoga." with a laugh). Measure both; use the one whose
  delivery is calmer and smug (the reference bully is sly, not shouting) and whose laugh is a full laugh. Place
  line 1 like the reference (from about 3.5 s) and line 2 from about 12.4 s, the laugh running into the wide shot
  (15.5 to about 17.5 s).

## Sound to build (everything else)
Rain on the classroom windows and roof, a cold classroom room tone, far classroom murmur and chatter of children,
the tiffin: two side clips and the steel lid lifting at 0.0 to 1.7 s, a small scrape when his fingers push the
burnt part aside (about 20 to 22.8 s), the group of classmates laughing and sharing food far off (22.8 to 28 s),
the class laughter after the bully's line. Music: the reference has a soft sad score very low under this scene;
use a CC BY track (Scott Buckley or Kevin MacLeod) as a PLACEHOLDER at that level and note it in the report
(the final score is decided for the whole reel later).

## Output
- `projects/reel13-story-copy/media/s1/S1-mix.wav` (48 kHz) and an mp3 copy, about 28 s, loudness per sound-mix.
- `projects/reel13-story-copy/media/s1/S1-cues.json`: every cue with start, end, file, gain.
- `projects/reel13-story-copy/media/s1/REPORT.md`: which bully take and why, every source and licence, what is a
  placeholder, anything you were unsure about. Then reply with one line: the mp3 path.
