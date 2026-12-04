# Reel 14 Darwaza: voice QA (2026-12-04)

I cannot listen. Every verdict here comes from measurement (Whisper large-v3-turbo per beat, Praat pitch, voicing,
HNR, jitter, shimmer, formants, MFCC voice colour, EBU R128, edge and leak checks). Sourabh's ear is the final check.

## What was recorded
- Script: `script-roman.txt` as approved, one ElevenLabs Text to Dialogue take per scene (eleven_v4, stability 0.0,
  the script's moods and inline cues). Scene files: `voice/scenes/`. Recorder: `scripts/take.py`. It uses the
  `/with-timestamps` endpoint, so every line's start and end come from the API, not from Whisper.
- Every scene has 2 takes (scenes 1 and 5: 6 and 4). Auditions: ringleader Riya and Gappu; small boy Pintu and Kavya;
  old Mummy Kahani, Dulari Didi, Aparna and Savitri (scenes 7 and 10, plus Dulari for scenes 1, 6, 8 and 9 for
  version B); Bholu reading the boys' lines as a reference. 40 takes, about 3.2k credits (20.3k of 30.2k left this month).
- Nonverbal lines: the API refuses a tag with no text, so the giggle is `[giggles] ...` and the sobs
  `[crying] ... [sobs] ...`. No words come out (Whisper heard only "vahahah" and "hun hun hun hun").

## Fixed without asking
- **Cut bug (splitter):** the first split snapped some cuts into the stop gap inside the next line's first word
  ("Ach-ha"), leaking about 0.15 s of the next voice onto five line ends (3, 5, 6, 7). Cuts now need a real pause of
  at least 80 ms; all takes re-split; the leak check (`scripts/edges.py`) is clean on every picked beat.
- **Scene 5 "Beta, is saal toh aaoge na?":** both first takes blurred "Beta" (Whisper: "vipayaa", "is saahav"):
  two retakes; take c heard exactly (0.94).
- **Scene 1 ringleader:** six takes in all, looking for more punch; best is take f (see the watch list).
- **Scene 6 small boy:** take a said "hum bhi" for "hum hi"; take b is right (used).
- **Scene 7:** take a slurred "hata li" ("aataale"); take b is clean (0.93).
- **Scene 10 "Mera Beta? Woh toh itna sa hai":** take b slurred "itna sa" ("itanaa aisaa"); that one line comes from
  take a.

## Picks (`voice/picks.json`; version B = `picks-B.json`)
s01 c (ringleader from f), s02 a (giggle from b), s03 a, s04 a, s05 c, s06 b, s07 b, s08 a, s09 a, s10 b (itna sa from a).
Every spoken line: Whisper match 0.83 to 1.00 (lowest: "Daantogi nahi?" 0.83, Whisper drops the n sound; the word is
there). No whispered words: no loud stretch without pitch over 0.15 s inside any picked line except fricatives and the
written laughs and breaths. Heartbreak lines voiced: scene 7 84% voiced, scene 10 "pehchaana" 85%.

## Casting (his ear decides; the page has every option side by side)
- **Old Mummy: by measure, Kahani at 68 does NOT sound older than at 30.** Her 30, 48 and 68 lines all sit at about
  240 to 255 Hz, with the same voice colour (MFCC distance 52 between her 68 and 30 lines, against 170 to 208 to the
  other women) and the same clean tone. So the brief's test fails and I auditioned three older library voices.
  **My pick: Dulari Didi** (the only Hindi library voice tagged old): the same old lines run 5 to 27% slower and 1 to
  5 dB rougher (HNR) than Kahani's, every word heard on her second scene 10 take. Version B is the whole reel with her
  as old Mummy (scenes 1 and 6 to 10). Cost: a different woman's voice from scene 6 on (a cast change, his call).
  Aparna: shakiest tone, softest "aap kaun". Savitri: weakest take (missed words), shown for her voice only.
- **Ringleader (LANEBOY): Riya**, about twice as far from Bholu's voice colour as Gappu on the same line; Gappu is
  lower and rough but closest to Bholu and was misheard ("Pagal dabhee"). Risk: Riya may read a little girlish.
- **Smallest boy (SMALLBOY): Pintu**, farther from Bholu than Kavya. Both keys are now in `brand/voice/cast.json`,
  marked as picked by measure, not yet by his ear.

## Watch list (for his ear)
1. **Mocking punch, scene 1:** the ringleader's "Aa rahi hai! Bhaag, bhaag!" measures stress 11 to 14 dB over six
   takes (the reel-script bar for a mocking line is about 15+). It is laughter all through, which lifts the quiet
   parts, so the measure is weaker here. Scene 8 "Pagal Dadi!" reaches 16.8.
2. **Beta at 45 is not lower than at 25** in scene 9's quick line (232 Hz, as at 25). Scene 10's lines are about 2
   semitones lower (204 Hz). Chinku is locked; if he wants 45 lower, the option is a small formant-kept pitch drop.
3. **"Aa gaya! Mera Beta aa gaya!"** starts on a hard vowel at the very start of its take. No cut by us, but if it
   sounds clipped, it gets a retake with a context line before it.

## Length
Speech alone is 1:45 (the director estimated 1:45). Speech plus the written HOLDs comes to 2:07 before any action. In
`dialogue-full.wav` every written HOLD is kept exactly; my action gaps (the fall, the door, the cab, the bow) are
shrunk, never under 0.25 s, so each scene fits its SCENES.md length where it can. Scenes 1 to 5, 7 and 8 fit
exactly. Scene 6 runs 16.2 s (plan 14), scene 9 16.1 (15), scene 10 34.8 (31), all with no action time left.
**Version A: 2:21.1. Version B (Dulari): 2:26.6.** With real action times the cut film will likely run about
2:30 to 2:40, unless the director's own cuts are used (scene 9's last Mummy line, about 4 s; scene 6's question, about 6 s).

## Levels
Each beat levelled to -19 LUFS (lane boys -17/-18, giggle -21, "...Mummy?" -21, sobs -24), peaks under -1 dBFS.
Whole track: -19.3 LUFS integrated, LRA 6.9 LU (A) and 6.6 LU (B). Phone lines (scenes 4 and 9) are clean; the phone
filter comes in the mix.

## Files
- Page: `voice/listen.html`. Whole reel: `voice/dialogue-full.wav` (A), `voice/dialogue-full-B.wav` (B).
- Pipeline: `media/voice/<beat>.wav` and `media/voice/timing.json` (version A, absolute starts).
- Raw measures: `qa/measures.jsonl`, `qa/split-log.txt`. Scripts: `voice/scripts/` (take, split, measure, timbre,
  edges, join, scene_clips, page). Layout: `voice/layout.json`.
