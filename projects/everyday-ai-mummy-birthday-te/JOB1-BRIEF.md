# Job 1: Telugu dub of "Mummy ka Birthday" part 1: feasibility, line slots, Telugu script draft

You are a worker agent. Never call the advisor. If stuck, write what blocks you in REPORT-JOB1.md and stop.
Repo rules: `CLAUDE.md` (no em-dashes anywhere, nothing private, every AI feature real, free tools).
Branch `reel/14-telugu-dub` (already checked out). Write only inside `projects/everyday-ai-mummy-birthday-te/`.
Never write into `projects/everyday-ai-mummy-birthday-hi/` except what `media.py pull` restores there.

## What we are making
A Telugu DUB of the posted reel 4 part 1 (`projects/everyday-ai-mummy-birthday-hi/out/final-instagram-c.mp4`,
9:16, 5.9M views). Same picture, same music and room sound; only the voices change to Telugu. The picture and
the lip flap are locked to the Hindi timings, so every Telugu line must fit the Hindi line's time slot.

## Steps
1. Pull ONLY these from HF (about 250 MB; do not pull the whole project):
   `out/final-instagram-c.mp4`, `out/final-instagram-b.mp4`, `video-v9c/hook/*` (hook.wav, her-voice.wav and the
   hook build files), `video-v9b/mix/*`, `video-v9b/voice/*`, `media/mix/*`, `media/voice/part1/*`.
   Read `scripts/media.py` for a single-file pull; if it has none, use `hf download` for the listed paths from the
   dataset `sourabhbgp1994/sourabh-anime-media` (paths as in that project's MEDIA.json).
2. Trace how the posted audio was built: `video-v9c/join-c.sh` (hook 13.90 s + version B), `video-v9b/join-b.sh`,
   `assemble-b.py`, `assembly-b.json`, `PLAN.md`. Answer: can we get a VOICE-FREE bed (music + foley + room) for
   the whole 2 min? Check specifically whether any Hindi voice is baked into a non-voice stem: the hook's own voice
   (her-voice.wav / hook.wav), the S7 grey-flash echoes ("kaisi lag rahi hoon", "kaju katli bhi laayi hoon",
   "dimaag kha rahi ho"), the Neha voice note, the Ask Maps reply. Prove it: rebuild bed + Hindi voice and null-test
   (or loudness-compare) against the posted audio.
3. Line slots: a table of every spoken line in the posted reel (hook included) with start, end, length in seconds,
   speaker, Hindi roman text, and the free room after it (silence before the next line). Source: the timing/assembly
   files, confirmed by Whisper or loudness on the posted audio.
4. Telugu script draft (load the `reel-script` skill first for tone): plain spoken Telugu as a Telugu family at home
   talks (natural kinship words: Amma, Nanna, Akka, Annayya as fits; the son calls her Amma), never textbook Telugu.
   Same meaning, same emotion, each line sized to its slot (Telugu runs longer: write shorter, never plan to stretch
   audio). Localize what is spoken only where needed and it does not contradict the picture (Hyderabad has a Birla
   Mandir; sweets; kheer may stay or become payasam if the picture allows). Numbers shown on screen ("21 min") stay
   true. Format per line: `[SPEAKER, mood, pace] telugu-in-roman | Telugu script | English gloss | slot s | est s`.
   Write `script-te.txt` (Telugu script, same format as the Hindi `script-hi.txt`) and `script-te-roman.txt`.
5. On-screen text list: every Hindi or Hinglish text in the picture (stickers, phone wishes, cards, the CTA, the
   hook's text) with time, and whether it is code-drawn (cheap to change) or baked into art.
6. Ask Maps check (research only, no logins, no posting): does Google Maps "Ask Maps" / Gemini in Maps accept a
   Telugu voice question and answer in Telugu in India today? Cite sources. If not provable, say so plainly.
7. A local page `review.html` in the project folder: the line table (Hindi roman | Telugu roman | Telugu | English |
   slot | estimate), the on-screen text list, the bed verdict, the Ask Maps verdict. Serve it with
   `scripts/serve_listen.py` if it fits, and give the URL.

## Report
`REPORT-JOB1.md`: bed verdict with proof, slot table path, script paths, lines that do not fit their slot and your
fix, on-screen text list, Ask Maps verdict with sources, open risks. Keep it short. Do NOT generate any voice
(ElevenLabs is the next job, after Sourabh approves the Telugu text). Do not commit.
