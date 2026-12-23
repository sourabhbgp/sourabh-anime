# Brief: stage 2, faces, movement, mouths (reel 17)

The keys are accepted except three faces. Read again: `reel-expression`, the in-between and mouth parts of `reel-art`, `hand-action` if a hand shakes.
Approved audio and times: `audio/timing-r2.json` (it wins over every plan). Work in `board/work/`; never touch the two approved refs.
1. **Three faces first** (head, hair, body stay; only brows, eyes, mouth):
   - `S1-05`: stern now, brows pulled down like an angry boy. Wanted: quietly proud, almost shy; brows relaxed and slightly up, soft eyes, small smile.
   - `S1-03`: stiff stare with a crooked mouth. Wanted: "oh, it's you!": brows up, eyes open but soft, lips a little parted, a smile starting.
   - `S1-07`: the wide closed grin looks unnatural. Wanted: an easy natural smile, softer, eyes warm.
2. **Turn, 3.95 to 4.65** and the turn back 21.80 to 22.45: the hardest part, do it next. Head leads, then shoulders, then chair; ease in and out; the
   chair settles a few px. Whole drawings, same scale and seat position. If a sheet fails once, use the GIF approach. If the turn back does
   not work with him in full view, use the camera going past his shoulder.
3. **Other moves** from your own table: space bar, palm, thumb, eyes to the page, lean in, lean back. The tap at 10.62: his hand leaves the frame
   toward the keyboard side and returns, the tap itself unseen. No drawing may shake the room, and no arm may change shoulder or length.
4. **Mouths:** per pose a set in that pose's own mood (closed, slightly open, open, wide or round as the words need), exact words to the model, one
   mouth source per shot; states per frame from the locked voice (`scripts/lipflap.py`), closed in every pause. Blinks (3 drawings) for each pose; blink where
   the director asks and under each expression change.
5. Deliver one timeline the builder can play: `board/work/him/frames.json` (reel frame 0 to 683 > layers and files, position, scale) plus the PNG
   layers with alpha. Write its format at the top of the file early and keep it stable: the builder is already working against it.
6. Check by playing it: `board/work/him/preview.mp4` (him on the plate, with the audio). Look at strips of every move and of every spoken line frame by frame: popping
   heads, extra or missing fingers and limbs, eye colours swapping sides, mouth open in a pause. Fix before reporting.
`ART-MOTION-REPORT.md`: first 4 lines verdict, images used, worst weakness, `MOTION done`. Commit nothing. No em-dashes.
