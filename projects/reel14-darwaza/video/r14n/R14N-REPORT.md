# r14n integrator report

1. Length: 2:13.97 (4019 frames), was 2:21.03 (4231). Cuts: scene 5 trims -48 f (0:51.6 and 0:52.9), her "Rakhti hoon..." line and the colleague wide -143 f (scene 9 now cuts at 1:29.47 to the bell), the door POV -21 f (1:35.7).
2. Picture (r14n times): cab wave 0:20.2, airport head 0:30.6, age flare 0:36.5, Mummy 55 phone 0:50.2, face > trunk 1:03.2; scene 9 1:18.6-1:29.5 (re-charted mouths, door insert with child shoes 1:23.6, dead line and phone drop 1:28.1); scene 10 chair rise 1:33.6, two-shot cut-ins 1:48.3-1:52.0, hand off the bell 1:56.9, bow rise 2:00.9, pallu wipe 2:02.9-2:05.7, last picture heave 2:09.0-2:14.0.
3. Approvals: nearly (orchestrator), n9 revision 2 (N9-YES.md: pallu hand dropped, door v2), n10 all clips (N10-YES.md). Nothing skipped.
4. Picture proof: every pass PASS (0 frames, 0 packets differ outside the re-encoded GOPs). End to end: 2445 kept r14m frames bit-identical, 715 codec-only (exactly the GOP spans, worst mean 2.04); clips match at codec level (n9's tail 3.16 worst: two x264 generations).
5. Sound arc (scene 10): the drone builds under "Mera Beta? Woh toh itna sa hai" and "Aur aap ghanti... aa gaya" (1:47.8-1:56.5), the score's own Sa phrase blooms in the gap after "aa gaya" into the bow (1:56.5-1:58.3, -25 dBFS), eases under his sob, and runs on into r14m's swell before "Ghar jaiye". r14m's swell after "aap kaun" is kept, untouched: one arc, no hit.
6. Scene 9: a soft three-beep dead line at 1:28.07 from his phone; the room eases 4 dB down under his stunned face; the score was already silent through scene 9. "Pagal Dadi!" (1:12.2) +5 dB with the score 4 dB under it (phone-band margin over the score 15 > 24 dB).
7. Score at scene 5: not cut; it plays on and glides out 0:50.6 > 0:52.75 (2.15 s), silent under the echo ring.
8. Sound proof: r14m stems reproduce r14m's mix (only the known -65 dBFS trace at 80.4 s). Outside 5 edit windows and the 3 joins the PCM equals r14m's (max diff 0). Lines keep 28 dB or more over the score (medians 33.6, 28.6, 28.2); the sob 14.2 dB. -13.8 LUFS, -1.8 dBTP (as r14m, to keep r14m's PCM).
9. Whisper: 22 lines, none lost (only the cut "Rakhti hoon..."). Skipped: exact -14.0 LUFS (would change every sample).
10. Look first: the arc 1:47-2:00 (does the bloom after "aa gaya" feel like the peak?), the dead line 1:28-1:29.5, scene 9's door insert 1:23.6, "Pagal Dadi" 1:12.2, the scene 5 trims 0:50-0:53.

Files: `video/r14n/darwaza-r14n.mp4` (copy `~/Desktop/darwaza-r14n.mp4`); picture lock `video/r14n/darwaza-r14n-pic.mp4`.
Proof per step: `video/r14n/SPLICE-r14n.md`, `check-pic-lock.json`. Sound: `sound/r14n/mix_r14n.py`, `reel-r14n.json`,
`stems-r14n-*.wav` (next round's base), `whisper-r14n.json`. Strips: `reviews/r14n/changed.png`, `q1` to `q5-strip.png`.
