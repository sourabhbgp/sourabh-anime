# v6-sound: the opening has NO song; the song enters at the pickup (time box 50 minutes)

Read `../PLAN.md`, `../../../V6-BRIEF.md` (point 1), `../../MUSIC-PREVIEW.md`, `../../CHANGES-v5.md` (Sound) first. Load
skills `sound-sfx-comedy`, `sound-mix`. Do not call the advisor, do not start agents. v5's scripts: `final/mix_clean.py`,
`final/mix_preview.py`, `final/v5/sound/v5cues.py`. Write v6 versions in `final/v6/sound/` (do not change the v5 files).

## What to build
1. **Opening (0 to the brush insert): near-silence + close, hyper-real, annoying sounds.** No room bed, no song.
   Snips RIGHT AT HIS EAR (close, dry, bright, clearly louder than v5, the blade slide before each click), a dry tick
   when each clump lands (three featured landings: forehead, eyelid, nose tuft; the nose tuft clearest), a sniff on
   the twitch, a small cloth rustle when his hand pushes under the cape, a breath in and out on the nose close-up,
   the "pff" and a tiny flutter when the tuft hops and a tick when it lands back, one soft thump when the barber's
   palm presses his head back, snips heard a little further off during the barber's face insert. **One beat of TOTAL
   silence (digital zero, no tails) on his give-up hold** (`giveup` .. `giveup_end` in the opening timing). After it,
   the soft snips of 03W and 03c as v5.
2. **Song:** enters at the pickup. Source 64.90 ("aaja") = P (the pickup cut), which gives "paas hamaare" on stroke 1
   and "kaahe ghabraaye" on stroke 3 (PLAN). Soft fade-in on the phrase: start at the bar line 64.53 (11 frames
   before P), about 0.35 s equal-power, so the first thing clearly heard is "aaja" on the cut. Check on the waveform
   that "aaja" really starts at 64.90 +- 0.05 and adjust the offset so the WORD starts on P. Same rules as before:
   rides under the strokes and the knock (120 ms ramps, no pumping), natural equal-power fade over the held last
   "ghabraaye" to silence before the end, interlude hit never heard, cold soft snip near the end almost alone.
3. **Files:** `out/final-v6-nomusic-clean.mp4` (for Edits: picture + foley only, the song-free file) and
   `out/preview-sarjo-v6.mp4` (private preview, about -15 LUFS, true peak under -1.5). Picture comes from
   `out/final-v6-nomusic.mp4` (silent, written by the final join). Until it and `final/timing.json` (v6) exist, build
   against `final/v6/sound/timing-standin.json` (I will write it within 15 minutes: same keys as the final), and make
   the scripts take the timing path as an argument so the final run is one command.
4. **Note for Edits** (in `NOTES.md`): where the song starts now (which word on which picture event, reel seconds),
   fade lengths, song volume.

## Check, then report
Cue present at each time by level, digital silence in the give-up beat, loudness and true peak of both files, phone
band (1 to 4 kHz) check that ticks, sniff and pff are not buried, no clipping. `NOTES.md` with the cue table and the
exact final command. Reply with one line.
