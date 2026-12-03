# Scene 2 audio (worker brief): reel 13 "Poora", copy of the reference 0:27.9 to 0:54.4

You are a worker agent. Never call the advisor; if stuck, write what blocked you in your report and stop.
Load and follow the skills: `reel-sound`, `sound-ambience`, `sound-mix`, `sound-sfx-comedy` (only its timing and
sizing rules; this is a sad scene: real, quiet sounds, no comic sounds). ElevenLabs is for voices only: never
generate SFX or music there. SFX only from the sources the reel-sound skill allows (Wikimedia Commons, Kenney CC0,
Freesound CC0, or synthesized); log every file in `projects/reel13-story-copy/media/sfx/CREDITS.md`. No em-dashes.
Work from `/Users/sourabh/Desktop/sourabh-anime-reel13`.

## Copy Scene 1's build
Scene 1 is approved: `sound/s1/build_s1.py`, `media/s1/REPORT.md`, `media/s1/S1-cues.json`. Write
`projects/reel13-story-copy/sound/s2/build_s2.py` the same way (same room, same rain bed, same loudness, same
placeholder music "At Rest" by Kevin MacLeod CC BY, continuing where Scene 1 leaves it so the two scenes join with no
jump; see `smooth-music` and `no-hum-beds` rules in the skills). Reuse Scene 1's sources where they fit.

## The scene (scene time 0 = reference 27.9 s; length 26.5 s)
Frames and lines: `projects/reel13-story-copy/scene2.html`. Reference audio for timing and feel:
`ref/dl/ref.mp4` 27.9 to 54.4 and its stems `ref/stems/htdemucs/audio44/vocals.wav`, `no_vocals.wav`.
| Shot | Scene time | Picture | Sound |
|---|---|---|---|
| 1 | 0.0-2.2 | close: the lid lifts, the whole tiffin black | side clips, steel lid lift, rain |
| 2 | 2.2-4.93 | two-shot: the bully leans in (bully on the RIGHT) | BULLY line, placed like the reference bully |
| 3 | 4.93-7.2 | over the boy's shoulder: KID2 stands, points (KID2 right, mid-distance) | a bench scrape as he stands; KID2 line from where the reference kid starts, may run ~1.5 s into shot 4 |
| 4 | 7.2-15.27 | high wide: the class turns and stares; mean laughs and pointing | the class laughing at him (far, many kids, mean not jolly), murmur; it thins to near silence and rain by the end of the shot like the reference |
| 5 | 15.27-19.53 | close: he eats the burnt bite, then shuts the lid with both hands | a small dry chew, the lid pressed shut (soft steel click), rain |
| 6 | 19.53-26.2 | profile at the barred window, heavy rain | rain on the bars and sill up close, music carries the feeling |
| 7 | 26.2-26.5 | white flash (into home) | the reference has a sung line in the score here: leave a music swell placeholder only |

## Voices (approved by Sourabh 2026-12-02; do not re-record)
- BULLY: `voice/s2/bully-t2.mp3` ("Abey, teri mummy ne phir koyla bhej diya?" + laugh). Close, panned right of centre.
- KID2: `voice/s2/kid2-t1.mp3` ("Oye, sab dekho! Iska khaana phir jal gaya!" + laugh). Mid-distance, a little room,
  panned right. Every voice comes from the speaker's place on screen (pan and distance), mono-safe.
- The boy says nothing in Scene 2.

## Output
- `media/s2/S2-mix.wav` (48 kHz) and an mp3, 26.5 s, loudness per sound-mix (Scene 1 measured -14.4 LUFS);
  `media/s2/S2-cues.json`; stems in `media/s2/stems/`; `media/s2/REPORT.md` (sources, licences, placeholders,
  anything unsure, how the join with Scene 1 was checked).
- A stills-plus-sound preview `media/s2/preview/S2-preview.mp4` made like `media/s1/preview/` (its `list.txt`): each
  approved frame (`board/frames/S2-*.png`) held for its time in the table above (two frames in a shot split its time
  at the moment the action changes in the reference), 1080x1920, the mix as audio. Also
  `media/preview/S1S2-preview.mp4`: Scene 1's preview then Scene 2's, so the join can be heard.
Then reply with one line: the two preview paths.
