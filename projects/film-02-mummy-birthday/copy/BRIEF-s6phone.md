# Brief: S6 phone photo fully visible + slow zoom (Sonnet)
Repo root is your cwd. Branch `film/02-mummy-birthday`; do not commit. Read `copy/STAGE-NOTES.md` (safe rebuild order,
patch steps) and `copy/new/PHONE-SHOTS.md` (the S6 phone shots are phone-s6 plates + `new/derived/phones/patch.py`).
Sourabh, on the S6 phone shot where her thumb rests on the screen (the class-2 photo of her son, `copy/new/w/s6-photo.png`,
lock screen 10:45): "make her son photo fully visible and a slow, little zoom on that screen". Now her thumb covers his
face and the card is cut off.
Do:
1. Re-lay the lock screen in screen space so the WHOLE photo (his full face + the "Happy Birthday Mummy" card) sits in the
   part of the screen her thumb does NOT cover (between the clock and the thumb; check the thumb front layer's mask), e.g.
   the photo as a rounded card/widget scaled to fit, or the wallpaper scaled/shifted so his face is fully clear. Same for
   the other S6 phone shot (no thumb) so both match. The clock stays readable.
2. A slow, small push into the screen over the whole shot (about 1.00 to 1.08, eased sine.inOut, origin on his face in the
   photo), replacing the current move for that shot only; no other timing changes.
3. Make it in the phones patch step so rebuilds keep it. Rebuild + render s6 (`zsh copy/tools/render.sh s6`), check the
   shot frame by frame (photo never covered, no edge showing during the push), then join once:
   `zsh copy/tools/join_final.sh`, decode-check. Reply with 3 lines. Do not use the advisor tool.
