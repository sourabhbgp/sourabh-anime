"""Shot 02: ONE shared fill for the plate's old arm spot (under h1, h2, h3, pk1, pk2): cut from raw/nohand.png (Codex
edit of the plate with the right hand and forearm gone), only where it differs from the plate, inside the arm zone.
So the shirt, tin rim and food under the old hand are the same picture in every drawing."""
import sys
sys.path.insert(0, "projects/reel13-story-copy/s1anim/tools-b")
import comp  # noqa: E402
D = "projects/reel13-story-copy/s1anim/shots/02"
comp.patch("projects/reel13-story-copy/board/frames/S1-02a.png", f"{D}/raw/nohand.png", [[70, 800, 335, 968]],
           f"{D}/pa/fill.png", thr=22, grow=7, feather=3)
