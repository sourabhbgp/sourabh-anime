# Art brief: the Hook frames (Darwaza, step 2, scene H)

Sourabh approved the three refs (S0-mummy-old, S0-hall-evening, S0-hall-floor): scene H is open.
Follow `studio/CONTRACT.md`. Board: `projects/darwaza-hi/board`. Skills loaded already (`reel-art`, `reel-expression`,
`continuity-check`); also load `hand-action` (her hands on the table, the fall) before drawing. Never call the advisor.

## Read first
`konte.json` (cuts H-01 to H-04: every panel note is the brief for that frame, camera and face recipe included),
`DETAILS.md` (floor plan, the floor frame's exact composition), `H-PLAN.md`, and the approved refs in `frames/`.
Refs allowed: the three approved S0 frames only (plus S0-mother for the face if needed). Never upload a picture that
has a mistake in it.

## Method (Sourabh's sequence-sheet method)
1. One sequence image first, in ONE new Codex chat: all 7 Hook drawings in order (H-01a, H-01b, H-02a, H-02b, H-03a,
   H-03b, H-04) as tall 9:16 panels on one image (4 + 3), each panel described from its konte note, with the three
   refs attached. Save it to `projects/darwaza-hi/board/work/h/SEQ-H.png` (not a slot). Check continuity across it:
   her side, the door side (always screen RIGHT), her shawl, glasses, bun, the two plates, the sweater.
2. Then each frame full size into its slot (`frames/H-01a.png` ...), resuming THAT chat so everything stays the same;
   H-01b as an edit of H-01a (same camera, only head/shoulders turn and the face), H-02b of H-02a, H-03b of H-03a;
   H-04 as an edit of S0-hall-floor (unchanged room, only her cheek, hand, glasses and the two feet in shadow added).
3. Check each at full size before it counts: her face matches S0-mummy-old, hands five fingers, glasses always
   the same gold oval, the door on screen RIGHT, no head impact, no blood, nothing important in the bottom 20 %.
   A failure: fix once (fresh job from the approved refs if an edit keeps the error).
Log the chat's session id in `work/h/SESSION.md`. Report with `node studio/cli.mjs agent projects/darwaza-hi/board drawer "<doing>"`.
Reply with one line when all 7 frames have landed (and quota used_percent). No em-dashes, no Devanagari.
