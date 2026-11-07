I've rendered both files with Papa's K6 head in every ending pose that shows his face. Several step 3 checks were cut short by the budget: the word-by-word lip-sync check, the final whole-film review, and close looks at the hair edge and blink at full size.

**Output files**
- **`out/draft-10.mp4`:** 888 frames, 29.600 s of picture on 29.618 s of audio, the same length as draft 9. The muxed audio lines up with `audio-v19.wav` with zero offset, and the wav file itself was not changed. There are no black or flash frames.
- **`out/draft-10-phone.mp4`:** 8.6 MB, 1080x1920, AAC 192k encoded straight from `audio-v19.wav` with no gain change. It measures -14.1 LUFS with a peak of -2.0 dBTP, and has no flash frames.

**What changed**
- **Head:** K6 is cut out of its wall, including the enclosed wall pockets between the curls. I didn't use the K6 collar: the head is cut at the jaw and sits on K4's own neck and collar, with K4's old chin line painted out as smooth skin. Size is about F-v1's head-to-shoulder proportion; two reviews disagreed on size by about ±10%, so I settled between them. K5 is not used.
- **Old head:** gone. The room behind it is rebuilt by copying patches from above and below, so the curtain edge continues.
- **Skin:** the face is matched to the K4 hands. The namaste arms were a bit more orange than the face, so I shifted them toward the base hands.
- **Hair rim:** I pulled K6's golden rim light toward warm grey, because reviews read it as a halo on the cream wall. Sourabh may prefer the original.
- **Mouth and blink:** patches come from K6-face-grid, matched in colour and limited to the mouth area and eye area. The rest mouth is K6-head's own. The chin drops slightly on open mouths. I used blink cell 1 but painted out a thin round crease above each closed lid that read as a bulging eyeball.
- **Tilt:** the head turns 10° about its centre, with in-between angles on the way in and out. The neck bends with it and the mouth turns with it.
- **Nice-to-haves:**
  - The palm is a hard swap at 24.63 and goes back to base at 25.50.
  - Namaste is a hard swap at 27.90.
  - Both swaps land on mouth changes, so two arms never show. Only the head turn still uses in-between frames.
  - The paper-up shots now paste only the paper and Papa onto the base room. Nothing above the paper differs from the base room.

**What remains**
- **Same man:** reviews rate the head 3 to 4 out of 5 against F-v1. The gaps are in K6's own design (rounder face, bigger eyes, heavier glasses), plus the different chair and room since draft 6. I left the approved art alone.
- **Tilt join:** one review still said the jaw-to-collar join in the tilt looks slightly pasted and the neck barely bends. Dropping to 8° would soften it.
- **Namaste body:** the K4 namaste art draws the torso wider and moves the shirt pocket. This is unchanged from draft 9.
- **Not done:**
  - **Lip sync:** not checked word by word; patches and timing were only reviewed on stills.
  - **Final review:** no whole-film review of the final render.
  - **Hair edge:** only reviewed on enlarged crops built before the final render, not on the final frames.
  - **Blink lids:** the slight unevenness wasn't evened out.
  - **Room steady:** checked on the plates (paper pose against base), not frame by frame in the video.

**Cost:** about $1.20 for 13 image reviews. No ElevenLabs or ChatGPT, nothing committed. The new tools are `k6_matte.py`, `k6_faces.py`, `k6_compose.py` and `exemplar_fill.py` in `video/tools/`, and their working files are in `video/build/k6`.