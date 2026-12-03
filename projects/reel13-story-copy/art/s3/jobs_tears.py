"""Scene 3 tears (S3-TEARS-BRIEF.md): reference eye crops + Codex in-place eye edits (art/s3/jobs-copy-s3-tears.json).
Image 1 = our frame (untouched copy in edits/pre-tears/), image 2 = the reference eyes. Outputs in art/s3/edits/."""
import json, os, subprocess
H = os.path.dirname(os.path.abspath(__file__)); P = "projects/reel13-story-copy"; D = os.path.dirname(os.path.dirname(H))
REF = os.path.join(D, "ref/dl/ref.mp4")
def refcrop(t, box, name):
    out = os.path.join(H, "edits", name)
    x0, y0, x1, y1 = box
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", str(t), "-i", REF, "-frames:v", "1", "-vf",
                    f"crop=1080:608:0:654,crop={x1-x0}:{y1-y0}:{x0}:{y0},scale=iw*3:ih*3:flags=lanczos", out], check=True)
    return f"{P}/art/s3/edits/{name}"
r04 = refcrop(78.0, (280, 150, 640, 330), "ref-tears-04.png")   # full welling, looking up
r05 = refcrop(85.0, (240, 100, 560, 260), "ref-tears-05.png")   # wet line, looking up at her
r06 = refcrop(88.0, (340, 280, 480, 400), "ref-tears-06.png")   # profile, looking up
base = lambda n: f"{P}/art/s3/edits/pre-tears/{n}.png"

KEEP = ("EDIT the FIRST image (our frame). Keep EVERYTHING exactly the same, pixel for pixel: the camera and framing, the head "
        "position, size and angle, hair, brows, face shape, nose, mouth, ears, clothes, the other person, the room, the bulb, "
        "light and drawing style. ")
TEARS = ("Change ONLY his eyes, so they are FILLED WITH TEARS like the eyes in the SECOND image (a close-up of a reference boy's "
         "eyes; copy only the tears, not its 3D style): clear tears well up along {which}: a thick glossy line of water resting ON "
         "the lower lid rim, rising over the bottom of the iris so the lower part of the iris shows through the water, with a "
         "bright warm highlight line along the top edge of the water from the bulb light, and one or two extra small sparkle "
         "highlights on the iris so the eyes glisten wet. The tears do NOT fall: nothing runs down the cheek, no drops on the "
         "skin. {keep_eye} Same anime style: clean ink lines, flat cel colour, never realistic or 3D. No text, no watermark.")
E04 = ("Keep each eye's size, shape, lids, lashes, iris colour and gaze exactly: the GOLD eye on the picture LEFT, the brown eye on "
       "the picture right, both looking up to the picture right. Any small water drop now sitting on the skin under an eye "
       "becomes part of the water line on the lid rim instead.")
E05 = ("Keep each eye's size, shape, lids, lashes, iris colour and gaze exactly: the GOLD eye on the picture LEFT, the brown eye on "
       "the picture right, both looking up to the picture right at her face. Make the water clearly visible even though the "
       "eyes are small in the frame.")
E06 = ("This is his near eye in profile (brown iris), looking up to the picture right at her face: keep its size, shape, lids, "
       "lashes and gaze exactly; only add the water along its lower lid and the wet sparkle.")
jobs = []
for v in (1, 2):
    jobs += [
     {"id": f"S3-04-tears-v{v}", "refs": [base("S3-04a"), r04], "aspect": "9:16", "out": f"{P}/art/s3/edits/S3-04-tears-v{v}.png",
      "prompt": KEEP + TEARS.format(which="BOTH lower eyelids", keep_eye=E04)},
     {"id": f"S3-05a-tears-v{v}", "refs": [base("S3-05a"), r05], "aspect": "9:16", "out": f"{P}/art/s3/edits/S3-05a-tears-v{v}.png",
      "prompt": KEEP + "The boy on the picture LEFT: " + TEARS.format(which="BOTH lower eyelids", keep_eye=E05)},
     {"id": f"S3-06a-tears-v{v}", "refs": [base("S3-06a"), r06], "aspect": "9:16", "out": f"{P}/art/s3/edits/S3-06a-tears-v{v}.png",
      "prompt": KEEP + "The boy on the picture LEFT, in profile: " + TEARS.format(which="his lower eyelid", keep_eye=E06)
      + " Maa's cloudy eyes, her smile and her hand on his cheek stay exactly as they are."},
    ]
json.dump({"jobs": jobs}, open(os.path.join(H, "jobs-copy-s3-tears.json"), "w"), indent=1)
print("ok", len(jobs))

# Round 2: 05a and 06a eyes are small, so the first edits barely read at phone size. Edit a square crop of the face
# (more pixels per eye), stronger tears; apply_tears.py scales the result back and pastes only the eye box.
from PIL import Image
CROPS = {"S3-05a": (100, 630, 420, 950), "S3-06a": (170, 670, 430, 930)}
for f, box in CROPS.items():
    Image.open(os.path.join(H, "edits/pre-tears", f + ".png")).crop(box).save(os.path.join(H, "edits", f + "-face.png"))
STRONG = ("EDIT the FIRST image (a close crop of our anime frame). Keep EVERYTHING exactly the same, pixel for pixel: the framing, "
          "head position, size and angle, hair, brows, face shape, nose, mouth, ear, clothes, hand, background, light and drawing "
          "style. Change ONLY his {eyes}: they are clearly BRIMMING WITH TEARS, like the SECOND image (reference; copy only the "
          "tears, not its 3D style): a THICK, bright, glossy band of clear water filling the whole lower lid, rising over the "
          "bottom third of the iris, with a crisp bright white highlight line along its top edge from the warm bulb, and two "
          "extra small white sparkle highlights on the iris, so even at a small size the eyes look wet and shining. The tears "
          "do NOT fall: nothing on the cheek. {keep} Same anime style: clean ink lines, flat cel colour. No text, no watermark.")
jobs2 = []
for v in (1, 2):
    jobs2 += [
     {"id": f"S3-05a-tears-r2v{v}", "refs": [f"{P}/art/s3/edits/S3-05a-face.png", r05], "aspect": "1:1",
      "out": f"{P}/art/s3/edits/S3-05a-tears-r2v{v}.png",
      "prompt": STRONG.format(eyes="two eyes", keep="Keep both eyes' size, shape, lids, lashes, iris colour and gaze exactly: "
              "the GOLD eye on the picture LEFT, the brown eye on the picture right, both looking up to the picture right.")},
     {"id": f"S3-06a-tears-r2v{v}", "refs": [f"{P}/art/s3/edits/S3-06a-face.png", r06], "aspect": "1:1",
      "out": f"{P}/art/s3/edits/S3-06a-tears-r2v{v}.png",
      "prompt": STRONG.format(eyes="eye (his near eye, in profile, brown iris, looking up to the picture right)",
              keep="Keep the eye's size, shape, lids, lashes and gaze exactly. Her hand on his cheek stays exactly as it is.")},
    ]
json.dump({"jobs": jobs2}, open(os.path.join(H, "jobs-copy-s3-tears-r2.json"), "w"), indent=1)
print("ok r2", len(jobs2))
