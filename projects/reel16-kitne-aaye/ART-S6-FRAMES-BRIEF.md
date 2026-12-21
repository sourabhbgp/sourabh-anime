# Reel 16, scene 6 and the door in the morning: the stills. 2026-12-21
Worker agent: never call the advisor, start no other agents; if stuck, write it down and stop. Commit nothing, post nothing. Paths from `projects/reel16-kitne-aaye/`; `docs/`, `.claude/`, `brand/`, `scripts/`, `studio/` in the repo root. Another artist works beside you: touch only your pictures. No `rm` with wildcards; write into new folders.
| Agent | Pictures (stills list at the end of `director/PLAN-S6-S8-R2.md`) | Work folder | Report |
|---|---|---|---|
| `r16-bed` | S6-1, the bed (S6-1-01 to 13) | `board/work-s6a/` | `board/FRAMES-S6-1.md` |
| `r16-pass` | S6-2, the door at night (01 to 08), and S6-3, the morning, up to the palm on the door (01 to 07) | `board/work-s6b/` | `board/FRAMES-S6-2.md` |
What comes after the palm (Papa's face, the fall) is planned by someone else now: do not draw it.
Load `studio`, `reel-art`, `reel-expression`, `hand-action`, `continuity-check`, `cinematic`. Binding: `DECISIONS-S6-S8.md` points 1 to 3 (win), then `director/PLAN-S6-S8-R2.md` (percent table, shot table, times), `director/CAST-S6-S8.md` sheets 1 to 3, SAFETY of `script/script-v13.txt`. Approved sheets: `S6-papa`, `S6-mummy-sister`, `S6-places`; notes and singles: `board/REFS-S6-S7.md`, `board/refs/s6/`. Never draw a face, place or prop that is not on an approved sheet.
Method that worked: `board/FRAMES-S2R3B-REPORT.md`, `board/FRAMES-S5.md`: one master per picture, masked in-place edits registered to it, layers, code grades, 2x upscale.
**Images:** `video/s1/workA/img.py`, max 5 refs a job, independent pictures in parallel, `--max-parallel 3` each. 90 starts an hour for all agents. Masters first, then edits. `THROTTLED`: wait.
1. One rough composition per master first, checked against the percent table at phone size, then full size.
2. Built for animation: room and bodies locked to the pixel; heads locked between face states (only eyes, brows, mouth change); hands and ball on their own layers with whole edges. No warps, no breath by stretching. Second fail on the same fault = another method. Max 4 tries.
3. Known weak spots to solve in the frame: Papa's little finger in body c; the ball fills the hollow of the quilt; Papa's size against the door and his hand on the wood; he covers the place where a handle would be; Mummy's second face a little calmer than on the sheet.
4. Every hand a thumb and four fingers at full size; ball only in his RIGHT hand; no handle, bolt, hinge; nothing hanging; faces read at 1/8 size; night is colour, not black.
5. Slots: write your own cuts into `board/konte.json` (read fresh, write once by tmp file + rename; the other artist does the same with his): ids as in the stills list, plain names, status to review.
6. `board/preview/s6a-sheet.png` or `s6b-sheet.png` (max 1600 px wide): your pictures in film order with time, words, one plain line each. Report LAST, max 15 lines: weak spots, layers list for the builder.
