# Reel 16, the ending: the 8 reference sheets (refs only, no scene frame). 2026-12-21
Worker agent: never call the advisor, start no other agents; if stuck, write it down and stop. Commit nothing, post nothing. Paths from `projects/reel16-kitne-aaye/`; `docs/`, `.claude/`, `brand/`, `scripts/`, `studio/` are in the repo root. The other art agent works beside you: touch only your own sheets. **Never edit `board/konte.json`:** all 8 slots are in it.
Load `studio`, `reel-art`, `reel-expression`, `continuity-check`, `cinematic`. Spec, binding: `director/CAST-S6-S8.md`, every must-check point; `director/PLAN-S6-S8.md` appears soon and shows the use of each sheet. `DECISIONS-S3-S5.md` for old corrections. The SAFETY block of `script/script-v12.txt` binds every picture.
| Agent | Sheets, in this order |
|---|---|
| `r16-arta` | `S7-photo` (first: it must be him), then together `S6-papa`, `S6-mummy-sister`, `S6-places` |
| `r16-artb` | together `S8-parents`, `S8-passage-day`, half B of `S8-sister`; then half A of `S8-sister`; then `S8-hall-day` when `S7-photo` is in its slot |
**How**
1. Image jobs: `video/s1/workA/img.py` (no `board` key; max 5 reference images per job). Tries go to `board/refs/s6/`, `s7/`, `s8/`; copy the best to `board/frames/<slot>.png` (tmp file + rename). Send every picture that does not depend on another in one job file (`--max-parallel 3` each, so 6 for both of you). Shared cap 90 image starts an hour. Never kill a process that is not yours, never overwrite an approved file.
2. Start from the approved pictures the cast names. Draw several poses as separate pictures when one image makes them small or sloppy, set them side by side in code, and keep the singles. Max 4 tries per picture; a second fail on the same fault = another method.
3. Look at every try at full size yourself: same faces, ages, line and flat colour as the approved sheets; gold RIGHT eye of the lead (picture left from the front), never mirrored; every hand a thumb and four fingers, thumb on the right side; the ball only in Papa's RIGHT hand; no text; no ceiling, fan, hook, cord, bolt, latch, handle; nothing hangs but the garland.
4. Faces: Papa's smile leaving is puzzled, never frightened. Papa breaking reads at phone size as a father crying: mouth and jaw visible, no red round the eyes.
5. Check headless (ui-testing skill) that your sheets show at localhost:4747.
Report LAST: `board/REFS-S6-S7.md` (arta) or `board/REFS-S8.md` (artb), max 12 lines: tries, what is weak, what you did not check; no praise. Reply only with that path.
