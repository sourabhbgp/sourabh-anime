# Builder brief C: ep 02 v5 sound, the irritation is HEARD (agent `v5-sound`, Opus)

Do not call the advisor. You are a worker: never start other agents. You own `final/mix.py`, `final/mix_clean.py`
and `final/mix_preview.py` (add v5 paths; v4 must still build) and `final/v5/sound/`. Do NOT touch `final/open/`
or `final/build.py`. Load the `sound-sfx-comedy`, `sound-mix` and `reel-sound` skills.

## Read first
- `V5-PLAN.md` (the cue contract)
- `reviews/QA-V4-BLIND.md` (sound section)
- `final/MUSIC-PREVIEW.md` (Sourabh's v3c rules: NO room or fan bed, the song in from frame 0 on the first snip)
- `final/mix.py`, `final/mix_clean.py`, `final/mix_preview.py`
- `step1/SOUNDS.md` (sources, CC0)

Rules: free CC0 or CC BY sources only. ElevenLabs is never used for sound effects.

## What to make
The v4 preview dropped every irritation sound: 4 snips under a song, then nothing. The opening must SAY "this is
annoying", sparse and clean, with no bed:
1. **Snips:** one on every snip frame in `snips`. There are now about 6, speeding up. They are crisp and close.
   Consider a tiny pitch or level rise across them, so the barber sounds like he is speeding up.
2. **Featured ticks:** a soft, tiny, cartoon-light landing tick on each frame in `ticks` (at most 5). The nose-tuft
   landing (`tuft_lands`) gets the clearest one.
3. **Sniff:** a small nasal sniff on `sniff` (the nose wrinkles at the tuft).
4. **Blow:** a short breathy "pff" on `blow` (he blows the tuft off), plus a tiny airy flutter as it flies off at
   `tuft_off`.
5. **The song in the preview:** keep v3c's alignment (in from frame 0, the downbeat on the first snip, and the
   ending). Dip it about 4 to 6 dB for roughly 0.3 s around the sniff and the blow only, so those read on a phone
   speaker, then let it straight back. Nothing else in the song changes.
6. **`final-v5-nomusic-clean`** (Edits base): the same action sounds, no bed. Bring its peak down to about -1.5 dBFS
   (the tech QA said -0.4 is too hot under a song).

`final/open/timing-open5.json` does not exist yet: agent `v5-open` writes it. Until then, build and test against a
stand-in file in `final/v5/sound/` with the same keys:
`snips` [8,38,62,84,104,148], `ticks` [30,88,116,150], `tuft_lands` 116, `sniff` 126, `blow` 140, `tuft_off` 142.
Make the scripts read the real file when it appears (frame offsets after 176 stay as v4 in `final/timing.json`).

Check: listen-free proof, written to `final/v5/sound/CHECK.md`. List every cue, its frame, its peak in dB, and the
song level around it; make a waveform PNG of the opening; and measure loudness (preview -14 to -16 LUFS).

Reply with one line naming the exact commands B must run to make the v5 mixes once the frames exist. Time box about
60 minutes.
