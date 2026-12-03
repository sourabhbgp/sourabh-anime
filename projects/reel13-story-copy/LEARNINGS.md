# Reel 13 "Poora" (burnt tiffin): learnings (closed 2026-12-02)

Posted directly (not a trial) to @sourabh.anime on 2026-12-02 evening: `media/final/poora-final.mp4` (2:09.5), cover A,
caption `CAPTION.md`. Made by copying an AI reference reel (`ref/dl/ref.mp4`) frame by frame, made Indian, our lead
at 11 and the Thoda Waqt mother, poor and dim. Scenes 2 to 6 and five full versions were built in ONE day
(11:00 to 18:40) with parallel agents; Scene 1 alone had taken about 3 h of renders (v1 00:33 to v4 03:19) plus the
board day before.

## What worked
- **Copy the reference frame by frame** (Sourabh 2026-12-01). Each cut: extract the reference frame, attach it FIRST
  as the composition ref, draw ours, show a pair page (ref left, ours right). No story or shot debates: Scene 2 went
  from step 1 to an approved v1 in about 50 min (11:12 to 12:00). The director's restructured plan was dropped.
- **Orchestrator only, agents in parallel.** Planners for Scenes 4 to 6 ran at once; drawing, sound, voice, QA and
  build were separate herdr agents with written briefs (`*-BRIEF.md`). The orchestrator's context lasted the whole day.
- **Keep what worked, change only the listed items.** Each fix round took the last version as the base (Scene 1 v3
  regressed when it did not; v4 fixed only his notes and passed).
- **Partial renders** (`build.py --from/--to`, `v3p-43`, `v4p-end`) and joining unchanged scene files: a part 2 fix
  went from note to new FULL in about 10 min (v4 18:18, FULL-v5 18:28).
- **View copies** (`media/view/`): he watched `PART1-v5`, `PART2-v4`, `FULL-v5`; builders wrote new names elsewhere, so
  a render never changed a file under his eyes.
- **Reusable motion design** (`motionfx.py`: rain only on glass, drops, cloud light, dust, turning fans, micro drift):
  added to every shot without touching the approved drawings.
- **Held-chord music bridges** (`sound/half1/build_half1.py`, `sound/half2/build_half2.py`): every rest in the music
  filled with a held copy of the chord before it, 3 dB under; worst dip in the reel 4.5 dB.
- **One audio QA agent before he hears takes:** measured tone (pitch, word-level spread, voiced share) caught the
  polite bully and whispered words before he did (`voice/s456/QA.md`).
- **He reviews at the end:** at FULL-v5 he said he would be the reviewer and QA stopped. Post went straight out.

## What failed and what it cost
| Failure | Cost | Fix / rule |
|---|---|---|
| Image throttle: about 240 images in under 2 h (peak 136 in an hour) from several agents tripped OpenAI's short 429 limit; Codex hid it in silent ~505 s retries; our 600 s kill-and-resend kept it tripped. 200 of 273 calls after 13:30 were killed | about 2.5 h of slow or dead art (13:30 to 15:55), plus a debug agent (`DEBUG-IMAGES.md`) | `codex_image.py` now has a shared 6-in-flight cap, a 90-per-hour budget and stops on the first 429. Plan the image budget per hour across ALL agents |
| Maa's cheek touch (S3-06) patched three times on the old plate: stiff straight arm, a grip under the jaw, the near hand crossing to the far cheek | about 3 rounds over 4 h (rejected on HALF1-v2, v3, FULL-v1) | Redraw from the reference on the second failure, with the MIRRORED hand (`TOUCH-REDO-BRIEF.md`; option b approved first time) |
| Bully read polite (even word levels) | one voice round | Smug/rude = one or two words punched much louder (loudness dynamics 15 dB or more; polite takes were 10 to 14), drawn words; measure it |
| Scene 3 takes: Maa happy then very sad, the boy very sad | one voice round | One steady middle tone per character for the whole scene; the boy hiding it sounds calm (memory steady-tone-in-scene) |
| Scene 3 too many pauses (41.6 s copied at reference timing) | one retime round (to 24.5 s) | Copy the reference's shots, not its dead air: 0.45 to 0.8 s between speakers, one held beat on the key face |
| Scene 6 voice: too sad (round 1), too normal (round 2), then Scene 1's tone (round 3, approved) | two extra voice rounds | Name the approved take to match first ("the same tone as Scene 1, `voice/s1/son.mp3`") and measure takes against it |
| Tears added where the reference had none (S3-05, S3-06) and red under the crying eyes (S6) | redraws of S6-01/02, pre-tears restored | Tears only where the reference has them; tears and wet eyes only, never red rims or blush |
| Head and hair misaligned in the S2-05 plate (hair piled off the skull, brow over the fringe); every drawing inherited it | one fix agent (`qa/HEADALIGN.md`) | Check the head on the PLATE at full size before drawing on it; fix the plate once, paste with one fixed matte |
| Ending: a posed wide where the boy looks into the camera and smiles; then an outpaint pull-back that shrank his body next to a huge bully | two rounds (PART2-latest, PART2-v3), about 1 h | Never let a character look at the camera; for a pull-back, draw the end wide as a proper frame (scale from an approved two-shot), get it approved as a still, then zoom from the close into it. Outpaint fails on scale |
| Music dropped to near silence after Scenes 1 and 2 and under the key lines | one sound round per half | Music never drops: at most 8 to 10 dB under its running level; bridge the track's own rests |
| Full re-renders for one-shot fixes (a scene about 7 min, chained joins) | minutes per round, many rounds | Render only the changed shots or scene, join the rest |

## Rules for the next reel
1. Copying a reference: frame by frame, reference frame first in every job, pair page before he sees it; trim the
   reference's dead air, keep its shots and its tears.
2. Orchestrator only; every job is an agent with a brief; the agents run in parallel; he sees every version.
3. Image budget: under about 90 images an hour and 6 in flight across ALL agents; the job that blocks him goes first.
4. Second failure on a frame: stop editing, redraw from the reference (or one approved key frame).
5. Voices: set each character's one tone for the whole scene before recording; name the take to match; audio QA
   measures before he listens.
6. Builds: render only what changed; he watches copies in `media/view/`, never a file a builder writes.
7. Music: one bed, never drops, rests bridged; checked by a measured dip table.
8. Endings: no card, no narrator, nobody looks at the camera; CTA pills fade in together, softly.
