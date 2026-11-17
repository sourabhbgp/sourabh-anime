# Scene 3 v5: motion design plan (2026-11-17, Sourabh: "plan all the motion design, then go ahead")

Clock = the v4 clock (`timing-shots-v4.json` joins + `audio/S3/timing.json` beats). IGNORE the times in `S3-TIMING.md`
and in the `note` strings of `timing-shots-v4.json`: they are the v1 clock (5.6 s early after 3B).
Rule from the sound: every audible event gets something you SEE, or a deliberate "none" (below).
House rules: no wind on hair or cloth, no part warps, faces untouched, parallax only with a real foreground object,
soft and slow (never a texture crawling on skin), every layer a function of scene time (continuous over joins).

## Already in v4 (keep)
Sun shimmer + thali steam (01, 01b, 02), phone glow (03, 03c), glow dying (05), leaf shadows (06, 07, 12), steam
(kettle, glasses: 06, 07, 08, 12), bulb breathing (12), rain on the window + rain light (09, 10, 11).

## New in v5, shot by shot

| # | Shot (v4 time) | Sound it answers | What moves | Built by |
|---|---|---|---|---|
| M1 | S3-01, 01b, 02a/b (0 to 8.0) | afternoon quiet | DUST MOTES drifting slowly in the window sunbeam (few, soft, out of focus, only inside the light; never on his face) | code |
| M2 | S3-02a (5.78) | the plate's clink | the thali steam starts on the landing (fade in 5.78 to 6.3) instead of being there before | code |
| M3 | S3-02b (6.55 to 7.55) | her steps going away | her soft shadow slides off the desk top and the wall, leaving frame, gone by 7.3 | code |
| M4 | dissolves 7.65, 19.25, 28.75, 41.25 | time passing | a LIGHT SWEEP: one soft band of the outgoing light slides across the wall/ground and fades as the dissolve crosses (warm to cool going into night, cool to warm into day) | code |
| M5 | S3-03, 03c, 05 (8.0 to 19.6) | night quiet | the desk lamp glow breathes very gently (as the bulb in 12) | code |
| M6 | S3-03c (12.4) | his tap stops the message | the phone glow on his face dips a touch on the stop (the screen changing), then steady | code |
| M7 | S3-05 (18.0 to 19.2) | the far two-wheeler | a HEADLIGHT SWEEP: a soft pale band crosses the ceiling/wall from the window and slides away | code |
| M8 | S3-06 (19.6 to 22.6) | the scooter 20.05 + friends 19.9 | a SCOOTER WITH RIDER passes along the road in the foreground lane, motion-blurred, with its shadow; 2 to 3 LEAVES fall slowly from the tree; a few small BIRDS cross the far sky | art sprite + code |
| M9 | S3-07a/b/c (22.6 to 29.1) | A's line | sun flicker through leaves on the TARP (light only); PARALLAX: A's foreground shoulder (a real foreground object) scales a little more than the background during the push. Parallax is a TRY: drop it if any edge shows | code |
| M10 | S3-08a/b (29.1 to 34.1) | kettle, laugh 31.47 | the blue GAS FLAME flickers; the CHAI POUR stream from the chaiwala's jug flows (texture moving down inside the stream only); soft morning LIGHT RAYS through the tree/tarp drift very slowly in the top background (never across faces) | code |
| M11 | S3-09 (34.1 to 36.6) | rain starts 34.1 | thin RAIN streaks falling outside the window glass (Scene 1's rain method, low opacity, behind the grille) | code |
| M12 | S3-12 (41.6 to 45.6) | scooter 43.0, friends 42.0 | the SAME scooter passes in the empty foreground road at dusk WITH ITS HEADLIGHT ON (beam on the road, glow); the SKY deepens slowly; one or two HOUSE WINDOWS light up; a few BIRDS fly home across the sky; clouds drift | art sprite + code |

## Deliberate "none"
Cooker whistle 0.05 (far, outside), her line 1.0 (off screen), crickets 12.9 to 14.4, the phone knock 15.85 (no camera
shake: stillness in shock), head back + breath 16.3, the far dog 17.0, glass slide 22.9 and fingers 27.6 (drawn),
held breath 37.35, blanket 39.85 and catch 40.15 (drawn), the stopped message screen S3-04 (stopped = still).
No ceiling fan turning (no fan sound; hair and curtains are still). No streetlight (none is drawn in S3-12).

## Later (after v5, his call): in-betweens per move (S3-02a>b hands, 07 glass, 04>05 phone, his head on his arms,
S3-06 held stride).
