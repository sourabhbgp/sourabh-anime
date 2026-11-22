# Art brief: the v3 frames (Darwaza)

Follow `studio/CONTRACT.md`. Board: `projects/darwaza-hi/board`. Load `reel-art`, `reel-expression` (a face recipe
for every face frame BEFORE drawing), `continuity-check`, `hand-action`. Never call the advisor.
Read `konte.json` (every panel note is the brief for that frame: camera, face, hands, which approved frame it edits),
`V3-PLAN.md`, `DETAILS.md`, and the timing `projects/darwaza-hi/audio/V3/timing-v3b.json` (approved audio).
All 12 refs are approved. Two drawers work at once on different scenes: touch ONLY your slots.

YOUR SCENES are named in your prompt. Method (Sourabh's): one sequence image per section (2 to 6 panels, its own new
Codex chat, approved refs attached, saved in `work/v3/<section>/SEQ.png`), then each frame full size into its slot
resuming that section's chat; b/c drawings as edits of their a; a frame the note says is an edit of an approved
frame is drawn as that edit. Log chat ids in `work/v3/SESSION-<yourname>.md`.

Standing rules: truly old Mummy (approved S0-mummy-old / S0-mummy-hurt), sad and hopeless where the note says; her
eyes open when she smiles or laughs; the house lived in, never perfect; the outside is last reel's street; the wound
dry, never running blood; the sweater on his chair the same knit; nothing important in the bottom 20 %; never upload
an image with a mistake. Check each at full size (face, hands, which hand holds what, sides, continuity with the
frame before). A failure: fix once, then log it as open. Report with
`node studio/cli.mjs agent projects/darwaza-hi/board <yourname> "<doing>"`. Reply with one line when your frames
have landed (and quota used_percent). No em-dashes.
