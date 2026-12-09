# r14m integrator: splice the four fix packages into r14l, then the sound (read R14M-COMMON.md first)

Do not call the advisor. No em-dashes. You splice; you do not redraw. Packages in `video/r14m/parts/{s5,s6,s9,s10}/`
(each: REPORT.md, MANIFEST.md, clips keyed to r14l frames). Templates: `video/r14/splice_r14l.py` (the route that
verifies on this concat; `video/shot_splice.py`'s GOP path did not), `video/r14/cut_r14i.py`, `sound/r14/mix_r14i.py`
and `mix_r14j.py` (score rejoin at pitch-matched points), r14k's echo restore.

## Order
1. Check every manifest: ranges do not overlap, frame counts, encode settings, any "NEEDS HIS YES" (stop on that item
   only and say so; do not splice it).
2. In-place replacements (same length) first, from the LATEST r14l frame to the earliest, each with verify (0 frames
   and 0 packets differ outside its GOPs; codec-only inside). Then the length changes (s6 -12 frames with its audio
   cut, any s9 silent-gap removal with its audio cut), latest first. Picture locks as `video/r14m/darwaza-r14m-pic.mp4`.
3. Sound on the locked picture. First prove the stems (`sound/r14/stems-r14k-*.wav`, with the package audio edits)
   sum to r14l's audio within rounding, including the last 1.9 s (sound QA nit 14); fix the stems if not.
   Then: (a) a score swell under "Ji... aap kaun?" and under "Ghar jaiye, Beta. Aapki Maa raah dekh rahi hogi." (two
   blind judges: "the music never rises at the peak"): a soft emotional swell in the gaps around the lines, ducked
   under the words (lines keep 28 dB or more over the score in the phone band), never a hit; (b) sound QA minors 1, 2
   and 8 from `reviews/r14l/qa-audio.md` (the two 1 s music exits incl. the one through the scene 8 > 9 white flash;
   the ending that fades mid-note: let the note finish). Nothing else in the mix changes: PCM-identical outside the
   edited windows. -14 LUFS, true peak under -1 dBTP.
4. Output `video/r14m/darwaza-r14m.mp4`, copy to `~/Desktop/darwaza-r14m.mp4`. Whisper every line (none lost).
   `video/r14m/SPLICE-r14m.md`: per step proof. Contact strip of every changed range (`reviews/r14m/changed.png`).
5. Heavy jobs inside the shared lock (COMMON). Delete scratch.

## Report
`video/r14m/R14M-REPORT.md`: 10 short lines first (length, every change with r14m times, proof, sound changes,
anything skipped, where to look first). Then stop and reply with only its path.

## Orchestrator note (s10 NEEDS HIS YES)
The orchestrator approved all small frames of s5, s6 (version a) and s9. s10's clips 2917-2962 (bell), 3443-3584
(hand to trolley), 3768-3870 (bow sink) and 4093-4243 (heave) carry new body poses waiting for Sourabh's yes; all are
same length, in-place. Splice everything else first (incl. s10 3584-3732), lock the timing, do the sound; then WAIT for
the file `video/r14m/S10-YES.md` (check every 2 minutes; it lists which of the four clips he approved) and splice
only those. Then the final output and report.
