# Reel 14 Darwaza: scene 3 rough build (lean)

Never call the advisor. Time box: 45 minutes. One rough MP4, your own short check, no QA agents, no judges.
Approved (Sourabh 2026-12-04): `director/PLAN-scene3.md`, frames `board/frames/S3-*`, voice `voice/s3/` (`s3.json`,
`make_s3.py`, `scene3-voice.wav`). Method = `video/s2/build_s2.py` + `sound/s2/mix_s2.py` (read them first).

## Change from the plan: ORDER (continuity)
S3-02a shows him already walking away, so the feet touch must come BEFORE it:
1. S3-01a: her arms opening, "Beta, ek baar gale toh..." (trolley thumps, honks).
2. S3-02b > S3-02c (insert, his hand dips and barely touches her slipper) on "Mummy, flight chhoot jayegi!".
3. S3-02a: him walking off down the path with the trolley, her arm still reaching, on "Pahunch ke phone karta hoon."
4. S3-03a: her back, arms open on the empty step, him at the cab; cab door slam.
5. S3-03b (front porch, forced teasing smile) with lip flap (S3-03b / S3-03b-m-closed) on "Aaoge toh ghanti aaram se
   bajana!" Cut on the slam.
6. S3-04a/04b lip flap on his laugh + "Bilkul nahi! Jab tak daantogi nahi," then the cab rolls off as the plan says.
7. S3-05a > S3-05b on "...ungli nahi hataunga!" off screen and the hold (~1.2 s on the smile).
Tighten pauses so the scene is 13 to 14 s (plan: 15.2). Hard cuts inside shots for drawing changes (no ghosting
dissolves), except the 05a > 05b soft change (6 frames, face only). Every shot moves (eased push). No music.
Lip flap from the voice loudness as the hook did (`video/hook/mouths_v7.py` / the lip json method).

## Make
`video/s3/build_s3.py` > `video/s3/scene3-r1.mp4` (1080x1920, 30 fps); mix `sound/s3/mix_s3.py` > `sound/s3/scene3-r1.wav`
(loudness like scene 2). Self-check: no black or frozen frames, no pops, lip flap in sync, safe zones. Max 8 lines in
`video/s3/NOTES.md`. Do NOT join with other scenes (another agent is rebuilding hook + scene 2). Reply in the pane: path + length.
