# Version B of part 1 (the Instagram upload), 2026-10-03

Version B = version A (`video-v8/`, `out/final-instagram.mp4`, live on YouTube as shorts/tUDuV2YWA8k) with ONLY two changes
(Sourabh 2026-10-03):
1. **Ear fix.** In the his-room panels the near headphone cup sat behind a bare ear, so he read as having two ears.
   Fixed copies (`s5r-angry-b`, `s5r-ots-b`, `s7a-game-b`; paste details in `media/art/ART-MAP.md`) are used in
   `video/compositions/b-s5.html` (made by `s5/make_b_s5.py`) and `b-s7.html` -> `out/b-s5.mp4`, `out/b-s7.mp4`.
2. **Short S2.** Ask Maps only gives directions: no birthday wish, and her "Aaj mera janamdin hai... [laughs]" is gone (words
   dropped from the real run, never invented). 21 s -> 14.24 s. `video/compositions/b-s2.html` -> `out/b-s2.mp4`.

No hook: three hook versions (scold flash-forward, wishes then scold, kitchen set) were built and rejected; their files were
deleted. No A/B test (the hook did not change, so there is nothing to compare).

Build: `python3 video-v9b/assemble-b.py` (voice, `voice/assembly-b.json`, 126.87 s) -> `zsh video-v9b/mix/mix.sh` (one
reel-wide mix; S1 cues at A times, S2 cues at b-s2 scene time + 19.17, S3 on at A time - 6.72) -> `zsh video-v9b/join-b.sh`
(scenes cut to their B frame lengths, one continuous mix under them, AAC 256k) -> `out/final-instagram-b.mp4` (approved
2026-10-03, to post on Instagram on 2026-10-04).
