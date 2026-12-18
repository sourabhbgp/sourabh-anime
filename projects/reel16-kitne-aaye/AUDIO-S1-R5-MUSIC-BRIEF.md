# Reel 16: background music for hook + scene 1 (three options)

You are a worker agent: never call the advisor, start no other agents; if stuck, write it down and stop. Work only in `projects/reel16-kitne-aaye/sound/music/` (new). Overwrite nothing, commit nothing, post nothing.
Load the skills `reel-sound`, `sound-mix`, `sound-ambience`. Read `script/script-v4.txt` (the whole story and the SAFETY block, binding), `director/PLAN-S1-R2.md` (his feeling, the holds), `sound/s1/REPORT-R2.md`, `REPORT-R3.md`, `mix_s1_r3.py`,
`docs/research/music-for-emotion.md`, `.claude/skills/reel-sound/sad-emotion-sound.md` if it exists, else `docs/research/sound-learning/`.

## Why
Sourabh on `video/s1r2/hook-plus-s1-r4.mp4`, 2026-12-16: "add a proper background music ... background music is very important. Add a very important sadness ... that is missing ... how much, where should it start and everything."
His word replaces the plan's "no music until 21.70". The five single piano notes go out; a real piece of music comes in.

## The music
- The sadness the viewer feels and the family does not know about: warm, intimate, aching. Solo piano, solo violin or cello, soft strings, guitar, bansuri: any country, choose by feeling. A melody people remember, because the same theme must come back in
  scenes 4, 6 and 8 of this 1:53 reel. Check that the piece has enough quiet and enough open parts for that, and name them with their times.
- Never: drums, percussion, brass, a big orchestra hit, a horror or thriller tone, a low warning drone, a heartbeat, a trailer swell, a cheerful tune, vocals with words.
- Free for Instagram AND YouTube: CC0, public domain recording, or CC BY (Kevin MacLeod, Scott Buckley, Musopen, Commons, others). Read the licence on the source page itself. No NC, no ND, no "free for personal use", no ElevenLabs music.
  Not used in any earlier reel: check `projects/*/publish*.md`, `*/CAPTION.md`, `*/sound/**/CREDITS.md` and `MEDIA.json` names. Known used: Sad Trio, Unraveling, Heartwarming, At Rest, In This Moment, Simple Duet, Fluffing a Duck, the Prithoo bansuri.
- Listen by measuring: screen about 15 to 20 candidates (onsets, percussive share, loudness curve, key, an audio tagger for mood and instruments), shortlist 3 that differ clearly in instrument and character.

## Where and how much (orchestrator's decision; film time of r4)
| Film time | Story | Music |
|---|---|---|
| 0.00 to 4.00 | the approved hook | none. The silence there is wanted; the hook stays sample for sample |
| 4.00 | we leave the phone and go 100 days back | **starts here**, its first note, quiet and alone; no long fade-in from nothing |
| 5.60 to 11.33 | joy, the 82, the joke | low under the words, 15 to 18 dB under the voices. It already knows; it does not join the fun |
| 11.50 to 15.20 | **the fall**: the laugh goes far, his eyes on the 82 | comes up in the gap over about 1.5 s, the melody phrase lands here: first emotional moment, about 8 dB under voice level |
| 15.25 to 20.80 | sister, the bat, Papa | low again |
| 20.80 to 22.10 | his empty hands | up: second moment |
| 22.10 to 28.00 | almirah, "Sau din", "kisi ko dena mat" | low; no new loud note on his last line |
| 28.00 to 29.60 | his smile goes | up and open, the strongest of the three but still intimate, and runs on past the end (deliver 4 s of tail for scene 2) |
- It is lowered, never dropped: no hole, no near silence, no jump between these parts. Slow smooth gain moves (1 to 3 s), no pumping. Cut or shift the piece so that its own phrases fall on the three moments; edits on beats, inaudible.
- A phone speaker must still carry the melody in the three moments: check with a 300 Hz to 8 kHz mono version, not only full range.
- Voices, effects and room stay as in `sound/s1/hook-plus-s1-r3.wav`, only the old piano stem leaves. Every word stays clear: transcribe the full and the phone version. Loudness about -14 LUFS, true peak at or under -1.5 dBTP.
- The picture between 4.0 and 6.6 will get about 1 s longer soon. Keep all times in one cue file (`cues.json`) read by one build script, so that a shift is one number.

## Deliver
1. `sound/music/opt-1.wav`, `opt-2.wav`, `opt-3.wav` (whole 29.6 s) and each one under the picture: `sound/music/opt-1.mp4` to `opt-3.mp4` (copy the video stream of r4). Also the music-only stems with tail.
2. `sound/music/listen.html`: the three videos, one plain line each on how it feels, your pick first, and r4 as it was at the bottom for comparison. No em-dashes.
3. `sound/music/CREDITS.md`: title, author, page URL, licence, the exact credit line.
4. `sound/music/REPORT.md` LAST, at most 25 lines: the three pieces, why, your pick and why, measured levels per row of the table above, parts of each piece for scenes 4, 6 and 8, the weak spots, what nobody has heard by ear. Then reply with the path only.
