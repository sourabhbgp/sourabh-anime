# Brief: the full film audio for Film 02 "Mummy ka Birthday", part 1

You build the COMPLETE audio of the film (voices, room sound, foley, music, mix) for Sourabh's approval. The audio is
final before any picture is built, so its timeline becomes the picture's timeline. Repo root:
/Users/sourabh/Desktop/sourabh-anime. Work only inside `projects/film-02-mummy-birthday/audio/` (read anything).

## Load first

Skills (read fully, follow them): `.claude/skills/reel-sound/SKILL.md`, `sound-ambience`, `sound-mix`,
`sound-sfx-comedy` (for the spotting rules; this film has NO comic sounds). Then:
- `projects/film-02-mummy-birthday/script-roman.txt`: the APPROVED script (lines and order).
- `projects/film-02-mummy-birthday/director/DIRECTOR-PLAN.md` (revision 1): every cut, its length and the sound
  column, the music plan ("one continuous bed"), the post-hook bridge timings. Its timecodes are your starting
  timeline. You may move a cut by up to about 0.5 s where a voice take or a breath needs it; list every change.
- The old reel (the floor): `projects/everyday-ai-mummy-birthday-hi/`: `media/voice/` (approved takes; the line
  timings in `media/voice/part1/assembly.json` index `voice-full.wav`), `video-v9c/hook/` (the posted hook: `hook.wav`,
  `audio.py`, `timeline.json`, `her-voice.wav`), `video-v9b/mix/` (the posted mix scripts), `media/sfx/`,
  `media/music/` (+ `candidates/`), `out/final-instagram-c.mp4` (the posted reel: listen to it).

## Rules

- **Voices: reuse the reel's approved takes** for every line (they are the emotion floor). No ElevenLabs calls. If a
  line truly cannot be cut from the old takes, stop and write it in NOTES.md as a request (do not generate).
- **The hook (0 to 13.90 s) is the posted hook audio** (`hook.wav`, cut at 13.90 s as `join-c.sh` did): same lines,
  stir clinks, held silence with very low simmer, the low swell under the slow-motion fall, the clang and its ring, the
  rewind sound, clock ticks. Rebuild it from `audio.py` only if you need stems; it must sound the same.
- **The narrator opens the morning exactly as posted** (Sourabh: do not change it).
- Splits from the script: S1 "Beta," clean, then "mujhe mandir tak le..." heard muffled from inside his earbud under
  the game (low-pass, small, the game in front). S5: "...gajar ka" on her, "halwa? Aaj toh..." far and small through
  his door; his scold: "Kya hai yaar Mummy!" close in his room, the rest through the doorway on her side. Neha's voice
  note through a phone speaker. S7 echoes grey and soft (his own line louder), then the spoon clang alone with its ring
  (reuse the hook's clang). The S5 spoon fall reuses the hook's swell, clang and ring.
- **Music: one continuous bed for the whole film** (memory "smooth music"): light solo piano theme from S1-01 under the
  narrator through the door beat and the bell; a 2.5 to 3 s equal-power crossfade into the sad bed starting on "Rakh do
  wahin"; the box tap stays dry; the bed then never stops: ducked 15 to 18 dB under speech, ducked deep (not stopped)
  under the post-clang quiet and S6-07's hold and under S7-01's game, rising in the gaps. Mummy's morning theme returns
  at S6-04 as a crossfade inside the bed (her leitmotif), and its first phrase again under the S8 narrator.
- **Tracks: none used in any earlier reel** (check `projects/*/publish*.md` and each project's `media/music/CREDITS.md`;
  reel four used Touching Moments Two, Sad Trio, Hand Trolley). Free CC BY (Kevin MacLeod, Scott Buckley, and similar)
  or tracks already in `candidates/` if unused. Download small mp3s only from the official sites. Write
  `audio/CREDITS.md` with the exact credit lines. If the best sad track is clearly one of reel four's, say so in NOTES
  as a choice for Sourabh instead of using it.
- **Room sound** (memory "no hum beds"): varied, never a looped hum. Morning hall: birds, a far pressure cooker, the
  fan, the clock. Kitchen evening: simmer, steel. His room: the game (our own, no real game audio), keyboard, mouse.
  Night: fan, a far dog, a far scooter. A clock tick where the plan says. The temple bell rings once and carries into S3.
  No footsteps. No comic SFX, pops, dings or stickers anywhere. The tear gets no sound. No notification dings on the
  wishes.
- Door latch, door close (soft), purse, bangles, silk rustle, box tap, steel cover down and up, phone buzz and tap,
  headphones cloth, light switch: small and real, never louder than a line.
- Loudness for YouTube: integrated about -14 LUFS, true peak at or below -1 dBTP, dialogue clear on a phone speaker
  (check a mono, phone-sized playback).

## Output (all in `projects/film-02-mummy-birthday/audio/`)

1. `film-audio-v1.wav` (48 kHz stereo), the whole part 1 to the end of S8's night wide (leave about 2 s of the bed
   tailing out; the ending is not decided).
2. `timeline.json`: every cut id with start and length (seconds) as the audio sets them, and every line's in and out.
   The picture builders will cut to this.
3. `stems/` (voice, room+foley, music) and the scripts that build them, re-runnable.
4. `NOTES.md`: what you did, every timing change from the plan, the tracks and why, anything that sounds weaker than the
   posted reel and how you fixed it, open requests.
5. `listen.html`: a simple page with the full mix and each scene as its own clip.

Work in steps; check your mix by listening to sections (render short excerpts) against the posted reel. No em-dashes in
any text. When the files exist, reply DONE.
