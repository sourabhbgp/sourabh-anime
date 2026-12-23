**Verdict:** r1 is ready for Sourabh to hear (`listen.html`). It passes every measured check, but nobody has heard it by ear: that is his gate.
**Length:** 17.77 s, 533 frames at 30 fps (the voice ends at 16.83; the last 0.57 s is the film coming back for the loop).
**Take:** 2 (runner-up: take 1). 2 of 4 takes used, 159 credits by the account counter (398 characters sent).
**Fall clip:** yes, it reads in 1.5 s. Darwaza r14p, frames 17 to 61 (0.567 to 2.067 s): two steps, the trip, the fall, the thud at 1.00 s, then 0.5 s on her face. Fall and thud are complete.
**Worst weakness:** the very first sound is the end of Mummy's "aa rahi hoon", cut mid-phrase. On a repeat it joins up (the loop ends on its beginning); on the first play it starts abruptly.

## Voice
- Whisper heard every approved word in both takes, in the finished mix, and in a phone-band version of it.
- Why take 2: its last line stays up (median 205 Hz; take 1 sinks to 130 and sounds tired where it should invite), and its lines sit closer in pitch (5.7 semitones apart against 11.5). It is inside the website takes' range (143 to 262 Hz).
- Take 2's "Arre, aap!" was recorded 3 to 4 dB louder than the rest. All lines are levelled: 15.7 to 16.9 dB below full scale in the mix.
- The guard line is cut off. Three pauses inside the take were shortened by 0.1 to 0.2 s; no word was touched.

## Mix (exact times in `timing.json`)
| Reel time | What |
|---|---|
| 0 to 1.5 | film sound only, full |
| 1.5 to 2.6 | film narrows to desk speakers; rain and room fade in |
| 3.60 | space bar, film stops dead; 0.4 s of rain only |
| 4.00 | chair turns; voice from 4.71 |
| 5.9 to end | "Simple Duet"; its first phrase resolves as he finishes |
| 16.86 | chair turns back |
| 17.20 | space bar, the film plays from its own first frame on small speakers and is at full sound exactly at the loop point |

## Checks
| Check | Result |
|---|---|
| Loudness, true peak | -14.1 LUFS, -1.9 dB (mp3 the same); loudest 3 s: -13.1 LUFS |
| Phone band, voice over music | 19.5 dB or more on every line |
| Phone band, voice over rain and room | 23 dB or more |
| Phone band, voice over everything, worst 0.2 s | 10.8 dB |
| Music | no dip over 1.7 dB while he talks |
| Loop | step between last and first sample 0.012, smaller than normal movement around it (0.11); rain and music are gone by then |
| Joins | no clicks at any voice cut, rain entry or music entry. The one spike, at 17.20, is the key tap itself |
| Rain | the first recording read as "coin dropping" to the sound classifier, so I replaced it; the new one reads as rain |

## Decisions to know about
- **Added, not in the brief:** the second space bar tap and the chair turning back. They give the returning film a cause. The picture needs his hand on the key at 17.20, and the screen must show Darwaza from its frame 0 between 17.20 and 17.77.
- For the monitor from 1.5 to 3.6 s the picture is Darwaza 2.067 to 4.167 s. Only the 1.5 s clip is saved here; fetch the film again with `fetch.py`.
- "Simple Duet" was also used in Thoda Waqt. Its credit line is required in the caption: `CREDITS.md`.
- The wav loops exactly. An mp3 adds a tiny gap at the repeat, so build the video from the wav.

## Files
`mix_r1.py` (7 s, rebuilds everything), `check_mix.py`, `stems/` (six, before the limiter), `src/fall-clip.mp4`, `script-hi.txt`, `script-roman.txt`. Nothing committed, nothing opened on his screen.
