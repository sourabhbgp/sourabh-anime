# Brief: Scene 2 complete audio (Thoda Waqt, next morning with Mother)

Worker agent. Never call the advisor; if stuck, write what blocks you and stop. Branch `reel/10-thoda-waqt`. Do not
commit. Load before the matching work: `reel` (section 4 Voice), `reel-sound`, `sound-ambience`, `sound-mix`.

## Goal

The COMPLETE audio of Scene 2 as one file on a local listening page, for Sourabh to approve (complete audio only,
never samples). The picture timing follows this audio, so it carries the real pauses and holds.

## Read first

- `script.md` Scene 2 (Hindi and English), `board/S2-SECTIONS.md` sections "Motion, timing and sound per cut (C)" and
  "Join audit (C)", `board/konte-S2-full.json` (each cut's `sound` field), `board/S2-CAMERAS.md` (where the door,
  window and bed are: the room's sound comes from that layout).
- How Scene 1 was done and approved: `audio/S1/FINAL.md`, `audio/S1/mix_s1.py`, `audio/S1/timing.json`, and
  `LEARNINGS.md` "Audio (Scene 1, FINAL)". Reuse that pipeline; same loudness and gates.

## Lines and performances

- **Mother, the only line: "Raat bhar soya nahi?"** Voice = cast key `MUMMY` (Kahani) in `brand/voice/cast.json`
  (she is film 02's Mummy, 40 to 45). Soft, a little worried, gentle; from the doorway (the room's small echo, a bit
  off-mic), NOT a whisper. She never cries. Valid v3 mood tag and pace; 3 or 4 takes, pick by ear-proxy (pitch,
  clarity) and keep the others in `takes/` for Sourabh. ElevenLabs is for voices ONLY.
- **Him: no words.** One breath in through the nose, held (S2-12); one swallow (S2-15); at the end (S2-16) as his
  head goes to her shoulder: a small muffled, held-in catch into her shoulder, at most one or two, short. He is
  strong: no sob, no wail, no tremble in a voice. Use Scene 1's approved breath/cry material if it fits
  (`audio/S1/breath`, `voice/cry.wav`, same voice Chinku) so he sounds like the same person.

## Sound (free sources only: Freesound CC0/CC BY, Wikimedia Commons, Sonniss GDC; generic User-Agent; `CREDITS.md`)

- The rain from Scene 1 runs across the hard match cut, then is heard from INSIDE the room: softer, duller, through
  the window on picture left; never a looped hum, varied (memory: no hum beds). Cool, quiet early morning.
- Her approach: bare steps and bangles outside the shut door from about 2.4 s, stopping at the door (the cue); the
  latch click, a slow hinge as the door opens halfway; later the door fully open, one bangle click; her bare steps in;
  the bed creaks as she sits; two seconds of nothing; one bangle as her hand lifts; cloth as he folds into her; her
  breath. Nothing else. No comic or loud sounds; small and close.
- Music: the reel is one continuous score (memory: smooth music). Scene 1's track (Snehithane reprise, `audio/S1/`,
  licence still open) rings out into the first 5 s of Scene 2. Make two versions: A = that ring-out only, then no
  music (rain, room and breath carry it); B = the same track continued softly under Scene 2 from a suitable later
  passage, rising a little only at the head-on-shoulder moment (S2-16, an emotional swell, never a hit). Sourabh picks.

## Timing (about 29 to 31 s; S2-SECTIONS.md is the plan, your audio sets the real times)

Match cut in at 0.0; steps stop outside the door ~3.7; latch ~4.4; her line ~5.7 to 7.1; no answer to ~8.0; his turn
~8.2; his held breath ~10.2; swallow ~11.8; her face ~12.8; door fully open ~14.1; first step ~14.6; she sits ~16.7;
silence; hand lifts ~19.1; his fingers let go ~20.1; then S2-15 and S2-16 to the end with a 4 to 5 s settled hold.

## Output and gates

- `audio/S2/`: takes, sound layers, `CREDITS.md`, `mix_s2.py`, `timing.json` (line start/end + every beat marker
  above), `S2-FINAL-A.wav/.mp3` and `S2-FINAL-B.wav/.mp3`, and `S1S2-join-A.mp3` / `-B.mp3` (last 8 s of Scene 1's
  final audio into Scene 2) so the join can be heard.
- Listening page `audio/S2/listen.html` served with `scripts/serve_listen.py` (seekable); line text in Latin Hinglish.
- Gates: no clicks at edges, no dropouts (`scripts/dropout_scan.py`), loudness to the sound-mix target and level with
  Scene 1, phone and mono check, her line never buried.
- Report in 5 lines: length, line timing, take chosen and why, credits, anything unsure. Then stop.

## Added (Sourabh, 2026-11-16): it is DAY, time has passed, and the cut is a hard match cut

- Scene 2 happens the NEXT MORNING in daylight, not at night. The sound must say "hours have passed": the heavy night
  downpour of Scene 1 is over; now a lighter, steadier morning rain or drizzle heard from inside through the window
  (picture left), with soft daytime life under it at a distance (e.g. a far scooter, a bird in a pause in the rain,
  a far pressure-cooker whistle or a neighbour's tap; pick one or two, faint, Bengaluru residential lane). No night
  sounds (no crickets, no frogs, no night silence).
- The transition (script.md, Scene 2 first paragraph): a HARD graphic match cut from his bowed head in the night
  rain to his bowed head indoors in the morning, same position on screen. In sound: Scene 1's outdoor rain stops ON
  the cut (no crossfade of the rain) and the room's morning sound starts on the cut; only Scene 1's music ring-out
  carries across it (version A fades it in the first 5 s). The change of rain from loud outdoor night to soft indoor
  morning IS the time jump: make it clearly heard in `S1S2-join-*.mp3`.
- Sharpened (Sourabh picked the light, 2026-11-16): the breakup was at 2 to 3 am, he sat up all night, now about 6 to
  7 am; the rain is ALMOST OVER: a light drizzle and drips (eaves, a gutter, leaves) heard through the window, soft
  early sun outside. So the morning sound is mostly drips and a thin drizzle, with the faint day life under it.
