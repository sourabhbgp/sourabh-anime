# Job 1: Telugu dub of reel 14 "Darwaza" (audio + preview v1)

Worker agent. Never call the advisor. Do the work yourself (no subagents). If blocked, write why in `REPORT-JOB1.md` and
stop. Repo rules: `CLAUDE.md` (no em-dashes anywhere). Branch `dub/telugu` (checked out). Write ONLY inside
`projects/reel14-darwaza-te/`; `projects/reel14-darwaza/` gets nothing except what you pull from HF. Do not touch
`projects/everyday-ai-mummy-birthday-te/`. Do not commit. Post nothing.

## What
Sourabh wants the posted Darwaza reel ("Beta door chala gaya, Maa darwaze pe hi reh gayi") in Telugu, made the same way as our
Telugu dub of Mummy ka Birthday: same picture, music and sound; only the spoken words become Telugu, same cast voices.
Master: `~/Desktop/darwaza-r14p.mp4` (2:13.97, 4019 frames, 30 fps). Check its sha256 against
`projects/reel14-darwaza/MEDIA.json` (`video/r14p/darwaza-r14p.mp4`); never write into it.

## How the last dub was done (read first; on another branch, so use git show)
`git show dub/te-mummy-birthday:projects/everyday-ai-mummy-birthday-te/<file>` for `HANDOFF.md`, `REPORT-JOB3A.md`,
`voice/v2/DIRECTIONS.md`, `voice/tts.py`, `build_dub_v2.py`, `check_dub_v2.py`, `voice/v2/prosody.py`.
Skills to load: `reel-script` (tone), `sound-mix` (mixing). Memories in
`~/.claude/projects/-Users-sourabh-Desktop-sourabh-anime/memory/`: voice-direction, steady-tone-in-scene,
no-whisper-for-emotion, mother-never-adds-guilt, emotion-in-script.

## Steps
1. **Pull only** (from HF, per file; MEDIA.json has the paths and commit; do NOT pull the 10 GB folder):
   `sound/r14n/*.wav`, plus single voice takes only if needed. Text in git: `sound/r13/PERSPECTIVE.md`,
   `sound/r14/mix_r14*.py`, `sound/r14/reel-r14k.json`, `video/r14n/R14N-REPORT.md`, `video/r14m/R14M-REPORT.md`.
2. **Bed proof.** Stems exist: `stems-r14n-voice/music/scene.wav`. Show that voice + music + scene (through the final
   limiter/gain) nulls against r14p's own audio. Bed = music + scene. r14o and r14p did not change sound: verify.
3. **Line slots from the POSTED audio, not from `script-roman.txt`** (that file is out of date: S9 is now "Mummy, office
   mein hoon. Kaisi ho?"; "Rakhti hoon, Beta..." was cut; scenes were trimmed). Whisper on the r14n voice stem.
   Table `slots.md` + `lines.json`: start, end, speaker, Hindi roman, free room after, on camera or off, phone or room
   treatment.
   **Wordless voice sounds stay:** Chhota's giggle, the boys' laughing, Mummy's soft laughs, his sobs and breaths
   are in the voice stem. Keep those windows from the Hindi stem; replace only worded speech.
4. **Telugu script** (`script-te.txt` Telugu, `script-te-roman.txt` with Hindi, roman Telugu, English gloss, slot s):
   plain home Telugu, written to each slot's length (shorten words, never stretch a voice more than about 3 %). Match
   the Hindi's pauses and phrase ends so the mouths still roughly fit. Hold these:
   - The story turns on address: always familiar (nuvvu) to her son and to the boys; at the door in scene 10 she says
     respectful **meeru** to him on purpose, she does not know him. Her "Beta" for the son = Nanna / Kanna; her word for
     the stranger in "Ghar jaiye, Beta, aapki Maa raah dekh rahi hogi" must be what she would say to a stranger's son,
     and still hurt.
   - The bell / finger / scold words repeat exactly across scenes 2, 3, 4, 7, 9, 10 (they are callbacks).
   - He calls her Amma. "Pagal Dadi" = natural Telugu kids' words. "Sourabh": send "Saurabh" to the voice (last dub:
     the only spelling it says right). Mummy never blames.
   Back-check: translate your Telugu to English blind and compare with the Hindi meaning; fix awkward or literal lines.
5. **Directions then voices.** Write `voice/DIRECTIONS.md` first (per line: feels, hides, delivery). ElevenLabs Text to
   Dialogue, eleven_v4, language_code te, stability 0.0 (as last time), key in `.env`. Voices from
   `brand/voice/cast.json`: MUMMY Kahani (age by delivery: 30 quick and bright; 68 slower, softer), BETA Chinku (at 45
   lower, slower), LANEBOY / the Pagal Dadi boy Tinku (check which voice the posted take used). Test one line per voice
   first. One scene per take so the tone stays steady; 2 to 3 takes per scene; one request at a time (the plan 429s on
   parallel). **Credit cap 4,000** (15,281 of 30,189 used before you start); stop at the cap. Pick by Whisper (te) + the
   prosody script.
6. **Mix.** Each Telugu line on its Hindi line's start (or its phrase), with the SAME treatment its Hindi line had (phone
   EQ, behind the door, across the room, pan, reverb) and level within about 1 dB of the Hindi line. Keep music and ducking
   as posted. Master about -14 LUFS, true peak under -1 dBTP, duration identical. `audio/dub-te-v1.wav` + `.json`.
7. **Check.** Whisper te on every line; no Hindi word left (dub minus bed silent outside Telugu windows and the kept
   wordless windows); no clipped word starts or ends; no line across a scene cut unless the Hindi did.
8. **Preview v1:** mux onto the r14p picture unchanged (`-c:v copy`): `out/darwaza-te-v1.mp4` and copy to
   `~/Desktop/Darwaza Telugu v1.mp4` (never overwrite an existing file). 4019 frames, same duration.
9. **Mouth list only, change no picture:** `MOUTHS.md`: every talking shot, frames, how far the Telugu misses the
   Hindi mouths (talking with closed mouth, mouth moving in silence), worst first, and how each could be fixed
   (`reviews/r14p`, `video/r14o/build`, `video/r14p/build` are the mouth tools used). Also list any Hindi text visible
   in the picture.

Heavy jobs (whisper, encode): one at a time, the Mac has 16 GB.

## Report
`REPORT-JOB1.md`, 12 short lines first: preview path, duration, credits used, the full line table (Hindi roman | Telugu
roman | English), any line that did not fit, takes you are unsure of, the 3 worst mouth shots. You cannot listen: say what
was checked by proxy only. Then stop and reply with only the report path.
