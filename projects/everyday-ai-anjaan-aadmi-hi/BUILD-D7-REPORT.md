Draft 7 is built at `out/draft-7.mp4`. It runs exactly 29.618 s, is in sync, has 0 black or flash frames, and the mouth is closed in every pause. Draft 6 and `out/audio-v19.wav` were not touched.

**What changed** (all in `video/build_v7.py`)
- **Audio and length:** the film now uses `audio-v19.wav` and its 29.618 s length. Frames 0–476 match draft 6 exactly.
- **Retime:** I moved each cut by D1 (-0.078 s) to the nearest frame. The new cut frames are:
  - shot 13 at 18.733
  - shot 14 (paper up) at 20.967
  - shot 15 (snap) at 21.767
  - shot 16 (paper lowers) at 22.333
  - shot 17 (final snap) at 28.967, against the 28.968 sound
- **Ending:** shot 16 (Papa to the viewer) now holds 6.63 s, with the line running 23.04–28.35. Shot 17 is unchanged at 0.63 s. Cuts stay hard, the camera is locked, there are no overlays and no new moves.
- **Lip flap:** both new lines now take their mouth timing from their own audio files, using the existing lip-flap method and Papa's mouth set. I measured the pauses from the audio's loudness and the words with local Whisper:
  - "Aur" 17.05–17.67, pause 17.67–17.94, "aapka shubh naam?" 17.94–18.71.
  - First sentence 23.04–25.55, breath 25.55–25.97, "Aaye hain toh" 25.97–26.89, pause 26.89–27.31, "follow karke hi jaiyega" 27.31–28.35.
- **Blink:** Papa's blink in shot 12 moved into the pause after "Aur" (17.667, 3 frames). It used to sit after "Aap".
- **Reaction shot:** `REACTION_PLATE = "R-v1.png"` is one named constant at the top. The shot's start and end are worked out from the audio: it starts when Mummy's "na" ends and runs to one frame before "Aur" (frames 477–509). The timed frame list works like this:
  - Files named after the plate, e.g. `R-v2-blink.png` and `R-v2-lip.png`, are picked up automatically.
  - Defaults: blink at 0.40 s for 0.1 s, parted lips at 0.70 s for 0.2 s.
  - If a file is missing, that step is skipped; with neither file the shot is just the plate.
  - The build stops with an error if a new frame's size doesn't match the plate.
  - I tested no files, blink only, lips only and both, using made-up test frames in /tmp. Each landed on the right frames.

**Say-see check** (I compared the mouth actually shown in each rendered frame with the audio)
- Every Papa word in both new lines shows an open or half-open mouth. It opens 0–31 ms before the word, except "follow", where it opens 59 ms late. That's on the "f", where the lips are nearly shut anyway, so it should look right.
- The mouth stays closed in all pauses:
  - after "Aur"
  - the 0.42 s breath
  - after "toh"
  - before and after each line
- The voice files line up with the mix to within 1 ms, and the film's audio matches `audio-v19` with no offset.
- The flash scan and the scan for frames where part of the picture drops out found nothing.

**Shots that may look wrong**
- **No blink in the 6.6 s ending hold.** The only closed-eye patch is for the earlier Papa plate (`blink/F-v1`), not the ending plate (K-v3). Making one would mean a new image, so I left it out.
- **K-v3's half-open mouth reads small.** The image reviewer thought frame 740 looked nearly closed, but it is the open mouth. This is the existing mouth set, the same as in draft 6.
- **"Aur" holds the mouth wide for 8 frames (0.27 s).** It's a drawn-out vowel, so it reads fine, but the lip-flap script's 4-frame limit doesn't cut it short.
- **Shot 17's first frame shows the paper half way up**, the same 2-frame snap as draft 6. That's by design.

Otherwise the image reviewer found no problems with mouth patches, seams or cuts.

**Cost:** two image-review calls on the API (about $0.06). No ElevenLabs, no new images, nothing committed.