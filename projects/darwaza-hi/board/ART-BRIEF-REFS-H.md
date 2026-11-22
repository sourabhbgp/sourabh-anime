# Art brief: the Hook's characters and places (Darwaza, step 1)

Follow `studio/CONTRACT.md`. Board: `projects/darwaza-hi/board`. Load these skills first: `reel-art`,
`reel-expression`, `continuity-check`. You are a worker agent: never call the advisor.
Generate with `scripts/codex_image.py` (jobs file in `projects/darwaza-hi/board/work/`, `"board"` set, `out` = the
slot from konte.json's S0-REF cut, a one-line `note` each). Read `konte.json` (S0-REF panels) and `DETAILS.md` first:
the director's floor plan is the law for the hall.

## The only references allowed
- Mummy's face and drawing style: `projects/thoda-waqt-hi/board/frames/S0-mother.png` (Sourabh approved her last reel).
- Room painting style: `projects/thoda-waqt-hi/board/frames/S0-entrance.png`, `S0-kitchen.png`.
- Nothing else. NEVER upload an image that has a mistake in it (reel-art rule).

## Three pictures
1. `S0-mummy-old` "Old Mummy" (16:9 sheet, plain light neutral background, no text): the SAME woman as S0-mother,
   12 years older, about 60. Same face shape, eyes, nose, bindi and sindoor line; grey running through her hair, now in
   a neat low bun; thin gold reading glasses; a faded cotton saree in soft muted colour; a warm winter shawl over her
   shoulders; a little thinner, gentle age lines. Full body front, side, seated at a small dining table (hands on the
   table), and a large face close-up on the right with a soft, hopeful look. Clean ink, flat cel colour, one shadow
   tone, exactly S0-mother's style.
2. `S0-hall-evening` "The hall, present evening" (9:16, character-free master): the reel's one fixed set, as
   DETAILS.md lays it out (camera on the inner side looking toward the front door; near left his chair, back to us,
   with a mustard hand-knit sweater hung on it; middle the small dining table and her chair facing us; far upper right
   the front door with a doorbell box above it, a shelf beside it with a tall stack of unopened parcels, a window to
   the lane; a small framed photo of Papa on the back wall, no garland). Present day, evening: cool blue dusk in the
   window, one warm lamp pool. Lived in and tidy, comfortable middle class. Painted like S0-entrance, same style family
   as the characters. Wide enough that later frames are crops or edits of it.
3. `S0-hall-floor` "The hall from the floor" (9:16, character-free): the same hall, same evening light, camera on the
   floor tiles looking at the front door: floor tiles huge and near, the door far and small as DETAILS.md places it,
   the strip of light under the door. Must read as the same room as S0-hall-evening (same door, colours, lamp).

Draw 1 first and 2; then 3 with S0-hall-evening attached as a ref once it has landed (resume its chat so the room
stays the same). Check each at full size before it counts (face matches S0-mother side by side, five fingers,
continuity of the room between 2 and 3). A failure: fix once with a fresh job from the allowed refs only.
Report progress with `node studio/cli.mjs agent projects/darwaza-hi/board drawer "<doing>"`. Reply with one line when
all three have landed (and quota used_percent from the log). No em-dashes, no Devanagari.
