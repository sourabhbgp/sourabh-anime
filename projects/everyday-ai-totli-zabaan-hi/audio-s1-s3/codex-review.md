**Mix A: 7/10 provisionally; B: 6/10 against the locked-hook requirement.** This is a file-and-measurement review, not an audition.

1. **Concrete issues and fixes**
   - Dialogue separation, mono compatibility and peak control look sound. Whisper supports intelligibility, but “ho, mamI” does not establish that **“Ohho”** reads correctly. AST cannot establish emotional delivery either. Check that line and the four strain breaths on a real phone with room noise.
   - Breaths and piano both reach approximately A−9: “close and dry” does not prove the breaths dominate. If effort gets masked, ride piano down 2–3 dB during the breaths before boosting them.
   - “Bai” has music 18.3 dB underneath; the key-line rule suggests about 20. Lower its music another 1.5–2 dB.
   - `media/sfx/CREDITS.md` is missing. Add each asset’s provenance/licence and retain the music credit as the caption’s final line.
   - B changes S1. `null_test.py` subtracts music before comparing the pre-limiter bus; that proves preservation of underlying stems, not an identical complete mix. Treat B as an alternate requiring renewed approval.

2. **Loudness**
   
   **Leave integrated targeting for the joined-reel master.** Do not raise entire S2/S3 buses to −14/−15. Their roughly −22 LUFS averages reflect sparse content; speech is already substantially louder. Start with **0 dB scene-wide gain**. If phone listening loses essential actions, try selective +1–3 dB foley rides while preserving holds.

   Adding +2.9/+3.9 dB globally would nominally move AAC peaks from −2.2 to **+0.7/+1.7 dBTP**, requiring further peak control and breaking S1’s lock. At final assembly, rebalance unlocked material, then measure the actual AAC master. Linear normalization cannot guarantee both loudness and peak targets.

3. **Timing**
   
   Most cues fit. Beta starts at 51.31, **0.33 s before** S3-11’s 51.64 picture cut; its sound note instead specifies 51.24. Explicitly mark this as a J-cut or reconcile timing. “Ohho, Mummy!” is absent from the supplied locked script/board: document its approval. The 56-second export includes 1.76 seconds beyond S3; replace that provisional tail when joining S4.

4. **Sad mode**
   
   Remove/move the added **34.50 breath** from S2-05’s settled face hold, specified as room/fan only. Diegetic phone chirps are justified story sounds. Preserve one continuous score through S2/S3; carry its ending into S4 deliberately rather than treating the preview boundary as a musical ending.