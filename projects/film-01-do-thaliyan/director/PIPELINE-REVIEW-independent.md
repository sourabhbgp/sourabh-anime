# Independent pipeline review: Scene 1 wave 1

Read-only review, 2026-11-13. Cost unit = **M input-equivalent
tokens** (cache read x 0.1, cache write x 1.25, output x 5), so the three kinds add up.

## (a) Diagnosis

**Totals (14 worker sessions + orchestrator):** 1,216 turns, 374 M cache read, 9.9 M cache
write, 1.62 M output = **57.8 units**. Cache read 65%, cache write 21%, output 14%. 321 Codex images.

| Phase | Units | Share | Images |
|---|---|---|---|
| 3 wave builders | 20.6 | 36% | 196 (plan for these cuts: 57) |
| Wave checker (10 check passes, one session) | 7.1 | 12% | |
| 3 pilots + pilot checker | 13.9 | 24% | 62 |
| Master fixer + checker | 3.2 | 6% | 56 for 23 masters |
| Orchestrator (303 turns, average context 305k) | 10.9 | 19% | 7 |
| Plan, taste, sound, assembly | 2.3 | 4% | |

Where it went:

1. **Context size, not work.** Sessions start at 66k; the long ones end at 360k to 658k. Builder G1 averaged 407k per
   turn; at 130k the same turns cost a third.
2. **Images held in context.** About 925 image reads by workers, about 3.5k tokens each, re-read on every later turn:
   close to half of a builder's or checker's context growth.
3. **Cache rebuilt after sleep.** 10 full rewrites of 330k to 500k contexts in the four wave sessions: 5 units (9% of
   everything).
4. **Rework.** First-round fails: pilots 12, masters 19 of 23, wave 28 rows = 59. By cause:
   - **Facts not locked in screen terms before drawing: about 34 (58%).** Mat row, lota and ring place, pallu side,
     plate side, where she kneels, hot or cold food, door swing.
   - **Machine-measurable: about 18 (30%).** Registration drift, size jumps, straight matte edges, plate changed
     outside the figure, tone step.
   - **Eye only: about 7.**
5. **Fixes made new fails.** G1 took 5 check passes; R1 to R6 were all created by the fix before. "Second fail =
   switch method" was applied per drawing, never per cut.
6. **Three builders, three toolkits** (`g1lib`, `g2/lib + comp`, `g3lib + g3tools`): about 2,900 lines for the same jobs.
7. **Images spent on masks and a bug.** G1 used about 40 Codex images as alpha masks (G2 did that free with rembg).
   `codex_image.py` checks "output exists" AFTER generating (line 185): 10 images thrown away after the sleep.
8. **S1-03 was a framing choice.** The board framed hands and knees; TOP-N showed her whole mat, so a full top-view
   figure was drawn: 4 fix rounds.

## (b) Changes, ranked

| # | Change | Saving (rough) | Quality risk |
|---|---|---|---|
| 1 | **Small sessions.** One builder session per cut family (cuts sharing one base drawing, 1 to 3 cuts). A fresh session for every fix round and every check pass. Hand-off by files only, one after another | 30 to 35% of wave tokens | Low: shared memory moves into the card and the library |
| 2 | **Cut card before any image** (15 lines: crop on the master, who is where in screen terms, which hand and side, eye direction, prop states, the neighbour cuts, the one base drawing, image budget). One fresh text-only check of all cards against stage sheet and ledger | About 15% tokens, 40 to 60 images | None, quality rises |
| 3 | **One shared library before wave 2**, merged from the three toolkits: register, figure-only matte, tone match, paste, comp from JSON, render, strips | About 30% of builder output | Low |
| 4 | **`cutcheck.py` gate** before "done": length, duplicate frames, centroid drift between drawings, figure and plate size, plate difference outside the matte, straight lines and holes in the alpha, tone step at swaps | One check and fix round per group, about 10% | None while the eye check stays |
| 5 | **Image-read diet.** Judge on 1:1 crops of the changed region plus one strip per cut; whole frames only first and last | 15 to 20% of cache read | Low as 1:1 crops; medium if it becomes thumbnails |
| 6 | **Two fix rounds per cut, then simplify** (crop to the board framing, fewer poses) or Sourabh decides | About 3 units, 15 to 20 images per G1-type cut | Low |
| 7 | **Mattes local first** (rembg, difference from an empty plate), Codex mask only if both fail. Make `codex_image.py` skip before calling | 35 to 45 images per wave | Low: gate 4 catches bad mattes |
| 8 | **Keep the Mac awake** in a wave (`caffeinate`) | Up to 5 units | None |
| 9 | **Orchestrator diet.** New session per wave from a STATE file; no polling in a 300k context | About 5 units per scene | None |
| 10 | **Lean worker start.** No unused MCP servers; the cut's plan rows and a short METHOD card, not the whole plan and pilot notes | 3 to 5% | Low |
| 11 | **Milkman colour sheet approved before wave 2** (no master yet, four cuts need him) | 10 to 20 images | None |

Wave 1 cost about 1.55 units and 8.9 images per cut. With 1 to 7, a fair wave 2 target is 0.6 to 0.8 units and 5
images per cut (about 65 images for 13 cuts).

## (c) What must NOT be cut

- The independent checker, fresh eyes, full size: 59 real fails the builders' own checks missed, 1 misread.
- All 10 questions on every CHANGED cut at re-check (fixes create new fails). Unchanged cuts: file hash only.
- Every drawn swap stepped frame by frame at 1:1.
- A pilot for each NEW method only: in wave 2 the walk (S1-34) and the lip sync (S1-37).
- Floor-plan master first; character sheet on every image of that character; one base drawing per camera.
- Sourabh's approvals; the S1-17 drawing count (32 drawings make the rise fluid).

## (d) Leaner pipeline

1. Once, before the wave: shared library, `cutcheck.py`, METHOD card, tool fix, milkman sheet.
2. Director session writes the cut cards (framing by crop first, image budget per cut).
3. Fresh text-only checker on the cards.
4. Builder session per cut family: base drawing first, checked at full size; edits of that base; local mattes;
   library comp; `cutcheck.py` green; short NOTES.
5. Fresh checker session per family: 10 questions, report rows.
6. Fresh fixer session with only the failed rows; gate, then checker on changed cuts. Round 2 fail: simplify, or
   Sourabh decides.
7. Assembly script, one QA at the end, Sourabh sees the wave.

## Against the orchestrator's analysis (`PIPELINE-S1-WAVE1.md`)

**Agree:** rework is the main cost; shared library; machine pre-check; fresh fix sessions; fewer image reads.

**Disagree:**
- **Its token table is about 3 times too high** (980 M cache read, 4.8 M output). The logs repeat one message's usage
  on every content block; counted once per message id it is 374 M and 1.62 M. The shares hold.
- **"Most fails were machine-detectable":** about 30% overall, half in the wave. The largest class (58%) is facts not
  locked before drawing, so the cut card ranks above the machine check.
- **"Whole-figure edits as THE default" is too blunt.** Whole-figure drawings failed G1 round 1 on print and size
  (rows 2, 11, 15); fixed-region pastes work for faces, eyes and still legs. Better rule: every pose is an edit of
  ONE base, pasted through the figure outline; split a part only where the rest does not move.

**Missed:** the sleep rewrites (9%); the checker's single 512k session; no round limit per cut; 3.4 times the image
plan with no per-cut count; mask images and the tool bug; the S1-03 framing; the milkman sheet; three builders side by
side produced the three toolkits.
