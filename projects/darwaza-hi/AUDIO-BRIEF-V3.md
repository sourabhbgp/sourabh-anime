# Brief: the complete audio of Darwaza v3 (the whole reel, about 1:58)

Worker agent: never call the advisor; if stuck, write what blocks you and stop. Do not commit.

## Goal
The COMPLETE reel audio, one continuous file on a listening page, for Sourabh to approve (complete audio only, never
samples). Picture follows this timing, so the audio must hold the story's real pauses and holds.

## Read first
- `projects/darwaza-hi/script-roman.txt` (v3, approved: 18 lines, every `# HOLD`, `# BELL`, `# SEE`),
  `STORY-V3.md` (and `STORY-V2.md` up to the fall): section 1 (curve, SLOW and HOLD beats), section 2 (scene times,
  the hard caps), section 5 MUSIC (the bansuri spotting sheet: enters as the taxi leaves, continuous, silent on the
  floor and the call, returns in the days, opens on the naap, one long last note over black).
- `HOOK-3S.md` option A (second by second for 0 to 3 s: bell at 0.00 sharp, "Sourabh?" by 0.55, cut on the shove,
  feet, the box thump breaks "aay...", 0.3 s near silence, the dull knock at 2.72, glasses, body, muffled, bell 2).
- `board/konte.json` and `board/V3-PLAN.md` (cut times), `board/H-FALL-PLAN.md` (sounds of the wall fall).
- What exists and is APPROVED, reuse it: `audio/H/` (take E, bell, room), `audio/S1/` (one dialogue take; his
  sweater line is trimmed: cut "wahan heater hai, jacket hai" inside the take at the pauses, or one new take inside
  the scene if it sounds chopped), `audio/S2/` (all lines and sound). Their mix scripts and CREDITS.
- The music: reel six's bansuri, raga Bhairav alap, by Prithoo (public domain): find the file through
  `projects/everyday-ai-diwali-safai-hi/MEDIA.json` (`media/music/candidates/bansuri-bhairav-alap-E-full.mp3`); if it
  is not on the Mac, pull just that file from HF with huggingface_hub `hf_hub_download` at that MEDIA.json's commit.
  It REPLACES Midvinter everywhere.
- Skills: `reel` (section 4 Voice), `reel-sound`, `sound-ambience`, `sound-sfx-comedy` (timing only; sad reel),
  `sound-mix`. `brand/voice/cast.json`. Memory rules: voices sound their age; no whisper for emotion; the stroke-voice
  rule for her broken "S... Sau..." (short tries cut off, no moaning).

## New voice to record (ElevenLabs, voices only)
- BETA (Chinku, on the phone): "Mummy, aaj shaam ek surprise aa raha hai! Ghar pe hi rehna, haan?" (excited, a voice
  note).
- MUMMY (Kahani, old, tired): "Kahin... khud toh nahi aa raha?" (hope against hope).
- COURIER (a new small male voice from the library, add to cast.json with a why; muffled through the door later):
  "Aunty ji? ... Parcel bahar rakh diya hai!"
- MUMMY (old, injured, on the floor): "[exhales] S... Sau..." (breath, broken first syllables).
- MUMMY (old, changed, her Scene 1 warmth back, bright and unhurried, small real laughs): "Kitne duble ho gaye ho,
  beta." / "[laughs softly] Tumne kaha tha na... aake pehnunga." / "Bajne do, beta. Tum khao." (record these three in
  ONE dialogue take, with gaps for "his" answers).
- Hook: reuse take E; the last "aayi!" is cut to "aay..." by the box thump (try the cut first; a new take only if it
  sounds chopped).

## Sound
The house as the story's "house's sound" ladder: full and alive in S1, a cough and a dead line in S2, a clock and one
steel plate in S3a, bangles again in S3b, a ringtone alone and the clock stopping in the end, her laugh back for a
sweater. The wall fall: toes into the cardboard box and a short scrape, the dull knock of forehead on plaster (felt,
not sharp, never comic), glasses landing, body, then muffled. The phone ring (the Scene 2 ringtone) shivering on wood.
Bells: the same bell everywhere. Free sources only, generic User-Agent, CREDITS.md. No ElevenLabs sound effects.

## Output
`projects/darwaza-hi/audio/V3/`: takes, `timing.json` (reel clock: every line, bell, beat, the SLOW and HOLD spans,
music cues), stems (voice, room, sfx, music), the mix script, `darwaza-v3-mix.wav` + mp3, and `listen.html` (the
whole reel, scene markers, the lines in Latin letters). Respect each scene's hard cap from STORY-V3 (2:05 is the wall);
report every place the real voice ran over its cap. Gates: edges quiet, no dropouts, loudness to target, phone and
mono check, voice never buried, bell tones checked against the bansuri's E (retune if they clash).
Report in under 12 lines with the page path. Then stop. No em-dashes, no Devanagari.
