# r14k: `video/r14/darwaza-r14k.mp4` (= `~/Desktop/darwaza-r14k.mp4`), 2:21.43 (141.433 s, 4243 frames): ONE candidate, not approved yet
1. **Length 2:21.4**, r14j plus 2.83 s (85 frames). Now 6.4 s over his 2:15 ceiling.
2. **Restored:** r14i's scene 6 hook echo, all of it (r14i frames 1664-1748): the ring (it starts 2 frames before the cut, as in r14i), her "aa rahi hoon", her run, **her fall**, her cry, then r14i's own cut outside to the boys with r14i's thud. r14j's substitute thud is gone, so the fall is heard once.
3. **Proof** (`SPLICE-r14k-echo.md`, PASS): all 4158 r14j frames and r14i 1664-1724 are packet- and pixel-identical. Only r14i 1725-1748 (24 frames, the echo's last GOP) is re-encoded: codec noise only (1.5), no frame changed. Sound PCM: identical to r14j before 53.42 s and identical to r14j (shifted 85 frames) from 59.33 s. In between it is r14i's own samples, and only 2.0 s around the ring join is newly mixed (edges -149 dB). Whisper: 29 lines, 0.95 to 1.00 vs r14i, and both echo lines read 1.00. -13.8 LUFS, -1.8 dBTP.
4. Weak: the length (6.4 s over). Also, one whisper line (r14i 82.09) reads 0.947 because of one extra character, but its PCM is bit-identical to r14j, so this is AAC and ASR noise. No new art and no blind QA score.
5. LOOK AT (r14k times): 0:54.4-0:57.4 (wide, then ring, run, fall, cry), 0:57.33 (cut to the boys, the thud).

## Score
Nothing to rejoin: the score fades to -88 dB inside the S5 wide and is silent through the echo in r14i. r14k keeps r14i's own fade tail and silence, joined at the ring (music -79 / -97 dBFS peak on the two sides). r14j's four pitch-matched joins are unchanged.

## How
- r14k [0, 1635) = r14j; [1635, 1720) = r14i [1664, 1749); [1720, end) = r14j [1635, end).
- Picture: `video/r14/cut_r14k.py` (stream copies r14j, inserts r14i's packets at r14j's closed IDR 1635, re-encodes one GOP), `video/r14/verify_r14k.py`.
- Sound: `sound/r14/mix_r14k.py` > `reel-r14k.wav`, `reel-r14k.json`, stems `stems-r14k-{scene,music,voice}.wav` (the r14j master stems; the echo comes from the r14i stems). The join sits 12 ms before the ring onset, uses a 20 ms crossfade and runs on room tone; the voice is silent there. The window uses r14j's chain (glue, scene 6 bypass, limiter).
- Whisper: `sound/r14/whisper_r14k.py` > `whisper-r14k.json`. Gone: only scene 7's two lines (cut in r14j).
- Strip of the two joins: `reviews/r14/r14k-cuts.png`. I checked the whole echo at phone size: the run, the fall and her cry read, and both joins are clean hard cuts.
- Scratch deleted. r14j and r14i untouched.
