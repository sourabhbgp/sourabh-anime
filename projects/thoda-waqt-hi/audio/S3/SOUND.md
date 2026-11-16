# Scene 3 sound sheet (Thoda Waqt, passing days, 40.0 s)

**Mode:** sad, quiet; no music in this master (it goes on last in Edits). Six places, each joined by the board's 0.7 s
dissolves (the sound crosses with the picture). Times: `timing.json` (t = 0 is the S3-01 start, the centre of the
dissolve from S2-16c). Sourabh 2026-11-17: **3F is a dry evening on another day**; the rain is only on the crying night.

| Beat | Place, time | Layers (dB vs speech) | Specifics | Lines (where they sit) |
|---|---|---|---|---|
| 3A 0 to 8 | his bedroom, about 3 pm, dry | afternoon birds through the window (-25 to -29, the window side, closer in his close at the grille, small behind the desk in S3-02), room air -47 | one far cooker whistle under the dissolve (0.05); plate on the desk (5.78), two bangles, three bare steps away (right, fading) | MAA off screen from the door behind the camera (pan +0.45, -7.5 dB, more room); HIM close at the window, a touch left |
| 3B 8 to 14 | his room, 11 pm | near silence: room air -47, far crickets -48 | one far dog under the dissolve (7.8); his thumb's tap as the message stops (10.9); the phone onto the tiles (12.3); cloth, head back (12.7) | HER old voice message through the phone's small speaker (band 380 to 3800 Hz, a little grit, -7 dB), cut mid-word by his thumb; the room goes quiet at once; his long breath out (12.75) |
| 3C 14 to 23.5 | the tea stall, about 5 pm | Bengaluru residential street (crows on the wide, vehicles, far voices) -22, thinning to -27 under A's line; kettle -31 at the kiosk (right) | a scooter passes left to right in the wide (14.45); the glass slides along the plank right to left (17.3); his fingers on the glass (22.0, very faint) | the friends' murmur across the road (dark, words not clear); FRIEND A close from his shoulder (picture right +0.30), a short open-air slap; after it, his look up: nothing new (cleared) |
| 3D 23.5 to 28.5 | the stall, about 8 am | morning birds -25, kettle -30, a far street -31 | none new on his smile | B's story (right), A's laugh burst (centre) 4 frames before the smile (25.87), dark, words not clear |
| 3E 28.5 to 36 | his room, 1 am | the rain starting on his window (picture left) and growing, -23 to -21: a real shower beginning, from a bedroom with the window open | the blanket tightening (34.25) | HER memory "Ab mann badal gaya" (29.55): v2 (Sourabh 2026-11-17) CLEAR: dry voice leads, short 0.7 s tail, line -15.1 LUFS (5 dB under a close line), the rain dips 3 dB under it, centre (in his head); his held breath (31.75), one small dark catch (34.55) |
| 3F 36 to 40 | the stall, dusk, DRY | a city neighbourhood at dusk: far traffic, birds settling -23; kettle -31 | one scooter passes on the road (37.4) | the friends' murmur, far, right |

**Cleared beats:** after her line and his answer (no specifics on the words); the silence after the message stops
(11 to 12.3); his look up at A (20.7 to 22.0); the smile hold; the rain hold after the catch.
**No footsteps for him** anywhere (his walk in S3-06 is silent). **No hums or loops:** every bed is one unlooped stretch.

**QA (2026-11-17, `check_s3.py`):** -18.3 LUFS integrated (Scene 1 -17.0, Scene 2 -20.3), true peak -1.9 dBTP, max
short-term -13.1; clicks 0, dropouts 0; mono fold-down loss 0.2 dB; every line 18 to 39 dB over the room in the phone
band (300 Hz to 4 kHz). Line loudness (stem x master gain): his and A's close lines -10.4 LUFS, Mother off screen -12.4
(Scene 2's door line -11.9), the phone -14.8, the memory -19.4 (v1; v2 -15.1, Whisper reads the words). Friends' murmur: Whisper finds 1 to 3 real words per
stretch (not clear, as briefed). AST on room + fx per beat: birds (3A), crickets/quiet (3B), vehicle + voices (3C, 3F),
rain/applause (3E: the classifier's usual pair for a shower beginning; the source scores the same).
