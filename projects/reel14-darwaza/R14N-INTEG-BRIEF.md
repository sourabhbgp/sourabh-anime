# r14n integrator: splice round 2 into r14m, then the sound (read R14M-COMMON.md and R14M-INTEG-BRIEF.md: same
method, same proofs; base is now `video/r14m/darwaza-r14m.mp4` + `sound/r14m/stems-r14m-*.wav`)

Packages in `video/r14n/parts/{nearly,n9,n10}/` (REPORT + MANIFEST each), keyed to r14m frames. Approvals: nearly =
orchestrator OK (no new poses); n10 = Sourabh ALL YES (`video/r14n/N10-YES.md`); n9 = see `video/r14n/N9-YES.md` (splice
only what it approves). Length changes: n10 deletes r14m [3063, 3084) with its audio cut; n9 removes the "Rakhti hoon,
Beta..." line and the colleague wide (Sourabh approved) and trims scene 5 holds, each with its audio edit. In-place
replacements first (latest to earliest), then the length changes (latest first), then sound on locked picture.

Sound (on the locked picture; PCM identical outside the edited windows):
1. Two of three blind judges on r14m: "the music never swells at the peak". The peak they feel is "Mera Beta? Woh toh
   itna sa hai." and "Aur aap ghanti aise mat bajaya kijiye... mujhe laga woh aa gaya." (scene 10, before the bow).
   Let the score rise there: a soft emotional swell building through those two lines (ducked under the words, lines
   keep 28 dB or more over the score in the phone band) that blooms in the gap after "mujhe laga woh aa gaya" into the
   bow. Keep r14m's swells after "aap kaun" and before "Ghar jaiye" only if the three do not crowd each other; one
   rising arc from "aap kaun" to the bow is the goal, never a hit.
2. Scene 9 now ends on the dead line: a short phone disconnect tone on his side, the score thinning to near silence
   under his stunned face, then scene 10 opens.
3. The lane boys' "Pagal Dadi!" (scene 8) is hard to hear (2 judges): lift it so it reads on a phone speaker.
Output `video/r14n/darwaza-r14n.mp4`, copy `~/Desktop/darwaza-r14n.mp4`; whisper every line; `video/r14n/SPLICE-r14n.md`;
strip `reviews/r14n/changed.png`. Report `video/r14n/R14N-REPORT.md` (10 short lines first). Then stop and reply with
only its path.
