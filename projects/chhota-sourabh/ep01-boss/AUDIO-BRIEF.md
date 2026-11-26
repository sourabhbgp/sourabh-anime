# Audio brief: Chhota Sourabh ep 01 "Ghar Ka Naya Boss" (2026-11-26)

Do not call the advisor. You are the audio builder. Goal: the COMPLETE audio of the episode (voices + room sound +
music + SFX, about 40 to 50 s) on a local listening page, for Sourabh to approve before any video work.

## Read first
- `projects/chhota-sourabh/ep01-boss/SCRIPT-SOURABH.md`: HIS script, approved by him. The Hindi lines are FINAL: do not
  change, add or drop a word. Moods and pauses are in it (dialogue section + shot table for timing).
- `.claude/skills/reel/SKILL.md` section 4 (voice), skills `sound-ambience`, `sound-mix`, `sound-sfx-comedy` (load them),
  `brand/voice/README.md`, `brand/voice/cast.json`.

## Voices
- PAPA = cast `PAPA`. MUMMY = cast `MUMMY` (she is about 30 here: playful and fond, never stern; "Kya hua boss?" teasing-warm).
- The boy, about 4: make TWO complete versions, identical except his voice: **A = Bholu** (`5krdMTA5HonvWAlY2vSx`,
  `projects/chhota-sourabh/voice-test/`), **B = Mini** (cast `BOY`). Add a `KID` entry to cast.json only for the run
  (or use a temp cast file); do not change the other cast entries.
- `scripts/eleven_dialogue.py` (one Text to Dialogue request for the whole episode, natural hand-offs), then
  `split_take.py`. Write `script-hi.txt` in our line format (`[SPEAKER, mood, pace] text`, `# HOLD n`, `# LEAD n`) from
  his lines and his moods: boss line confident and cute; phone and biscuit lines imitating Mummy, stern-cute; night
  "Mummy..." hesitant and small; "Bathroom jaana hai... saath chalo na" quiet; the 2 s pause he wrote before
  "Raat mein aap boss ho" (sheepish). Keep `script-roman.txt` in step (romanized).
- Check every beat with Whisper (`heard.txt`): each line heard right, starts and ends in silence. Fix single lines inside
  their scene (2 to 4 tries), never the whole take. ElevenLabs = voices only (no SFX or music from it). Budget about
  3,000 credits total.

## Sound (free sources only: CC0 / CC BY, our repo's libraries first)
- Day (0 to ~23 s): a lived-in Bengaluru home in the afternoon (soft room tone, a far vehicle, birds, a ceiling fan
  can be faint): varied, never a loop. Light playful instrumental under it, ducked under every line; a small comic
  sting on the sunglasses reveal; tiny SFX only in gaps (chair, phone set down, biscuit plate).
- Hard cut to night (~23.5 s): the music drops away; quiet night (crickets far, a fridge hum maybe, a clock), the
  corridor dark. Small hesitant footstep is NOT wanted (no footsteps rule): use a cloth rustle or nothing.
- End (hand grip): a soft warm sound or a gentle music return, no narration. Fade out.
- Mix per `sound-mix`: voices clear on a phone, -14 LUFS integrated, true peak under -1 dB.

## Output
`projects/chhota-sourabh/ep01-boss/audio/`: `A-bholu.wav`, `B-mini.wav` (complete mixes), `timing.json` (beat times,
the animation's timing master), `heard.txt`, `CREDITS.md` (every sound and music source + licence), `NOTES.md` (what
you did, what is weak, honestly). A listening page `audio/listen.html` with both versions, served with
`scripts/serve_listen.py` on a free port (tell me the URL). Hindi only in files, never printed in your terminal
replies. Time box: about 60 minutes. When done reply with one line: the URL.
