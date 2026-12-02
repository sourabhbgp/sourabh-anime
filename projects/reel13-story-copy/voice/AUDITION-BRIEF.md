# Voice audition: reel 13 Scene 1 (worker brief)

You are a worker agent. Never call the advisor; if stuck, write what blocked you in your report and stop.
ElevenLabs is for VOICES ONLY (never sound effects or music). No em-dashes anywhere.

## Read first
- `.claude/skills/reel/SKILL.md` step 4 (how takes are made), `brand/voice/README.md`, `brand/voice/cast.json`
  (the BOY entry shows how a child voice was measured), `docs/research/character-voices.md`,
  `scripts/eleven_dialogue.py --help`.
- The scene: `projects/reel13-story-copy/scene1.html` (lines and pictures), reference voices for feeling:
  `projects/reel13-story-copy/ref/stems/htdemucs/audio44/vocals.wav` (0:00 to 0:20) and `ref/transcript_vocals.txt`.

## Roles to cast (new characters, Hindi, romanized lines)
1. **SON**: the lead as a boy of about 11. Quiet, plain, hurt but loyal; Sourabh 2026-12-01: he is 10 to 12, so the voice must clearly sound 10 to 12 (not 7, not a teen with a breaking voice, not an
   adult doing a kid). Lines: "Mummy ne banaya hai." / "Sach mein achha hai."
2. **BULLY**: a bigger boy of about 12, confident, teasing, a bit lazy-smug (the reference bully is calm and
   sly, not shouting). Lines: "Abey... tera khaana jala hua kyun hai?" / "Toh teri mummy ka khaana bahut bekaar
   hoga." plus a big laugh after it (a voiced laugh in the take is fine; no SFX from ElevenLabs).
3. The class laughter and murmur are NOT ElevenLabs: just note free sources to use later.

## Do
1. Check the ElevenLabs credit balance first and record it; keep the whole audition small (aim under 10% of the
   remaining credits). Report credits used.
2. Search the ElevenLabs voice library for Hindi child or young teen voices (boy-like). Shortlist 3 for SON and 3
   for BULLY; SON and BULLY must be clearly different from each other and from MUMMY, BETA, BOY in cast.json.
3. Render each candidate's lines (Eleven v4 via the repo's scripts, settings as cast.json). Measure median pitch
   and formants like the BOY entry; run Whisper to confirm the words are heard.
4. Make `projects/reel13-story-copy/voice/audition.html`: one row per candidate with an audio player per line,
   pitch/formant numbers and one plain sentence on how it sounds; your recommendation marked. Open nothing in the
   browser; just write the file.
5. Report in `projects/reel13-story-copy/voice/AUDITION-REPORT.md` (short): credits before and after, the
   shortlist, your pick per role and why. Do NOT write to cast.json: Sourabh picks by ear.
Then reply with one line: the page path and your picks.
