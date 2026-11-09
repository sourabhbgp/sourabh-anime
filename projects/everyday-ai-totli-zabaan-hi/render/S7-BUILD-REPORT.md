I've built Scenes 7 and 8 as `render/s78-H1.mp4` (39.50 s, approved mix unchanged) and joined them to `render/s1-s6-G3.mp4`, which was complete, to make `render/film-H1.mp4` (176.40 s, picture copied, audio end to end). The film decodes with no errors, Scene 6's dark carries straight into Scene 7 with no black flash, and I kept the "Bai.. bai.." lip flap because the stills showed no ghost or seam.

Weak spots:
- The sheet mouths are drawn more side-on than her face in the wake plates, so the open shapes are a little fuller than her closed mouth (only about 25 px on screen).
- The pose crossfades (wake to rise, freeze to back, the hands) show a see-through double figure for about half a second. The dissolve from her sleeping face to the plug doesn't line up the cord or bed rail.
- The final wide holds only about 0.5 s before the fade; the plan's 2 s doesn't fit the timing file. I checked stills and contact sheets only, not a real-time viewing.

Scripts are `build/make_s78.py`, `build/s78_mouths.py` and `build/s78_contact.py`; notes are in `render/H1-NOTES.md`.