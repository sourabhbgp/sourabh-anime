# Animation research (session six, 2026-09-28)

**2026-10-09: the anime-stack plan (Blender first, then Live2D, compositing and the rest) is in `anime-stack.md`.**

**Update 2026-09-30: anime-style lip flap is ADOPTED** (Sourabh approved `lab/lip-flap/`; used on every
talking shot from reel three). Tools: `scripts/align_mouths.py`, `scripts/lipflap.py`; method in
`lab/lip-flap/README.md` and the reel skill, step 6. Puppets, gestures and walk cycles below are
still NOT adopted.

Question: can the reels move like real cartoons (talking mouths, gestures, walking) instead of
still comic panels, with free tools? **Answer so far: no method passed.** Reels stay on the reel-one
comic-panel workflow. Read this page only if the question is reopened. Full notes in `details/`.

## Non-negotiables any future method must meet

- **Same character, same voice in every reel.** The tool must animate our exact drawing and take
  our own audio file (Chinku now, Sourabh's cloned voice later). Tools that invent a voice or
  redraw the character per shot (Google Flow, Grok, text-to-video) are out for talking shots.
- Free preferred. Paid only if Sourabh decides.

## What was tried (clips in `lab/animation-tests/clips/`, how-to in `lab/animation-tests/README.md`)

| Try | Result |
|---|---|
| Painted reel-one panel + drawn SVG mouths, blinks, head nod (HTML/GSAP) | Rejected: mouth first looked out of sync; after a loudness fix still reads as a sticker on a painting |
| Cut-out puppet from a ChatGPT "parts sheet" on magenta (head, torso, arms, legs), gesture swap | Rejected: stiff paper doll |
| Side-view walk cycle from walk parts, room scrolling | Rejected: same |

Useful pieces kept: ElevenLabs `with-timestamps` works with eleven_v3 (per-character timings);
Rhubarb Lip Sync phonetic mode gives varied shapes on Chinku; ChatGPT draws clean parts sheets on
flat magenta; `cut_parts.py` cuts them.

## What the research found

- **Video editors and their MCPs** (Premiere, Resolve, CapCut, Descript, Canva) only cut and
  assemble; none animate a character.
- **Local open-source models** on the M5 16 GB: weak on cartoon faces or far too slow (Wan 2.2 in
  Draw Things about 20 to 60 min per 3 to 5 s clip). Not a main route.
- **Free online** (from 33 YouTube tutorial transcripts): creators use Nano Banana for consistent
  characters and Google Flow or Grok for motion, with the AI's own voice. Tools that take your own
  audio for free (Wan speech-to-video, Kling Avatar daily credits) watermark the output.
- **Paid, best fit** (animate our exact panel with our audio): Hedra Character-3 for talking shots,
  Kling 3.0 with a character reference for motion shots, both drivable by API or MCP (fal,
  Higgsfield). Unproven on painted 2D faces with Hindi audio.
- **Cost if paid** (Higgsfield prices read 2026-09-28; about 10 shots per reel, 3 takes each):
  Kling 3.0 720p about $330 to $450 a month for 30 reels; Seedance 2.0 720p about $750 to $1,000;
  Seedance 2.5 on fal about $2,100. Higgsfield's "unlimited" models do not work through its MCP.

## If reopened, test first

One 5 s clip per candidate, same Beta panel, same Chinku line (`lab/animation-tests/voice/`):
Wan speech-to-video (free, watermark), Kling Avatar (free credits), Hedra (free credits). Judge:
face and style unchanged from the panel, mouth matches the Hindi audio.

## Files in `details/`

- `free-2d-animation-options.md`: first report (code puppets, rigging apps, local AI, parts).
- `animated-story-workflows.md`: editors, MCPs, paid services, consistency ranking, pipelines.
- `youtube-free-animation-workflows.md`: what YouTube creators use, free limits verified.
- `notes/`: raw research notes behind the first report.
