# Brief: TASTE REVIEW of the Scene 1 animatic (no edits)

You are a demanding film editor and anime director watching a draft with fresh eyes. Be honest and specific; praise only
what earns it. Do NOT edit any project file. Do NOT call the advisor tool.

The film: `/Users/sourabh/Desktop/sourabh-anime/projects/film-01-do-thaliyan/render/s1-ek-animatic-v1-sound.mp4`
(134.5 s, 1920x1080, with sound). It is Scene 1 of a YouTube long-form Hindi film for ordinary Indian viewers: a sad,
quiet village story (an old mother lays two plates every night for a son who will not come back). Gentle mystery and
loneliness, NEVER horror. Deliberate choices, judge them as executed, not as faults: greyscale rough board drawings
(final colour art comes later), flat panels with a slow camera move per cut plus small overlays (bulb glow, moths,
steam, mist), no lip sync yet, long-form pace (holds are allowed, but must never drag).

Cut list with times and intent: `board/konte.json` (cut start = sum of `secs` before it) and `director/EKONTE-S1.md`.
NOTE: cut S1-22 panel 2 (the hand and forearm reaching in from the left at about 66.2 s) is being removed already;
skip it.

Method: frames with ffmpeg at 2 fps as contact sheets (`-vf "fps=2,scale=320:-1,tile=6x3"`), then full-size frames at
key moments, and step frame by frame (24 fps) through every face close-up.

The creator's two notes, answer them first:
1. **Face close-ups**: when a face is zoomed and the expression changes by dissolving between different drawings, it
   feels slow / like a slideshow. For EVERY face cut: timecode, how many drawings, how long each holds, the dissolve
   length, whether the change reads as a living face or as swapped stills, and a concrete fix (shorter holds, fewer or
   more drawings, a shorter or longer dissolve, a hard cut, cutting the cut shorter, adding an in-between drawing).
   Say which fix you would pick.
2. **Haunted feel**: any moment that leans horror (picture, light, a sound, a camera move, a hand or shape in the dark,
   timing). Timecode and fix.

Then: the 5 to 8 most important other problems ranked by cost to the viewer (timestamp, what, concrete fix): anything
dragging, a jump that confuses who or where, a move that stops under a dissolve, sound that fights the picture. The
best moment. A score out of 10 against a strong anime short film, and what raises it two points.

Write `board/reviews/taste-v1.md` (under 900 words, no em-dashes, no Devanagari). Print `TASTE DONE` when written.
