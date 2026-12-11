**File:** `out/poora-te-v1.mp4`, same file at `~/Desktop/Poora Telugu v1.mp4` (1080x1920, 30 fps, 3885 frames, 129.5 s, -14.4 LUFS, peak -1.7 dBFS, audio lag 0 ms). Mouths re-timed in 13 talking shots, checked on full-size strips of every frame; nobody has LISTENED to it with picture yet.
**Worst miss left (frames: lips closed while the voice is loud / mouth open in silence).** Scene 1: s1-02 0/0, s1-03 0/0, s1-04 2/1. Scene 2: s2-02 0/0, s2-03 0/0.
Scene 3: s3-02 0/1, s3-03 1/0, s3-04 0/0, s3-05 0/0, s3-06 0/0. Scenes 4 to 6: s4-41 1/0, s4-44 0/0, s4-61 1/1. (Frames within 1 to 2 of an m, b or p are not counted as misses.)
**What changed:** only the mouth area, pasted from the reel's own drawings onto the posted frames; hands, blinks, eyes and camera are the posted pixels. Exceptions: s1-02 got one new drawing (closed smirk in the lean pose, Codex edit, `video/made/k-closed-hd.png`), and s4-41's blink moves about 0.3 s later (line 12 runs past it).
**Splice proof:** 1094 frames changed in 6 re-encoded stretches (f51-598, 842-1087, 1777-2342, 2432-2677, 2892-3076, 3344-3844); every copied frame decodes identical to poora-final; unchanged frames inside the stretches differ by 0.72 of 255 at most (mean per frame, encode noise).
**Joins:** frame-to-frame change at all 12 joins matches the posted reel within 0.12 of 255. No frozen or flashing frames; the one black moment (27.9 to 28.03 s) is in the posted reel too. No mouth seam at 4x contrast on the 8 frames tried.
**Weak 1:** s1-02 f140-150 (the lean-in, "entraa") keeps the posted mouths; they are open over "raa", so they fit.
**Weak 2:** word times come from my own aligner plus ElevenLabs, both good to about 1 to 2 frames. Least sure: line 04 "mee amma" (s1-04, 12.7 to 13.4 s) and line 14 "ledu" (s4-61, 114.6 to 115 s). A Telugu ear should judge those two first.
**Weak 3:** two rough drawings come from the posted reel and are kept: s4-44's open mouth (soft top edge, a stray dash) and s3-05's closed line (a small gap).
**Left as posted:** the laughs, the snort, the wide crowd shots and kept in-breaths. KID2's laugh now sounds 0.4 s later than posted, in the wide shot, with posted mouths.

## More

- Per shot, lines: s1-02 line 01, s1-03 lines 02 and 03, s1-04 line 04, s2-02 line 05, s2-03 line 06 (on camera to 36.2 s), s3-02 line 07, s3-03 line 08, s3-04 line 09, s3-05 line 10, s3-06 line 11, s4-41 line 12, s4-44 line 13, s4-61 lines 14, 15, 16.
- Strips: `qa/mouths-<shot>.png` (frame number, mouth shape, sound, voice level). Charts over the voice: `qa/chart-<line>.png` (aligner output plus an early pass; `video/charts.json` is the final). Proof: `qa/splice-poora-te-v1.json`.
- To re-time a mouth: edit `video/edits.json` (shot, frames, shape), then `chart.py`, `render.py <shot>`, `splice.py <new name>.mp4`, `strips.py <file>` with `.venv-parler/bin/python`. Render works out of the session scratchpad, so a later session redraws all changed frames (about 15 min).
- Side effect: 1061 files (3.5 GB) were pulled from HF into `projects/reel13-story-copy/` for the drawings; all match their hashes. Free with `media.py free projects/reel13-story-copy` when done.
- Nothing committed or posted.
