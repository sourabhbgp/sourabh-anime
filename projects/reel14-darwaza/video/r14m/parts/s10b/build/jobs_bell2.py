"""round 2: the wall in real perspective (layout ref), he faces it; run from the repo root"""
import json, importlib.util
spec = importlib.util.spec_from_file_location("j1", "projects/reel14-darwaza/video/r14m/parts/s10b/build/jobs_bell.py")
P = "projects/reel14-darwaza/video/r14m/parts/s10b/art"
src = open("projects/reel14-darwaza/video/r14m/parts/s10b/build/jobs_bell.py").read()
base = src.split('base = (')[1].split('var = {')[0]
base = eval("(" + base.strip().rstrip(")") + ")")
refs = [f"{P}/in/{n}.png" for n in ["place", "beta45", "wide-switch", "old-bell-plate", "layout"]]
geo = ("PERSPECTIVE (most important): image 5 is a rough grey-box LAYOUT of this exact shot; follow its camera, perspective and "
"placement, but draw everything properly in the finished anime style. The house wall does NOT face the camera: it runs away from "
"us diagonally to the left in strong perspective; the canopy edge, the top of the low parapet and the floor line all converge "
"toward a vanishing point far off the left edge of the picture. The door and its frame are further along the wall, on the left, "
"seen at a steep angle, so the door looks narrow. The square brass switch plate is seen at an angle too, just right of the door "
"frame, at his shoulder height. He stands facing the wall squarely, his chest, toes and face pointing at the wall, which is to the "
"left of him and away from us; so we see his right side, his right shoulder nearest to us. His right arm goes forward from that "
"shoulder to the wall; his index finger points INTO the wall, perpendicular to it, its pad pressing the round button. ")
var = {
"bellD": geo + "CAMERA at his shoulder height, about 60 degrees off the wall's face: his face in clear right profile with the grin and the glistening wet eye. Framed from his knees up, his head about one eighth of the frame height. The trolley at the bottom right in front of the parapet.",
"bellE": geo + "CAMERA a little more behind him (about 45 degrees off the wall's face), at chest height: his face in three-quarter from behind on the right side: right cheek, the grin's corner, the wet right eye and lashes visible, his ear. Framed from his thighs up, his head about one seventh of the frame height. The trolley at the bottom right in front of the parapet.",
"bellF": geo + "CAMERA at his shoulder height, about 60 degrees off the wall's face, a little closer: framed from his waist up, his head about one sixth of the frame height; his face in right profile, grinning, a tear welling on the lower lid. The trolley handle at the bottom right.",
}
jobs = [{"id": k, "prompt": base + v, "refs": refs, "aspect": "9:16", "out": f"{P}/raw/{k}.png"} for k, v in var.items()]
json.dump({"jobs": jobs}, open(f"{P}/jobs-bell2.json", "w"), indent=1)
