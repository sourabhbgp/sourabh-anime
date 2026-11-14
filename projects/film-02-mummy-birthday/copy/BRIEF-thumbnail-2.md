# Brief: thumbnail round 2 (Fable)

Repo root is your cwd. Branch `film/02-mummy-birthday`; do not commit. Read `copy/BRIEF-thumbnail.md` (round 1 brief)
and `copy/thumb/CONCEPTS.md` (round 1 thinking), look at `copy/thumb/T1.png` and `T4.png`, reuse
`copy/thumb/make_thumbs.py` for the words.

Sourabh did not like round 1 as a whole, but: "something T4 and a little T1, combine both, few options".
T4 = the son (lead) at night, hand gripping his hair, staring at the kheer + kaju katli, "Maine kya kar diya?".
T1 = Mummy's hurt face close in the night kitchen, "Kya hai yaar, Mummy!" (his shout).
The combination = his shout, her hurt, his regret: cause and consequence in one picture.

Make 6 options, each combining both, all different:
- V1 Split frame: her hurt face on a warm kitchen side, his regret on a cold night side, the kheer bowl at the seam;
  words "Kya hai yaar, Mummy!".
- V2 Him in front with regret (T4 pose), her hurt face soft and dim behind him like a memory; "Maine kya kar diya?".
- V3 Her face reflected in the steel dome / kheer while he stares at it.
- V4 Him big left, her small in his doorway behind, hurt; his shout as the words.
- V5 Two close faces turned away from each other, kheer between.
- V6 Your own best idea that beats these.
Faces big and readable at 168 px; at most 4 words; bottom-right 20 % clear; Mummy about 38 to 40, never girlish, no
tears; the lead per lead-sheet-C (spiky hair, yellow left eye, ringer tee, headphones on neck at night). Pictures via
`python3 scripts/codex_image.py` (ChatGPT image model; up to 4 at once; refs: chars/ sheets + expr-cells + T1/T4 raws in
`copy/thumb/raw/` and approved frames), words in code. Outputs `copy/thumb/V1.png` ... `V6.png`, sizes sheet
`copy/thumb/sizes-v.png`, append round 2 to CONCEPTS.md.
Show on the live page: append entries {"id": "thumb-V<n>", "refs": ["<main source image>"], "out": ".../V<n>.png",
"prompt": "<one line>"} to `copy/new/jobs-thumb.json`, then write `copy/new/check/thumb-V<n>.txt` = "PASS <pitch>"
AFTER the final V<n>.png is written (the page hides a check older than its image). Reply with the 6 pitches and
your top pick. Do not use the advisor tool.
