# Audio notes: Chhota Sourabh ep 01 "Ghar Ka Naya Boss" (2026-11-27)

## What is here
- `A-bholu.wav` / `B-mini.wav` (and `.mp3` for the page): complete mixes, 49.7 s and 50.0 s, -14.1/-14.2 LUFS,
  true peak -2.0 dBTP. Identical except the boy's voice: Papa and Mummy are the same takes in both.
- `timing.json`: the animation's timing master (both versions: beats with word times, the 19 shots, SFX cues, music
  in/out). `timing-A.json`, `timing-B.json` are the same per version.
- `heard.txt`: every line, dry Whisper and Whisper on the final mix through a phone filter.
- Rebuild: `../../../../.venv-voice/bin/python tools/build.py A|B`, then `tools/qa.py A|B`.
- Scripts: `../script-hi.txt`, `../script-roman.txt` (his lines unchanged; moods, paces, HOLDs).
  `take-script.txt` = the script plus a throwaway Mummy guard line at the end (cut off).

## What I did
1. One Text to Dialogue take of the whole episode per version (`A/take1.mp3`, `B/take1.mp3`), split with `split_take.py`.
2. Fixes inside their scene, never the whole take:
   - Papa was 2.1 s; re-taken in the day opening with "quickly, heading out the door" (`fix/day-open-1`): 1.7 s,
     used in both versions.
   - B's night: "Mummy..." was too short and breathy (Whisper heard only "M"), "Raat mein" was heard as "rad mein ...
     bosu". Three more night-scene takes; the 4th (`fix/night-B-4`) is used for all three of B's night lines.
   - Mummy: A's "Kya hua boss?" and B's "Lekin ... ho na?" (cleanest of each) are used in both versions.
3. The timeline follows his shot table, stretched to the real lines; the boss line is played 6% faster (3.4 to 3.2 s).
4. Day: faint fan room tone, mynas and sparrows through the window, far traffic, one far scooter in the long silent
   stretch; all dip 3 dB under lines and drift slowly (never a loop). Hand Trolley enters on the sunglasses reveal with
   a small glint, 16 to 21 dB under every line, about 9 dB under in long gaps. Chair slide, phone down, biscuit plate,
   each in a gap. Music gone on the hard cut to night (2-frame crossfade, no fade-out).
5. Night: far crickets, a quiet room tone with a far hum, a hall clock; cloth rustles for the step and retreat (no
   footsteps) and for Mummy coming to the doorway. A slightly bigger room on the voices. After "Raat mein aap boss ho"
   the soft piano of "Reunited" comes in under the hand grip and everything fades over the last 2.5 s.

## Checks (numbers)
- Whisper on the final mix through a phone filter: every line 0.89 to 1.00, except "Bathroom ... chalo na" (0.65,
  only because the script writes Bathroom in Latin) and B's "Mummy..." (0.53 through the phone filter, 0.91 dry;
  Whisper in English hears "Mommy?").
- Speech 16 to 21 dB over the music under every day line; beds 23 to 33 dB under speech; in the gaps the music sits
  15 to 22 dB over the bed in the 300 Hz to 4 kHz band, so it is heard. Max short-term loudness -11.1 LUFS.
- No SFX on a word (all cues checked against the word times).

## Weak, honestly
- **Not heard by a human yet.** All checks are Whisper and meters; nobody has listened to the delivery. Judge by ear:
  is the boss line cute-confident, are the imitating-Mummy lines stern-cute, is "Mummy..." small and scared enough.
- **The hook is 5.7 s, not 3 s.** Papa 1.7 s plus the boss line 3.2 s plus the feet insert. His table gives the boss
  line 2.1 s; a natural 4-year-old read of it is over 3 s. Faster would sound adult.
- **Total ~50 s**, top of the 40 to 50 range: his silent beats (eyebrow, slide off chair, sofa, finger, smile, corridor,
  feet) add up to about 14 s. If it feels slow, shot 04 to 07 (5.5 s with no line) is the place to cut.
- Kahani (cast Mummy) is "deep, calm" by design; at about 30 and teasing, she may sound a little older and softer than
  playful. Not changed: the cast is fixed.
- Version B's three night lines come from a different take than its day lines: same voice and settings, but listen for
  a change in closeness at the night cut (it is also a scene change, which hides it).
- Hand Trolley is jaunty; under a 4-year-old's bossiness it should read as comedy, but it is a matter of taste.
- The scooter pass and traffic are "outside through the wall" with no window seen; keep them only if the living room
  has a window in the art.

## Credits used (ElevenLabs)
About 2,020 characters: two full takes (509 each), one day-opening retake (153), three B night retakes (273, 273, 300).
