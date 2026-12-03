# The cheek touch, redone from scratch (worker brief): 3 still options for Sourabh

You are a worker agent. Never call the advisor; if stuck, write it and stop. No em-dashes. Load `hand-action`,
`reel-art`, `reel-expression`, `continuity-check`. Work from `/Users/sourabh/Desktop/sourabh-anime-reel13`.

## Why
Sourabh has rejected Maa's touch in Scene 3 shot 06 THREE times (S3-06a and its animation; latest seen in
`media/full/FULL-v1.mp4` at 1:15). Patching the old plate failed every time: her arm is stretched out stiff and
straight across the frame, and her hand clamps around his jaw and under his chin like a grip, not a touch. Stop
editing that plate. Redraw the frame fresh from the reference.

## The reference (copy it)
`projects/reel13-story-copy/ref/copy/c86.5.png` to `c90.5.png` (and `ref/dl/ref.mp4` 86 to 92 s, band crop
`crop=1080:608:0:654`). Write first, in `art/s3/touch/SPEC.md`, exactly what the reference shows: how close she
stands, which hand, elbow bend, where the palm sits, where each finger and the thumb are, the wrist angle, his head
tilt into her hand, her eyes (cloudy, looking past him), his eyes. Our rules: two people facing each other touch with
the mirrored hand, never an arm crossing the body (memory `facing-touch-mirror-hand`); the touch is gentle: palm
flat on his cheek, fingers toward his ear, thumb resting on the cheekbone under the eye, NOT wrapping under the jaw
or chin; elbow bent, arm relaxed, she stands close; the burn mark on her RIGHT wrist and bangles on both wrists.

## Make 3 options
Codex image is OFF (rate-limited). Put three job files into `imgqueue/` named `p1-touch-a.json`, `-b`, `-c`
(codex_image.py job format; refs in order: the reference frame `c88.5.png`, the approved Scene 3 frame
`board/frames/S3-05a.png` (same room, same two people, same light), `board/frames/S0-maa.png`,
`board/frames/S0-boy.png`; aspect 9:16; out `art/s3/touch/opt-a.png` etc.). The three differ only in how the touch
reads (a: exactly the reference's pose; b: the same with her a half step closer and her head bowed toward him; c:
the same with both her hands, the second resting on his shoulder if the reference allows). The boy: our lead at
11, dry eyes in 06 (no tears, no red), gold eye on the side the rules say, holding the tiffin bundle. Wait for each
`.done` (a Chrome agent makes them).

## Check and page
Check each at full size: hands (five fingers, the right hand, mirrored), no crossing arm, no claw or grip, faces kept.
Write `projects/reel13-story-copy/touch-options.html`: the reference frames on top, then the three options big, one
line each on what differs, plus the old rejected frame at the bottom marked "rejected". Open nothing in a browser.
Reply with one line: the page path.
