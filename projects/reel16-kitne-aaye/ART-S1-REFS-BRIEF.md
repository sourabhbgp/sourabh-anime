# Reel 16 scene 1: reference pictures into Studio

Never call the advisor. Load `studio`, `reel-art`, `reel-expression`, `continuity-check`. Spec: `director/CAST-S1.md` (follow it exactly); scene use: `director/PLAN-S1.md`.
SAFETY block in `script/script-v4.txt` binds. ONLY these refs: no scene frames. The approved hook refs and H1/H2 are never changed.
1. Add to the refs cut in `board/konte.json` (keep what is there), each with `"scenes": ["S1"]`, plain names: S1-boy-A, S1-boy-B, S1-boy-C, S1-passage-evening, S1-hall-evening,
   S1-papa-evening, S1-sister-evening, S1-props. Mummy is a reuse: copy `S0-mother-evening.png` as slot `S1-mummy-evening`, unchanged.
2. Draw the THREE BOYS FIRST with `scripts/codex_image.py`, max 5 refs per job (`--retries 6`), style and family faces attached, the lead never attached. Then make
   `board/preview/boys.png`: the three side by side (standing + grin + smile just gone), labelled A, B, C. **As soon as that file exists**, write `board/BOYS-READY.md` (3 lines: one
   per boy, pass or what is weak), then go on with the rest without stopping.
3. Then, in order: passage (and its second view as `S1-passage-top`), hall evening, Papa, sister, props.
4. Check each at full size: the boy reads 17 (not 13, not 22), brother of S0-sister and son of both parents, both eyes brown, not the lead; smile-gone face reads hurt, not angry, not sleepy; hands
   five fingers, thumbs right; nothing above the almirah, nothing hanging on that wall; hall matches S0-hall-sofa-day except the listed edits; no text or brand. Max 3 tries each.
5. Append "Scene 1" to `board/REFS-REPORT.md`, one line per picture. Reply only with that path.
