# Brief: S4 shot 3 without the phone (Sonnet)
Repo root is your cwd. Branch `film/02-mummy-birthday`; do not commit. Read `copy/STAGE-NOTES.md` (safe rebuild order,
patch steps) and `copy/new/PHONE-SHOTS.md`.
Sourabh: at ~1:02 (S4 shot 3, over her shoulder, `s4i-ots`) "the mobile phone is not needed, it is already shown" in the
phone close-up (shot 1). The art is redrawn: `copy/new/w/s4i-ots.png` now has NO phone and no hands (she watches him
laughing on his call). In S4 shot 3 remove the lock-screen UI composite, the screen quad, the front layer
(`s4i-ots-front`), the box layer and any phone glow; keep the shot's timing, push and the cut/dissolve around it. Re-aim
the push origin (it should drift gently toward him at the window). Make the change in the phones patch step (or the
source) so rebuilds keep it. Re-measure the panel place if needed. Rebuild + render s4 with
`zsh copy/tools/render.sh s4`, check the shot frame by frame (no leftover screen, glow or thumb). Do NOT join. Reply
with 3 lines. Do not use the advisor tool.
