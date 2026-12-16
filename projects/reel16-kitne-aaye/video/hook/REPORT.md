# Reel 16 hook, r1 (2026-12-15): `hook-r1.mp4`, 1080x1920, 30 fps, 5.0 s. Strip: `strip-r1.jpg`. Rebuild: `work/build_hook.py`
**Fixes (both in Studio as v4, waiting for Sourabh)**
- H1-01: irises dark brown; only 2,302 pixels inside the two eyes changed. Glassy shine and look down kept.
- H2-01: the crop went soft, so it was redrawn from it. Phone 40 % wide, Papa's hand 30 %, close together; no rug, no floor. About 14 % bare wood is left under the phone.
**Timing, measured on hook-C.wav:** buzzes 0.00 to 0.45, 1.77 to 2.17, 3.53 to 4.00. Cut at 1.83, on the "r" of "result". Black and text from 4.00.
- "Papa": eyes lift at 0.27, reach him at 0.33. Papa's blink 0.67 to 1.03, hers 0.97 to 1.13 (plan 1.15: moved so her eyes are back on the phone before "bhaiya").
**Checked:** every H1 mouth change against the voice level, frame by frame; head, hair and bat come from one still; no repeated or black frame before 4.0;
audio in sync to the sample, -14.3 LUFS and -1.9 dB peak, same as the wav; "Result" and the text inside the safe zone; hands correct at full size; phone edge has no seam.
**Weak spots**
- I cannot hear it: lip sync is set from measured levels and word times. Someone should watch it with sound. No fresh checker has looked yet.
- Papa's breath is small (about 6 px) and may not be noticed. At its top there is a 1 to 2 px notch where the hem meets his hand.
- The dust is there but hardly reads. Between buzzes 2 and 3 (2.2 to 3.5) only the push, the breath and the fading glow move.
- H2's ink lines are a little thicker than H1's. H1 still has no spare picture for the later pull-back.
- Tool: `scripts/codex_image.py` tells Codex not to read files, so it sometimes refuses edits; `--retries 6` got through. Script not changed. Codex weekly 62 %.
