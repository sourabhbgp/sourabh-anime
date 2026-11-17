# Art brief: S3-07c FIX, his hand taking the chai (worker "fix07c", Opus, fresh session). Never call the advisor. Do not commit.

Load `reel-art`, `continuity-check`, `studio`; follow `studio/CONTRACT.md` (board `projects/thoda-waqt-hi/board`).
Sourabh REJECTED S3-07c v7: "lead left hand is wrong, how he pick tea". (v7 cupped the glass from below like a bowl.)
Input: ONLY the approved `board/frames/S3-07b.png` (v4). Do NOT use any older 07c version or its crops.

## The action (how a person really takes a small hot glass of cutting chai from a friend)
- His LEFT hand (the one nearer Friend A, at picture right of his body) comes up from his thigh: forearm rises, elbow
  bent and low near his side, wrist straight.
- GRIP (memory glass-grip, say it in the prompt in these words): the glass is held between THUMB and FINGERS. His THUMB
  is on the NEAR side of the glass, facing the camera, clearly visible; his four fingers wrap round the FAR side; his
  palm touches the side of the glass. He holds it around the upper middle (it is hot), the glass upright.
- Friend A's hand is still touching the glass LOW, near its base, as he lets go (fingertips only), A's arm unchanged.
- His eyes drop back down to the glass (as v7), face otherwise the same as 07b. Nothing else changes.
## Method
Edit of 07b (Codex image edit of a crop around the hands and glass, upscaled), then paste back only his left
arm/hand, the glass and A's fingertips through a soft mask; assert diff outside the mask = 0. His right hand stays on his
thigh as in 07b. Check at FULL size and 4x on the hands: five fingers each, thumb toward the camera, his LEFT hand
(nearer A), the glass upright and inside his grip, no extra hand, the mustard cuff on his wrist, A's bracelet kept.
One retry; a second fail = switch method (memory switch-approach-key-frame: ask for the 07b>07c hand move as a small
sequence from 07b) and if that fails too, report and stop. Write the result into the slot `board/frames/S3-07c.png`
(.json note "hand fix: thumb near side, fingers round the far side, A letting go"), tmp + rename. Report in 3 lines, stop.
