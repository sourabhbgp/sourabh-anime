# 100K thank-you: CLOSED 2026-12-11 (branch reel/15-100k-thank-you, merged to main)
He asked to close. Nothing here was posted by Claude; whether and where he posted is not known: ask before assuming.

## What was made
1. **Poster (what he took):** `poster/100k-poster-FINAL.png` (941x1672, not upscaled). The auto with Sourabh 19, Maa, Nani, Mummy, Papa, the purple-suit
   mother and her boy; board "THANK YOU 100K FOLLOWERS". Made live in his Chrome: https://chatgpt.com/c/6b1b8398-05b0-83ee-a734-e93593021c9e
   Known faults: both of Sourabh's eyes look golden, Maa's eyes are bluish, the purple-suit mother and boy have nothing to stand on. The four
   physics-correct versions (A1 to A4) are only in that chat; he did not pick one.
2. **Video v4 (31.4 s, he approved it: "It's okay"):** `out/100k-v4-music.mp4` (free music, any app), `out/100k-v4-nosong.mp4`, `out/100k-v4-phone.mp4`.
   Also in Edits as **"100K thank you v4"** (401DF9EB-1864-4068-963A-388B531D6318) with Salaam Rocky Bhai. Nobody has checked the song by ear at
   0:06 to 0:10 (new part of the song) or its level under his line. Blind viewers never saw v3 or v4.

## Bring the media back
`.venv-voice/bin/python scripts/media.py pull projects/100k-thank-you`. Rebuild the video: `out/join4.py` (python from .venv-parler). Drafts (v1 to v3, rejected art) went to the
Mac's Trash on 2026-12-11, folder `100k-thank-you-drafts-2026-12-11`; they are not on HF.

## Song in Edits (MCP metapilot-native), the method that worked
addSongToComposition (audioAssetId 593705594422287) at 0, splitAt, slipClip each piece to source 91.367, delete the rest, setVolume, setFade. The main beat (source 91.38)
sits on the foot slam (0.6) and on the bag landing (26.1). beatMarkers works on licensed songs; audioLevels and audioOnsets do not. Never press Share.
