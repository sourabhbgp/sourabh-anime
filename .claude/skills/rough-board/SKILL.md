---
name: rough-board
description: Use when a story or script needs to be seen before it is built: drawing a rough storyboard or cut sheet for a reel or a YouTube film, re-timing or re-staging shots, or when Sourabh says he is "going blind", wants to "see how it looks" first, or comments on board cut ids (C004, C012).
---

# Rough board (see the story before building it)

**Goal:** the whole story as rough grey pictures on one HTML page, so Sourabh can read it, change it and read again, cheaply,
before any final voice, art or scene work. A board frame is a thinking tool, never final art. It must look unfinished.

Not here: writing the script (`reel-script`), shot craft (`reel-direction`, read it for staging rules), final art
(`reel-art`). Research behind this skill: `docs/research/reports/Animation pipelines idea to film.md`.

## The board folder

`projects/<story>/board/`: `cuts.json` (the cut sheet, the only source), `frames/<id>.png`,
`out/sheet.html` (every cut in order, scrolls like a webtoon), `CHANGES.md` (one entry per round).

## The cut sheet (`cuts.json`)

```json
{
  "title": "Tiffin", "aspect": "16:9",
  "characters": {"MUMMY": "Indian mother, about 45, hair in a low bun, saree with a wide dark border"},
  "places": {"KITCHEN": "small Indian home kitchen, steel utensils, window over the stove, morning"},
  "cuts": [{"id": "C001", "scene": 1, "secs": 4, "place": "KITCHEN", "shot": "wide",
            "picture": "MUMMY at the stove on the left looks back at BETA, at the table on the right on his phone",
            "line": "MUMMY: Beta, tiffin le ja.", "sound": "pressure cooker whistle"}]
}
```

- `aspect`: `16:9` for YouTube films, `9:16` for reels.
- `characters`: one fixed look per person, starting with what they are ("Indian mother, about 45, ..."): the name
  is never sent to the model (it drew "Mummy" as an Egyptian mummy), the first phrase stands in for it. Never edit a
  look mid-board: it is what keeps people recognisable from cut to cut.
- `picture`: one idea per cut. Say who is where (left, right, near, far), which way they face, the action, and the
  emotion in face words ("eyebrows lowered, mouth closed"). Names in CAPS exactly as in `characters`.
- `line`: romanized Hindi, speaker first. Empty for silent beats. `sound`: only when it carries story.
- `secs`: about 2.5 Hindi words per second plus 0.5 s; silent reactions 1.5 to 3 s; emotional holds 3 s or more;
  establishing wides at most 5 s. Most cuts land between 2 and 8 s.
- Ids are stable: a new cut between C004 and C005 is C004b. Never renumber, his notes point at ids.

## Draw, cut, show

```bash
python3 .claude/skills/rough-board/scripts/board.py projects/<story>/board          # draw missing frames
python3 .claude/skills/rough-board/scripts/board.py projects/<story>/board --only C004 C007   # redraw
python3 .claude/skills/rough-board/scripts/sheet.py projects/<story>/board          # out/sheet.html
```

Local model FLUX.2 klein 4B via mflux (default; `"model": "z-image"` keeps Z-Image Turbo), 20 to 30 s a frame, free.
A character with a trained LoRA is drawn with it whenever their name is in the `picture`: give them
`{"look": "...", "lora": {"path": "<abs path>", "scale": 1.0, "trigger": "leadboy"}}` instead of a plain look string
(the lead: klein-v1, `lab/open-image/train/lead/klein-v1-out/klein-v1/leadboy_klein-v1/leadboy_klein-v1.safetensors`).
The LoRA face holds in greyscale (tested 2026-10-26), but the lead comes out cleaner than the rough cuts around him.
A cut can set its own `"aspect"` (a 9:16 reel inside a 16:9 film).
A pure black or other hand-made frame: save `frames/<id>.png` yourself first, the script skips cuts that have one. The sheet works before
every frame exists: missing cuts show an empty box.

A full board runs about 1 minute a frame: start it in the background. `frames/` and `out/` are made for you.
`places` works like `characters`: name the furniture once ("one long grey sofa") and it stays closer to the same.
`shot` is a hint the model often ignores; if the size matters, say it in `picture` too ("her face fills half the frame").
**Write `picture` in camera language, not stage directions** (2026-10-26, A06 test: the same 4B model matched
ChatGPT's dynamic lean-in once the prompt changed). Name the lens and distance ("wide-angle lens very close to
him"), what is foreshortened or cropped ("his near forearm reaching toward the camera, cut by the bottom edge"),
where the face sits ("large in the upper half"), and depth ("the room behind him smaller and softer"). Keep
`characters` looks to head and top only: naming shorts or shoes pulls a close shot back to full body.
**Same place across cuts:** draw one anchor of the place (ChatGPT, or the best local frame), then make the other
cuts there with `mflux-generate-flux2-edit --image-paths <anchor>` + the LoRA ("same room, same style; new
camera: ..."): the room, light and props carry over (A06 test, image 5).

Check each frame for four things only: the right people (each reads as their `characters` look: a bandaged or
extra person fails), on the right sides, doing the action, with the emotion readable. Ignore wrong props, faces and
clothes that drift, hands and background detail unless the story turns on them.
A redraw is a new seed with the same text. A frame that fails twice has a text problem, not bad luck: rewrite its
`picture` simpler (fewer people, one action). Never mention someone who is not in the shot ("BETA is not here yet"
draws Beta): describe only what is visible.

**Every story frame is drawn by the local model** (Sourabh 2026-10-26). ChatGPT images are references only: list
them in `"references": [{"path", "note"}]` (they get their own tab on the sheet) and use one as a cut's `"anchor"`
(`board.py` then draws a klein edit of it: same room and style, new shot from `picture`).
**Motion graphics** go in a cut's `"motion"`: `note` (how it moves, with timings), `layers` (the style frame) and
`states` (2 or 3 moments, e.g. start / middle / end). Layer types are listed in `scripts/sheet.py`. Pictures inside
the graphics (a phone screen, a face flash) are local drawings in `art/`.
Show Sourabh the sheet only (drawings on an HTML page). **Never make a video, animatic or MP4 of the board**
(Sourabh 2026-10-26: "do not create a video out of it"). He comments by cut id. Each round: change `cuts.json`, redraw
only the named cuts, rebuild, write what changed and why in `CHANGES.md`. When he says it is locked, the board is
the brief for final voice and art: every final panel is briefed from its board frame.

## Keep it rough

| Board frames are | Board frames are not |
|---|---|
| greyscale pencil sketches | coloured, inked or polished |
| plain frames with the line as a caption | comic pages with speech bubbles |
| from the local model | from ChatGPT (final art only) |
| redrawn when the staging is wrong | rerolled for looks, upscaled, face-fixed or lip-flapped |

Colour, if a scene needs a mood decision, goes in a separate row of one small colour frame per scene, never on the
board itself.
