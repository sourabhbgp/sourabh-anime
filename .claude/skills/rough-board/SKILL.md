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
- Ids are `S<scene>-NN` (S1-01, S2-07; Sourabh 2026-10-27), and each cut's `"scene"` name ("Scene 2: The roast")
  becomes a tab on the sheet. Ids are stable: a new cut between S1-04 and S1-05 is S1-04b. Never renumber, his notes
  point at ids (one clean renumber is allowed when a scene is locked, before final art).

## Draw, cut, show

**Every board frame is a ChatGPT grid panel** (Sourabh 2026-10-27: the local model cannot match ChatGPT's faces and
accuracy, and mixing the two shows). Local drawing (`scripts/board.py`, FLUX.2 klein + LoRA) is parked until he decides
how to use it. Load `reel-art` first and count the grids before generating.

1. **Anchor the place once.** Upload the real panels of the place and cast (for a story that continues a posted reel,
   that reel's own art) and ask for a pencil 2x2: the empty place, the place with each character. Save in `refs/`.
2. **Four cuts per image:** a 2x2 grid of equal 16:9 (film) or 9:16 (reel) panels, one cut per panel. Independent
   grids run in 2 tabs at once; follow-up grids go in the same chat so the style holds.
3. **Crop and place:** `scripts/crop_grid.py chatgpt/grid-A.png chatgpt O01 O03 O04 O05` (needs numpy and PIL), copy
   each panel to `frames/<id>.png`, and record the model in `sources.json` (`{"O01": "ChatGPT"}`).

```bash
python3 .claude/skills/rough-board/scripts/sheet.py projects/<story>/board           # out/sheet.html
python3 .claude/skills/rough-board/scripts/sheet.py projects/<story>/board --watch   # live while frames land
```

Each cut reads top to bottom: id, chips (shot, length, timecode) and verdict; dialogue as speech boxes (`"names"` in `cuts.json` turns cast ids into the names he reads: OLDBOY is "Old Sourabh"); sound; motion; the shot brief last, small. Every frame on the sheet carries its model label (`sources.json`); `"versions": [{"dir", "label"}]` in `cuts.json`
shows older versions of a cut as small labelled pictures beside it. Verdicts go in `checks.json` (green passes, red
redraw with the reason). Stop the watcher and close ChatGPT tabs when a round is done: the Mac has 16 GB.

**Brief each panel in camera language**, not stage directions: lens and distance, what is cropped, where the face sits,
depth. Write every hand (which hand, doing what; "exactly two arms each" when two people touch). Looks carry no colour
words on a greyscale board ("navy" printed a blue shirt). Say "no tears" and "face dry" on any hit, dizzy or sad beat:
dizzy-after-a-slap drew tears twice. Describe only what is visible ("nobody in the doorway, only her shadow").

Check each frame for four things only: the right people (each reads as their look: a bandaged or extra person fails),
on the right sides, doing the action, with the emotion readable. Ignore wrong props, faces and clothes that drift,
hands and background detail unless the story turns on them (the table in "table nayi hai" does). A panel that fails
twice has a text problem: write it simpler (fewer people, one action).

**Motion graphics** go in a cut's `"motion"`: `note` (how it moves, with timings), `layers` (the style frame) and
`states` (2 or 3 moments). Layer types are listed in `scripts/sheet.py`. **No sticker-style information** (counters,
labels, stamps, info bars) until Sourabh says so (2026-10-26): carry it in-world or with film language, e.g. the
`pause` layer (dark yellow tint, see-through pause icon, stopped player bar) for a freeze.
Show Sourabh the sheet only (drawings on an HTML page). **Never make a video, animatic or MP4 of the board**
(Sourabh 2026-10-26: "do not create a video out of it"). He comments by cut id. Each round: change `cuts.json`, redraw
only the named cuts, rebuild, write what changed and why in `CHANGES.md`. When he says it is locked, the board is
the brief for final voice and art: every final panel is briefed from its board frame.

## Keep it rough

| Board frames are | Board frames are not |
|---|---|
| greyscale pencil sketches | coloured, inked or polished |
| plain frames with the line as a caption | comic pages with speech bubbles |
| rough pencil panels (ChatGPT) | final colour art |
| redrawn when the staging is wrong | rerolled for looks, upscaled, face-fixed or lip-flapped |

Colour, if a scene needs a mood decision, goes in a separate row of one small colour frame per scene, never on the
board itself.
