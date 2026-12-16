# Reel 16 hook refs: drawer's report, 2026-12-15

All five are in Studio, waiting for Sourabh. Checked by the drawer at full size, with zooms on faces, hands, window and bat. No fresh checker has looked yet.
Every picture: no text, no brand, no garland, no white at a shawl edge, no tears.

| Picture | Tries | Result | Still weak |
|---|---|---|---|
| `S0-sister` | 3 | Pass, one weak point. Reads 7 to 8, both eyes dark brown, plain black plait, hands right, handle on picture left | Her chin sits just above and beside the bat's shoulder, it does not rest on it: H1 must draw the contact. The bat here is too orange with grey blotches: copy the bat from `S0-hook-props`. Eyes are a touch bigger than Mummy's, normal for a child |
| `S0-papa-45` | 1 | Pass. Same man, about 45 to 48, realistic eyes, stubble, not slept; right hand on the ball, five fingers, thumb on picture right | Ball a little browner than on the props sheet (the props sheet is right). The three-quarter view faces picture right; in H1 he must look left and down to the phone |
| `S0-hall-sofa-day` | 2, plus a small local clean-up | Pass. Same room and camera, flat winter light, lamp and TV off, cleared, low empty table | The half-open window frame at the right edge of the window is gone, and the branch there is a little different; the cup ring is almost invisible; wall and floor lean slightly pink |
| `S0-mummy-shawl` | 3 | Pass. Same woman, one thin bangle on each wrist, hands loose, five fingers, thumb sides right | Face reads about 40, the young end of 40 to 45 (try 2 read 55). Her face is not seen in the hook |
| `S0-hook-props` | 2 | Pass. Old pale bat (about 82 cm beside the girl), worn ball, blue phone with a blank card, dim and bright | The word "Result" is not drawn: it is added in code. The dim card is cream, the bright one cool white: use one tint in the build. Try 1 had red ball marks that looked like blood: never draw red on the bat |

For the H1 and H2 drawing: bat, ball and phone from `S0-hook-props`, the girl from `S0-sister`. `S0-hook-props` sits under "character" in Studio because there is no props kind.
Prompts and chat ids: `frames/codex-images.jsonl`. Pulled references: `refs/`. Codex weekly limit after this job: 60 %.

## Round 2, 2026-12-15: normal clothes, no shawls

Sister, Papa and Mummy redrawn in their slots (none was approved) and waiting for Sourabh. Checked by the drawer at full size with zooms on faces, hands, bat and ball; no fresh checker yet.
In all three: no shawl, no white garment, no text, no tears; faces, hair, poses and style kept. This replaces the round 1 lines for these three.

| Picture | Tries | Result | Still weak |
|---|---|---|---|
| `S0-sister` | 2 | Pass. Big maroon hand-knit, dropped shoulders, fat cuffs, blue printed frock at collar and hem, grey leggings. Hook face reads sad and awake. Pale bat, navy grip; her chin now rests on the blade | The bat's handle leans a few degrees off the blade's line: draw H1's bat from `S0-hook-props`. The glassy shine is faint. In the hook close-up she looks almost level: in H1 the eyes must go down to the phone. The frock's small flowers are pale grey-white |
| `S0-papa-45` | 1 | Pass. Grey-blue kurta, worn brown sleeveless sweater, dark trousers; collar, sleeves and knees visible; right hand five fingers, thumb picture right; ball now dull yellow-green; watch on the left wrist | In the three-quarter view his far hand is small and roughly drawn. That view still faces picture right; in H1 he looks left and down |
| `S0-mummy-shawl` | 1 | Pass. Dull green saree, darker green blouse, grey cardigan open with buttons, both arms visible, hands and bangles as before | Face is the same as round 1 and still reads young, 40 at most (not seen in the hook). Her neck is now bare: no mangalsutra, which she wears in the Thoda Waqt sheet. Add it if a later scene shows her neck |

Not redrawn: `S0-hook-props` still shows the girl in the old maroon shawl beside the bat. Use it for the bat, ball and phone only, never for her clothes.
`PLAN-HOOK.md`, `CAST-HOOK.md` and the Studio labels in `konte.json` now say these clothes; the sister's "lids low" became "eyes open, upper lids up".
Codex weekly limit after this round: 62 %.

## Scene 1, 2026-12-15 (all approved by Sourabh in Studio 21:49)

The three new boys were dropped at his word: the son is our lead. Checked by the drawer at full size with zooms; no fresh checker.
- `S1-lead`: v1 approved. Face, hair, build, gold right eye as `S0-lead`. Weak: brows slant down in the grin (reads a bit fierce: frames must lift them), jeans read almost black, his kneeling hand is on the floor, not at table height.
- `S1-papa-evening`: 3 tries, pass. LEFT arm up with the watch, looks back over his RIGHT shoulder. Weak: the two big faces are close to each other; teasing is the one with the uneven brows.
- `S1-mummy-evening`: unchanged copy of the Thoda Waqt sheet. `S1-sister-evening`: 2 tries, pass. Weak: the bat wood is a little more orange than on `S0-hook-props` (that one is right).
- `S1-hall-evening`: 1 try, pass, lines up with the day hall. `S1-passage-evening`: 2 tries, pass, almirah top at 24.6 %, door 54 to 89 %.
- `S1-passage-top`: 2 tries, pass, almirah edge at 64 %. `S1-props`: 1 try, pass, upper right of the sheet is free for the 82.
- Two `codex_image.py` runs at once on one board crash each other (both write `studio/agents/codex_image.json`): one run per board, jobs merged.
