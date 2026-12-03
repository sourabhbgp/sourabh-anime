"""Agent B batch 2: shot 02 bully mouth set, each an edit of the CLOSED base crop (crops/02face-c.png)."""
import json
P = "projects/reel13-story-copy"
TB = f"{P}/s2anim/tools-b"
R = lambda n: f"{P}/s2anim/shots/02/raw/{n}.png"
G = ("Image 1 is a crop of an approved frame of our anime short. Return the SAME image edited in place: identical "
     "camera, framing, crop, scale, colours, lighting, outlines, line style and every detail, except the change below. "
     "Change ONLY the big boy's mouth (he is talking, smug and mocking): {c} The mouth stays at the SAME place and "
     "about the same width as his closed smirk now, small at the scale of his face, the picture-right corner still "
     "curled up. Keep his eyes, eyebrows, hair, ears, head position, face outline, jaw and chin line, nose and line "
     "weight exactly as they are. No tongue. Eyes dry, no tears. No text.")
M = {
    "slight": "lips just parted: a thin dark slit between the lips, a hint of upper teeth.",
    "aa": ("he says 'aa': the mouth OPENS clearly, a dark open mouth (dark inside clearly visible), a thin band of "
           "upper teeth, the LOWER LIP DROPPED; a smug talking mouth, NOT a laugh and NOT a shout, about half as open "
           "as a laugh."),
    "ee": ("he says 'ee': a narrow wide mouth, lips apart a little, upper and lower teeth close together showing as a "
           "thin white strip, corners pulled sideways, smug."),
    "o": "he says 'o': a SMALL rounded mouth, lips pushed a little forward into a small dark oval, smug, not a gasp.",
}
jobs = [{"id": f"02-m-{k}{v}", "prompt": G.format(c=c), "refs": [f"{TB}/crops/02face-c.png"], "out": R(f"m-{k}{v}"),
         "aspect": "1:1"} for k, c in M.items() for v in ("ab" if k in ("aa", "slight") else "a")]
json.dump({"jobs": jobs}, open(f"{TB}/jobs2.json", "w"), indent=1)
print(len(jobs))
