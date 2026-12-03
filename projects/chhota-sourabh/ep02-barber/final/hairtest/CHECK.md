# Hair look test (HAIR-TEST-BRIEF.md), 2026-11-28

**Winner: B, "fine coat"** (`B.png`). It read as cut hair in every blind read (7 of 7: crop and reel scale, steered
and unsteered questions). No read said dirt, stubble, whiskers or beard.

Base: `base.png` = the clean brush-insert face (`../v6/end/clean/S1-03r1-clean.png`, crop x151-791 y560-1200).
Each treatment is one Codex in-place edit of the base (`jobs-r0.json`, `jobs-r1.json`). Sheet: `sheet.jpg` (A, B, C,
ref 24s, each 360 px wide); `sheet-r1.jpg` adds B2.
Blind method (`blind.sh`): a fresh `codex exec` in an empty folder with only the image, no context, run on the 360 px
crop (`*-360.png`). The brief's two questions are asked together. Question 2 lists "cut hair" first, which steers the
answer, so question 1 was also asked alone in a new session ("q1 only"). "Reel scale" = the edit pasted back into the
full frame, then the whole frame shrunk to 360 px wide (`*-reel360.png`), which is how big it is on a phone.

| Image | Q1 + Q2 (brief) | Q1 alone, crop | Q1 alone, reel scale | Verdict |
|---|---|---|---|---|
| A clumped | "Thin black strands are scattered across the boy's cheeks and forehead." / "cut hair clippings after a haircut, rather than dirt or stubble." | "loose black hair clippings on his face and white shaving foam around his chin" | "small hair clippings scattered across his face" | passes, but the drifts look like scribbled patches at full size |
| **B fine coat** | "Small, dark, hair-like clippings are scattered across the boy's face." / "cut hair left after a haircut, rather than dirt or stubble." | "covered in short hair clippings" (x2); "short hair clippings, with white shaving foam around his chin" | "tiny hair clippings from his haircut"; "tiny hair clippings" | **PASS, no hedging** |
| C big strands | "Thin, dark, curved marks are on the boy's cheeks and chin." / "most like loose cut hairs after a haircut" | **"black, whisker-like marks on his cheeks"** | "small hair clippings on the boy's cheeks" | FAIL (whiskers); the strands also read as wrinkles |
| B2 (B iteration 1: longer, thicker strands, uneven coat, a few long strands) | "many tiny, dark, curved hair-like marks" / "most like cut hair clippings" | **"short black hair stubble, with white shaving foam around his chin"** | "tiny hair clippings from his haircut" | worse than B (stubble), dropped |

Notes
- The "shaving foam" in some answers is the blurred white brush in front of the chin in the crop, not the hair. At reel
  scale the brush reads as a brush.
- Iteration: B passed before any iteration. One iteration was tried (B2) and was worse: thicker, darker, denser strands
  pushed it toward stubble. So the fix is fine, short, two-tone, flat strands with skin showing between them.
- My own read (full size and 360 px): B looks closest to `reference/ref-face-24s.png`. It stays clearly cut hair, not
  texture, because the strands are curved, lie in random directions and come in two tones. At reel scale it is light but
  still visible on the forehead, nose bridge and cheeks.
- For the video: Codex redrew the whole crop. B's hair would have to be lifted as a layer (diff against `base.png`
  inside the face mask) or redrawn the same way on each face. That was not done here (video untouched).
- Codex weekly limit: 27 % after the test (4 images).
