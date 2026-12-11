# Job A: Telugu audio. Read COMMON.md first.

Method = the Darwaza Telugu dub made today: read `projects/reel14-darwaza-te/` (`JOB1-BRIEF.md`, `REPORT-JOB1.md`,
`build_dub.py`, `check_dub.py`, `voice/DIRECTIONS.md`, `voice/` tts script, `script-te-roman.txt`) and reuse its scripts.
Skills: `reel-script`, `sound-mix`. Memories: steady-tone-in-scene, voice-direction, no-whisper-for-emotion,
emotion-in-script, reel13-burnt-tiffin.

1. Pull `media/final/poora-final.mp4`, `media/full/FULL-mix.wav`, `media/half1/` mix and stems, `media/half2/` mix and stems,
   the approved voice takes. Read HI `sound/half1/build_half1.py`, `sound/half2/build_half2.py`, `S456-DECISIONS.md`,
   `S3-PLAN.md`, HANDOFF. Prove the bed: half1 + half2 stems joined null against poora-final's own audio (music, fx, amb
   without voice = bed). Check the amb and fx stems for baked Hindi words (Darwaza had one line in its scene stem).
2. Slots from the POSTED audio (Whisper on the voice stems): `slots.md`, `lines.json`: start, end, speaker, Hindi roman,
   free room after, on camera. Laughs, sobs, breaths, gasps stay from the Hindi (wordless).
3. Telugu script (`script-te.txt`, `script-te-roman.txt` with Hindi | Telugu roman | English | slot): how poor Telugu school
   kids and a Telugu mother really talk at home, never textbook: rey / ra between boys, the boy says Amma, she says Naannaa /
   kanna; the bully smug, not a cartoon villain. Keep every meaning and callback: the burnt food, "there is something
   different today", "it does not taste burnt any more", thank you Amma, "you cannot even see, and still you try so hard".
   Never hint at her blindness earlier than the Hindi does. Prefer roti / chapati words a Telugu family would use for what is
   drawn (parathas and aloo in a steel tiffin). Write to the slot length; mouths WILL be re-timed, so natural speech
   beats matching vowels, but each line must stay inside its shot. Back-translate and fix literal lines.
4. `voice/DIRECTIONS.md` first (per line: feels, hides, delivery; one tone per character per scene), matching the APPROVED
   Hindi acting: boy sad, low, holding back (cheerful = wrong; Scene 6 in Scene 1's tone); bully calm smug with one or two
   words punched (not polite); Maa a steady warm middle tone; the boy hiding it in Scene 3 sounds calm.
   Voices: cast.json keys LEADKID, BULLY, KIDTWO, MUMMY (check `brand/voice/cast.json`). Eleven v4 Text to Dialogue, te,
   stability 0.0, 3 takes per scene, one request at a time. **Credit cap 4,000**; stop at it. Pick by Whisper te + pitch,
   energy and pauses against the Hindi take of the same line.
5. Mix: each line keeps its Hindi line's level (within 1 dB) and room / distance treatment; music and ducking as posted;
   about -14.7 LUFS, true peak under -1 dBTP, exact same duration. Files as in COMMON.md, then `audio/READY`.
6. Checks: Whisper te per line, no Hindi left, no clipped words, no line over a cut unless the Hindi did.

`REPORT-A.md`: credits, the full line table (Hindi | Telugu roman | English | start, end), unsure takes, anything that did
not fit. Say it is by proxy (you cannot hear). Reply with only its path.
