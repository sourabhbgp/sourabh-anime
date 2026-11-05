I've built `out/draft-5.mp4` at 25.45 s on `audio-v10.wav`, and all the technical checks pass. The independent review cleared everything I was asked to fix. It found one real problem I didn't fix because it's in the art: **Papa looks like a different man in shots 15–17** (the final look into the lens). Nothing was committed, pushed or posted.

## What changed (`video/build_v3.py`)
- **Audio and timing:** the film now runs on `audio-v10.wav` and the v10 beats. Every shot time, the shot 3 push and the paper swaps went through your mapping, including the extra 0.534 s.
  - I measured the word starts from the v10 waveform rather than `timing.json`. Its word times are out of date: for example, it puts "Arre" at 10.22 s, before Mummy's line starts.
  - Paper cuts now land on 14.70, 19.57 (wipe from 19.70 on the shake), 20.50, 21.07 and 24.80.
- **Cuts inside Mummy's second line:** shot 9 at 10.900 ("Maaf" starts 10.915), shot 10 at 11.867 ("bhaisaab" 11.88), shot 11 at 12.833 ("Din" 12.845).
- **Shot 6 to 7:** the cut is at 8.300 s, about one frame before "Mummy" starts at 8.34.
- **Shot 8 (Mummy's "Arre!"):** her mouth is never closed now; it only switches between the open and wide shapes. The cut moved to 10.467 s, about 1.7 frames before "Arre" (10.525). The first frame after the cut shows the open mouth.
- **Other open-mouth faces:** the reviewer flagged the hero's sighing face in shot 13 (J-v1), so his closed mouth there now rests on the slightly open one.
- **Shot 5:** C-v6 at 1.8x, locked, framed on both flip-flops with the floor light below. It now uses the same sharpness upscale as the other shots instead of the 4x one. The reviewer reads it as two legs in flip-flops, not a blob.
- **Shot 12 blink:** Codex made a closed-eye version of Papa's face (F-v1) that lines up exactly with the original. Only the two eye areas are pasted in; the glasses and brows are the original pixels. It plays for 5 frames at 15.233 s, which is where 16.9 s lands on the new timing, and the reviewer said to use it. The patch is in `media/art/v3/blink/F-v1/`.
- **Length:** the full film now runs to the audio's end: 763 frames (25.433 s), with audio and file both 25.450 s.

## QA
| Check | Result |
|---|---|
| Length | 25.45 s |
| Black frames | 0 |
| `flicker_scan.py` / `dropout_scan.py` | 0 / 0 |
| Loudness | -14.0 LUFS, true peak -2.0 dBFS |
| Voice placement | all 7 v10 voice clips sit where `timing.json` says, within 1 ms |

The reviewer saw 5 contact sheets at 2 fps, a frame-by-frame sheet around the cuts in shots 4–9, and a face strip for each talking shot. I checked that every strip crop contains the speaker's mouth before sending.

- **Clean:** broken frames, mouths, crops, hands and the blink.
- **Papa in shots 15–17 (must fix):** the reviewer sees a bald crown, a rounder face, a heavier moustache and a different shirt than in shots 1–14. That's in the K and K2 plates, so I left it.
- **Mummy (minor):** her look differs between shot 3 (younger, loose hair) and shot 8 (older, hair in a bun). Also in the art.

Because no build problem was found, there was no second fix round. I re-rendered once from the final script, and the frames are identical to the ones reviewed. The full QA text is in `review/qa-d5.md`.

## Still weak
1. Papa's face in shots 15–17 needs new K and K2 art from you.
2. Mummy's look still varies between shots 3 and 8.
3. Mouths are still small on G-v2, I-v2 and J-v1, so the hero's flap in shot 7 barely shows.
4. Shot 8 is only 13 frames, and her mouth stays open throughout.
5. Shot 5 still has dark legs in the top half of the frame, because the plate allows nothing lower.