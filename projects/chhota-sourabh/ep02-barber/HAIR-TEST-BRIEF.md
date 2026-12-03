# Art brief: the hair look, tested alone (one image question)

Do not call the advisor. Every blind read since the betrayal test says the hair on his face reads as "dirt, whiskers,
a beard, smudges". Fix the look alone before any more video.
Load `reel-art`, `reel-expression`. Work in `final/hairtest/`.
- Take the current master close face (the boy, front, from `final/` v6 frames: the face he has at the brush insert).
- Make THREE treatments of the same face (in-place edits, hair only, face and expression identical):
  A. "lots, unevenly clumped": many strands in a few loose drifts, gaps of clean skin between;
  B. "fine coat": a dense coat of many fine, short, slightly curved strands in two tones (black plus some grey-brown),
     over forehead, nose bridge, cheeks and upper lip, like `reference/ref-face-24s.png` (a real face after a cut);
  C. "big loose strands": fewer, larger single hairs lying ON the skin with a light rim, some across the eyelashes and
     nostril, some sticking out past the cheek outline.
- Build `final/hairtest/sheet.jpg`: A, B, C and `reference/ref-face-24s.png`, each at 360 px wide (phone size).
- Blind-check each of A, B, C alone with Codex (no context): "What is on this boy's face? One line." and "Does it look
  like cut hair after a haircut, dirt, stubble, or something else?" Record answers in `final/hairtest/CHECK.md`.
- Iterate the best one up to 2 times until the blind answer is "cut hair" without hedging. Report which treatment won.
Reply with one line. Time box 40 minutes. Do not touch the video.
