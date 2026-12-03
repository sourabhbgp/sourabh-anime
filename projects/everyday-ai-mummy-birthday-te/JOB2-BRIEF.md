# Job 2: record the Telugu voices and build the COMPLETE dub audio

You are a worker agent. Never call the advisor. If stuck, write what blocks you in REPORT-JOB2.md and stop.
Repo rules: `CLAUDE.md`. Branch `reel/14-telugu-dub`. Write only inside `projects/everyday-ai-mummy-birthday-te/`.
Read first: `REPORT-JOB1.md`, `slots.md`, `lines.json`, `script-te.txt`, `bed/build_bed.py`, the `reel` skill step 4
(voice), `brand/voice/README.md`, `brand/voice/cast.json`, `scripts/eleven_dialogue.py`, `scripts/split_take.py`.

Sourabh said go (2026-12-03): record now, he judges by ear (he does not read Telugu). Defaults he accepted:
Ask Maps lines in simple English (her other lines Telugu), place Lakdikapul, the same cast voices as the Hindi reel
(Neha: pick a fitting young female voice from the cast or ElevenLabs library, note it).

## Budget
ElevenLabs credits: check the balance first (API). Cap for this job: 3,000 credits. Report the balance before and after.
At 2,100 used, stop and report. Voices only, never SFX or music.

## Steps
1. One short Telugu test line per cast voice on Eleven v3 (confirm the model accepts Telugu; check the language code
   the script sends). Transcribe back (Whisper in `.venv-voice` if present; if no Whisper, install a small model only
   if under ~500 MB, else use loudness + your own listen-by-transcript via any free local ASR). A voice that clearly
   cannot speak Telugu: say so in the report and pick the closest ElevenLabs voice of the same age and sex.
2. Record scene by scene with Text to Dialogue (one request per scene, natural hand-offs, moods from the Hindi script),
   2 takes per scene where it is cheap. Lines whose words must be cut out later for the hook and the echoes (02, 07,
   09, 10 per REPORT-JOB1 risk 4) need clean gaps around those words.
3. Split into beats, then place each beat in its Hindi slot on the posted timeline (`lines.json`). A beat longer than
   its slot: retake that line inside its scene (shorter wording only if 2 retakes fail; log the new wording). Never
   time-stretch more than 5 %. Hook and echo pieces are cut from the Telugu takes, treated like the Hindi ones were
   (`hook/audio.py`, `assemble-b.py` echo()).
4. Level each Telugu beat to its Hindi beat (LUFS per beat, ebur128).
5. Mix: `b_mix()` in `bed/build_bed.py` with the Telugu voice track in place of `voice-full-b.wav` (music ducks on the
   Telugu track), hook part the same way, joined at 13.90 s like `join-c.sh`. Output `audio/dub-te-v1.wav` and
   `.mp3`, same length as the posted reel. Loudness close to the posted audio's.
6. Self-check: every line audible over the music, no beat clipped at its edges, no Hindi left anywhere (compare against
   the bed), nothing overlaps a cut it should not (09 is cut off by his shout by design).
7. Update `review.html`: the complete Telugu dub audio at the top (one player, whole reel), then per-line players with
   Hindi roman / Telugu roman / English. Keep the bed player lower down. Server: `scripts/serve_listen.py` is already
   serving this folder on port 8770.

## Report
`REPORT-JOB2.md`: credits before/after, voices used (Neha's pick), lines retaken or reworded, lines that are still
tight, anything that sounds off to you in the transcripts. Short. No video work. Do not commit.
