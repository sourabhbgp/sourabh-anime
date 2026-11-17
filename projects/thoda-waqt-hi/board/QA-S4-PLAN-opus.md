# QA: Scene 4 plan (qa4, Opus, read only, 2026-11-17)

Verdict: PASS WITH CHANGES. The idea (the S3-09 camera answering itself, the bloom as the clock) is right; the timing hides its two best signals.

**Wrong or weak (with the fix)**
1. The bloom, the only picture that says "months", is seen lit for 0.4 s (MORNING 3.75 to 4.15, pale dawn, through a grille, 37% of the frame); in NIGHT 2 it is "dark rose shapes". At phone size most viewers will not see green turn pink. Fix: give MORNING about 1.0 s with first warm sun on the blossoms and land the text there; pay for it from AFTERNOON (0.9 to 0.6 s) and NIGHT 2 (1.2 to 0.9 s).
2. Him asleep (the one "healing" beat) is 0.45 s, dark, head 9% wide, and the headlight band sweeps across the room in the same 0.35 s, pulling the eye off him. Fix: NIGHT 1 at least 0.75 s; move the passing car to NIGHT 2 (the empty 1 s state needs motion anyway).
3. Drift risk is built in: S0-window = S3-09 relit night to day, then S4-01c = that relit back to night. Two relight hops, and the night must match S3-09 exactly or the echo fails. Fix: make the NIGHT base straight from S3-09 by region edits only (rain off the glass, bed made, him and the phone out). Then DAY, DUSK and MORNING are each one relight of it, registered and checked with the 2 px rule. One window-glass mask (outside pixels only, grille kept as the base's pixels) for the bloom, sky grades, clouds and streetlight.
4. Clouds "fast, in the sky gaps": S3-09's tree fills most of the glass, so the gaps are small. Clouds crossing them in 0.85 s will read as sparkle. Fix: use clouds only if the DAY master has real sky; otherwise give the distant tree a gentle sway (pinned wave is accepted on distant foliage, LEARNINGS S1).
5. fps: `konte-S4-full.json` says 30; every scene is 24. The frame counts (3-frame flickers, 4-frame dips, 2 to 4 frame sound lead) must be at 24.
6. Join in: v4 timing ends Scene 3 at 45.6 with S3-12's "settle" landing at scale 1.00, but the in-dissolve needs S3-12 until 45.95. Its camera must keep easing through the overlap, not sit still under the dissolve. Also `DETAILS.md` line 411 still names S3-10 as Scene 3's last frame (it is S3-12).
7. Sound is too busy: about 10 events in 6 s (myna, parakeets, bell, crickets, dog, car, bulbul, koel, traffic, stall), each cut to a 0.4 s state, so it plays like a machine. Fix: 4 or 5 sounds that overlap the cuts: day birds and traffic, one temple bell whose ring carries dusk into night, crickets from night to the end, one koel at the bloom, then the stall bed leads out. Drop the dog bark.
8. Text: Baloo 2 600 at 52 px is small for this audience on a phone. Fix: Baloo 2 700 at about 64 px, still no box. Place it at about 60% down, just under the window, so the eye does not jump from the window to the bed.

**Strong:** the same camera with one thing changed (curl facing the wall vs flat on his back); swaps hidden in the darkest frames; one plate with only light changing; the bloom echoing the pink print; the music's own dip under the text; handing Scene 5 the S3-12 framing; dropping the lamp, fan and growing plant; the streetlight flicker.

**Is reusing S3-09 confusing?** No, if NIGHT 1 is unmistakably calm (change 2). The risk is the last held state: a dark, empty room where he cried can read "he is gone". The out-dissolve into him at the stall answers it within 0.7 s, so this is acceptable. Do not hold NIGHT 2 longer than about 1 s.

**Top 3 changes:** (1) re-time so the bloom gets about 1 s in warm light with the text on it, and NIGHT 1 at least 0.75 s with the car moved out; (2) build the night base from S3-09 by region edits, with every other state one relight of it, and one glass mask; (3) fps 24 and fix the S3-12 overlap tail, then cut the sound to 4 or 5 sounds.
