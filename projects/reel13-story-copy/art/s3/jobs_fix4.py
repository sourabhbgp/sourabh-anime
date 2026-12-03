"""Fix round 4 (weak items): tawa on the stove in 02a-06a, blind eyes in 03b, school shorts in 05a/06a.
Edits go to art/s3/edits/ and are pasted back onto the frames only inside their box (register_b.py)."""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); P = "projects/reel13-story-copy"
F = lambda n: f"{P}/board/frames/{n}.png"; E = lambda n: f"{P}/art/s3/edits/{n}.png"
LOCK = ("EDIT this image. Keep EVERYTHING else exactly the same, pixel for pixel: the camera and framing, every person's head "
        "position, size, face, hair, hands and clothes, the room, the bulb, light and drawing style. ")
TAWA = ("On the stove in the background, REPLACE the round kadhai (wok) with handles with the old flat black iron TAWA with one "
        "long straight iron handle, sitting on the same burner, a small low blue flame under it; any other pot on the stove "
        "stays as it is. Nothing shiny. ")
SHORTS = ("His lower body: the same worn faded navy cotton school SHORTS as the boy's sheet (loose, pleated front, matte faded "
          "cotton with a few worn patches), NOT jeans: no denim texture, no jeans stitching, no rivets; the same belt; the frame "
          "still ends at the same place. ")
END = "No text, no watermark."
J = lambda i, src, p: {"id": i, "prompt": LOCK + p + END, "refs": [F(src)], "aspect": "9:16", "out": E(i)}
jobs = [
 J("S3-02a-tawa", "S3-02a", TAWA),
 J("S3-03a-tawa", "S3-03a", TAWA),
 J("S3-04a-tawa", "S3-04a", TAWA),
 J("S3-05a-fix", "S3-05a", TAWA + SHORTS),
 J("S3-06a-fix", "S3-06a", TAWA + SHORTS),
 J("S3-03b-eyes", "S3-03b", "Change ONLY her two eyes: keep the lids, lashes, the lowered half-closed lid shape and the gaze down "
   "to the picture LEFT, but the irises are CLOUDY MILKY WHITE, the same blind milky white as a cataract: pale white-grey with "
   "no dark pupil, no dark spot and no sharp iris ring, just a faint soft grey edge; clearly blind. Brows, mouth and everything "
   "else unchanged. "),
]
json.dump({"jobs": jobs}, open(os.path.join(H, "jobs-copy-s3-fix4.json"), "w"), indent=1)
print("ok")
