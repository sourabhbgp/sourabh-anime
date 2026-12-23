**Verdict:** r2 is ready for Sourabh to hear (`listen-r2.html`). It passes every measured check, but nobody has heard it by ear.
**Length:** 22.80 s, 684 frames at 30 fps (plan: 22.77 s, 683 frames).
**Take:** 3 of 3, all seven phrases from one take. 362 credits for the three takes by the account counter (limit 600).
**Music:** "Clear Air", Kevin MacLeod, CC BY 4.0. It won on shape, not on Earshot's score: single guitar notes, then a fuller section with soft piano on a downbeat, sparse bars where he invites us, and a true last chord.
**Worst weakness:** the music is an edit of four pieces of one track, the last two lowered a semitone and all sped up to about 80 BPM. It measures clean and in one key, but whether it sounds natural needs an ear.

## What no one has judged by ear
Everything here was measured or read by software. Not judged: whether the take sounds warm and natural, whether the music edit feels like one piece, whether "Clear Air" is the right mood, whether the opening reads as doorbell, trip and fall, and how it sounds on a real phone.

## Voice
- Whisper heard all the words of all seven phrases, in the full mix and in a phone-band version. (It writes "ye" as "yh" in some runs; the sound is there.)
- Why take 3: it fits the plan's length without cutting inside a line (12.0 s of speech; take 2 has 12.8), its lines are the closest in loudness (2.2 dB apart; the others 2.7 and 3.7), and it has a real small breath out after "Arre, aap!". Take 1 is the runner-up.
- "Link bio mein" is much lower in pitch than "Aap bhi bana sakte ho" (114 against 198 Hz). The director asked for level and falling; listen that it does not sound flat.
- The pauses are placed in the mix to the director's lengths. The take's own gaps were mostly shorter.

## Pauses (director's plan in brackets)
| Pause | Length |
|---|---|
| he senses us | 0.55 (0.55) |
| he finds us | 0.50 (0.50) |
| he takes us in, breath | 0.90 (0.90) |
| a thought, opens the site | 0.83 (0.90) |
| he shows it | 0.61 (0.65) |
| he turns it to us | 0.73 (0.75) |
| it sinks in | 0.40 (0.45) |
| the link lands | 0.75 (0.80) |
| last look | 0.13 (0.20) |

## Mix (all times in `timing-r2.json`)
| Reel time | What |
|---|---|
| 0 | fresh doorbell; foot 0.23, trip 0.47, gasp 0.77, thud 1.00 (loudest film sound, by 3.5 dB). Her cut words are gone, rebuilt from the stems |
| 1.5 to 2.6 | film narrows to desk speakers, rain and room come in |
| 3.40 | space bar, film stops dead; chair 3.95 |
| 6.35 | music enters with one guitar note |
| 10.62 | soft key, our website opens |
| 12.41 | **the lift:** fuller guitar and soft piano |
| 16.2 to 19.2 | music thins for "Aap bhi bana sakte ho. Link bio mein." |
| 19.19 | music answers |
| 21.67 | last chord as the goodbye ends; chair 21.80 |
| 22.50 | space bar, silence, frame 0 follows |

## Checks
| Check | Result |
|---|---|
| Loudness, true peak | -14.0 LUFS, -1.9 dB (mp3 the same); loudest 3 s: -12.5 LUFS |
| Phone band, voice over everything else | 19 dB or more on every line; worst 0.2 s: 10.7 dB (in line 2) |
| Music in the gaps, against his voice | 10 to 12 dB below in the four main gaps, 7 to 11 dB above the rain. r1 had 12 to 15 below, and none after "Arre, aap!" |
| Music under his lines | 14 to 16 dB below; 18 under "Aap bhi bana sakte ho". **Slightly louder than planned** (15 to 18, and about 20) |
| Music dips | worst 4.2 dB, at the planned thin part |
| Joins and loop | no clicks at voice cuts, music joins or loop. The one spike, at 3.40, is the key tap. Rain and music are gone before the last frame |
| Bus limiter | takes at most 1.7 dB (r1: at least 3.7) |
| Earshot | no dead stretch: its only gap is the planned 0.4 s before the loop. Quietest half second 4.6 s, rain only before "Arre, aap!". Picture: `earshot-r2.png` |

## Music shortlist
None of these was found in our earlier credits. Earshot ranked the same 13 s of each against the director's description.
| Track | Licence | Why not |
|---|---|---|
| Clear Air (68 BPM, about 80 after the edit) | CC BY 4.0 | **chosen**; Earshot put it 5th of 8, but all the top five are "strong" and close |
| Evening, Kevin MacLeod | CC BY 4.0 | ranked first, but cello and oboe, and it reads as romantic |
| BCO guitar 2021-05-31, brylie (Freesound 573380) | CC BY 4.0 | best mood score, solo nylon guitar; one instrument, so no second one to lift with |
| Midnight Tale, Kevin MacLeod | CC BY 4.0 | lute and guitar over a drone, written as tavern music |
| Somewhere Sunny, Kevin MacLeod | CC BY 4.0 | too busy under words at 109 BPM |
| Windswept, Kevin MacLeod | CC BY 4.0 | reads as sad, and has strings |

## To know
- "Clear Air" is mostly steel-string guitar, not the nylon the director asked for; its second guitar is nylon.
- For the picture: a key tap at 10.62 when the website opens, and Darwaza paused on film frame 17 before the tap at 22.50.
- The caption's music line changed: see `CREDITS.md`.
- Earshot 1.0.0 is installed in `lab/earshot/` (kept out of git), using the models already on this Mac; no model download was needed.
- Build the video from the wav, not the mp3 (an mp3 adds a tiny gap at the loop).

## Files
`mix_r2.py` (about 20 s, rebuilds everything), `check_mix_r2.py`, `make_page_r2.py`, `stems/r2/`, `script-hi-r2.txt` (words), `voice/script-hi-r2-c.txt` (exact text sent for take 3), `script-roman-r2.txt`. r1 is untouched. Nothing committed, nothing opened on his screen.
