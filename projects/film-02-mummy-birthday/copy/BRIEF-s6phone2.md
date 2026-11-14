# Brief: S6 phone like the posted reel (Sonnet)
Repo root is your cwd. Branch `film/02-mummy-birthday`; do not commit. Read `copy/STAGE-NOTES.md`, `copy/new/PHONE-SHOTS.md`
(S6 rows), and the S6 part of `copy/new/derived/phones/patch.py` (the last agent's move: one wrapper 1.08 to 1.9).
Sourabh showed the POSTED reel: the lock screen is the boy's class-2 photo as the FULL wallpaper, big, fully visible, and
the phone fills the frame. Our current S6 (6.4 to 12.0 s) shows the photo as a small card (thumb in the way) and the push
ends with the phone at about half the frame. Do:
1. Use ONLY the `phone-s6` plate (thumb on the phone's right edge, OFF the screen) for the whole 6.4 to 12.0 s; drop the
   s6a-thumb (thumb-on-screen) state and its fade.
2. Lock screen = the photo `copy/new/w/s6-photo.png` as the FULL-screen wallpaper (cover-fit to the screen quad, his face
   in the upper-middle, the card visible below), the clock 10:45 + lock icon over the top with a soft shadow, as posted.
3. One slow push (single wrapper: plate + screen + front layers together), sine.inOut from 6.4 to 12.0 s, ending with the
   screen about 85 to 90 % of the frame HEIGHT, centred. Check the plate edges never show and the plate is not ugly at the
   end scale (the screen is crisp HTML; if the bezel looks soft, that is fine).
4. Keep the end of S6 (screen off at 12.0 if posted had it) and all other timing. In the patch step. Rebuild + render s6,
   check frames at 7, 9, 11.5 s of the scene at full size, then join once (`zsh copy/tools/join_final.sh`), decode-check.
Reply with 3 lines. Do not use the advisor tool.
