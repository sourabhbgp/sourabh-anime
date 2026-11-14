# Continuity process for board image generation (proposal)

Independent advisor pass, 2026-11-12. Text only. For Sourabh to adopt or reject. Scope: stop the big, obvious
errors (wrong geography, prop state, things appearing or vanishing, wrong person, face or place) before an image
is made. Small detail (drifting props, hands, textures) is out of scope.

## 1. The workflow (facts in one table, prompts built from it, a clean set picture attached, text check first)

| Step | Who | What | Images |
|---|---|---|---|
| 1. Stage sheet | Orchestrator | One page of fixed set facts (section 2A) | 0 |
| 2. Set masters | Drawer, then **Sourabh approves** | Clean, empty pictures of the set that match the stage sheet | 1 to 2 |
| 3. State ledger | Orchestrator | One row per cut: where she is, what each plate holds, door, light (2B) | 0 |
| 4. Grid plan | Orchestrator | Grids split by the rules in 2C, in dependency waves | 0 |
| 5. Prompts | Script, not by hand | Each prompt = stage facts + that grid's ledger rows + the action | 0 |
| 6. Pre-flight | Checker (text only) | Each prompt read against stage sheet and ledger (section 3). Fail = rewrite, not generate | 0 |
| 7. Generate | Drawer | Wave by wave; grids inside a wave run in parallel | the grids |
| 8. Post-check | Checker (looks at images) | Six yes/no questions per panel from the ledger (section 4) | 0 |
| 9. Redraw | Drawer | Only failed panels, once (section 4) | few |
| 10. Board page | **Sourabh approves** | E-konte page; panels that still fail are marked, not hidden | 0 |

- **Orchestrator** (main session): writes the stage sheet, ledger and grid plan. **Drawer** (art agent): runs the
  jobs and crops, never changes a prompt's facts.
- **Checker** (one fresh agent, read-only): steps 6 and 8. It reports pass or fail against the ledger only, never
  redraws, never comments on taste, style or small detail. This keeps your rule: you approve images.
- **Sourabh sees** only the set masters (once per place) and the finished board page.

## 2. What is written before generation

**A. Stage sheet (fixed for the whole scene, about 15 lines).** Only things that never change:
- Floor plan in screen terms: door right, her mat next to the door, his mat by the post, post, bulb, step, gap left.
- Door: which side the hinges are on and whether it swings in or out. (Not written today, so it differs by grid.)
- Distances that matter ("mats are one step from the door") and where each camera code stands on the plan.
- The never list (no plate off a mat, no house beside hers, no map view, tin roof) and one face file per person.

**B. State ledger (one row per cut, fixed words only).** This is the new piece. Columns:

| Cut | Time | Amma is | Her plate | His plate | Steam | Door | In frame | Enters from |
|---|---|---|---|---|---|---|---|---|
| S1-03 | night 1 | kneeling at mats | hands, then her mat | hands, then his mat | full | open | hands, 2 mats | right |
| S1-18 | night 3 | on threshold, back to us | in her hand | his mat, FULL, cold | none | open | her, his plate | none |
| S1-26 | morning | indoors | indoors | his mat, EMPTY, clean | none | closed | plate, sparrow | left |

Each cell uses a short fixed vocabulary (his plate: in hands / full hot / full cold / empty clean). A cut inherits the
row above unless something on screen changes it. Put it in `konte.json` per cut so the prompt script prints it.

**C. Grid rules (how cuts are packed into images).**
1. **One grid = one camera and one unbroken stretch of time.** No "later that night" and no "new shot" inside a grid.
2. **One continuous action, fixed panel count, named end state.** One flowing paragraph (what fixed S1-03), then
   "exactly 8 panels" and one short line per panel saying only how it ENDS. The model never chooses the count.
3. **The destination is in frame.** If a thing is carried, where it goes must be visible, or the shot is planned
   wrong: fix the plan, not the image.
4. **State every fact the model could guess:** a visible plate's fill, the side a hand enters from.
5. **Waves.** Wave 0: set masters. Wave 1: the first grid of each camera (parallel). Wave 2: grids later in time or
   rhyming a wave 1 frame (morning versions), each with its approved wave 1 panel attached. Chaining stays, so does parallel.

## 3. What is attached to each prompt, and the pre-flight check

**Attach, at most four files:**
1. The **set master** for that camera (approved, empty of people and food). An image fixes space better than words.
2. The **face master** of each person in the grid, and no other picture of them.
3. The **previous approved panel** from the same camera or the instant before (wave 2 only).
4. A **style sample with no story props in it** (a bulb, dog or lane panel).

**Never attach** a picture the prompt asks the model to partly ignore, or one showing a state the grid must not have.

**Pre-flight (text only, per prompt, by the checker). Any "no" blocks generation:**
1. Does every visible plate, the lota, the door and the steam have its ledger state written in the prompt?
2. Is each person's position named on the floor plan, and is the place they move to in frame?
3. One camera and one time span in this grid?
4. Does anything in the action contradict the ledger row before or after it?
5. Is every attached file free of a state this grid must not show?
6. Is the panel count fixed, with an end state per panel? (No images spent; Codex CLI can be a second reader.)

## 4. The cheap check after, and redraws

**Post-check, eight questions per panel, answered yes or no from the ledger row. Nothing else is judged:**
1. Right people, and each reads as their master, including any PART of them (hair, bun, saree print, blouse,
   build), not only the face? Same size and same clothes in every panel of one camera? 2. Each person where the ledger says, facing the right way?
3. Each plate, the lota and the steam in the ledger state? 4. Door in the ledger state?
5. Nothing the stage sheet forbids, nothing the row lists missing? 6. Same set as the master (door, mats, post)?
7. Body possible? Every hand joined to a body (in frame or hidden behind something solid), no extra or
   missing hands, no head turned past profile without the body turning, nothing floating. Big errors only.
8. Floor levels right? Room floor = verandah floor; the doorway bottom (sill) is level with the mats and the
   base of the wall; anyone in the doorway stands on it, never sunk below the verandah line.

The checker looks at each grid at full size, once, and writes one line per failed panel: id, question number, what
it sees. Anything outside the eight questions is not a fail. **Redraw rules:**
- **State fail on a correct picture** (full vs empty, steam, door): edit that single panel, changing only that thing.
- **Space or pose fail** (she walks the wrong way): the text was wrong. Rewrite the action, then draw only that
  cut's panels as a small grid with the set master and the neighbouring approved panel attached.
- Never rerun a whole 8-panel grid for one bad panel. One redraw round only; a second fail goes to you marked red.

## 5. Why the listed errors happened (they are plan and prompt errors, not model accidents)

| Error | What allowed it |
|---|---|
| S1-01 P3, S1-02: Amma walks out past the post | The shot was "close at her door"; the mats were not in frame and no line said where they were. The prompt that drew it had no geography rule. The redo added the rule and the previous panel |
| S1-18 P3: plate already empty | The panel sat as a "new shot, later" at the end of a face grid, with no place block, and said only "his plate left on the verandah". Fill state was never written |
| First S1-03: plates appear and vanish | Eight separate panel descriptions; the model drew eight unrelated pictures |
| Plate in the yard, neighbour houses, wrong roof | The fact lived in a document or in your head, not in the prompt, and no set picture was attached. The place also changed four times after drawing had started |
| Face drift | Frames were drawn before the face master existed; small and far faces used no reference |

Under all of them: no ledger of what changes; no clean picture of the set (`anchor-lane.png` shows a stool, a pot
and plates that every prompt tells the model to ignore); 16 grids run in parallel with nothing chained; and the
plates-on-mats grid attached to every job as a "style sample", even where plates must be cold, empty or gone.

## 6. Answers to your direct questions

- **Add a QA agent?** Yes, one, but narrow: the checker above. Its most useful half is the text pre-flight, which
  costs nothing. A general review agent is what made 50 images out of 10; this one cannot ask for redraws on taste.
- **"Paying twice"?** The log shows 1% of the weekly limit after 42 calls. Your eye time is scarcer than quota.
- **Adopt, by value for effort:** ledger in every prompt, clean set master, one camera and time per grid, text
  pre-flight, waves, post-check. Skip: chaining one panel per image (too slow for 104 rough panels).
- **Limits:** the model will still sometimes ignore a written fact (the post-check is for that); taste stays yours.

## 7. Scene 1, now (104 frames exist)

1. Stop new waves. Write the stage sheet and the 42-row ledger from `EKONTE-S1.md` (text, about an hour), deciding
   the open set facts as you go: door hinge side and swing, exact mat places.
2. Pick or draw one clean empty verandah master (wide front, night) and one overhead; you approve them.
3. Run the post-check once over the current 104 frames against the ledger (no images), then redraw only the fails,
   grouped by camera into a few small grids, with the new attach rules. Then the board page comes to you.
4. If it works, move sections 2 to 4 into the rough-board skill. Until you say so, no skill changes.

## 8. Body rules (added 2026-11-12, Sourabh)

Prevention is in the prompt, not in an extra check: `build_prompts.py` adds a fixed BODY block to every prompt
(hands joined to a body or hidden behind something solid, head turn at most to profile with the shoulders, to show
more face the body turns, nothing floats). The plan must not ask for an impossible pose (camera behind her and her
face seen). Post-check question 7 is answered in the same single look as the other six; no new pass.
Floor levels (added 2026-11-12, Sourabh): LEVELS line in PLACE (same floor height, hand-high sill) and question 8,
in the same single look.

## 9. Production (added 2026-11-13, Sourabh)
The process now lives in the repo skill `continuity-check` (`.claude/skills/continuity-check/`: SKILL.md, checker
brief template). Production adds two questions to the same single look: **9** no double head or ghost at any change
(every state registered on one locked head), **10** the plate is pixel-identical under every edit and layer (no
shimmer, seam or mask edge). Every production batch (set masters, key edits, in-between and patch sheets, each
pilot render) passes the checker before it is composited or shown.
