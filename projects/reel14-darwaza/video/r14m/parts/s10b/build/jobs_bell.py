"""write art/jobs-bell.json (3 candidates for the s10-3 bell frame); run from the repo root"""
import json
P = "projects/reel14-darwaza/video/r14m/parts/s10b/art"
refs = [f"{P}/in/{n}.png" for n in ["place", "beta45", "wide-switch", "old-bell-plate", "insert"]]
base = ("Anime film frame, 9:16 vertical, same style, line weight and colour as image 4. Dusk, the porch of his old mother's house "
"(image 1): cream plaster wall, the dark wooden door in its wooden frame, the brass porch lamp hanging from the concrete canopy "
"above the door glowing warm orange, yellow-green vines hanging from the canopy edge with soft leaf shadows on the wall, blue-violet "
"dusk sky beyond. The man is the 45-year-old son from image 2: spiky black hair with grey temples on both sides, black wool overcoat, "
"black crew-neck sweater, mustard-yellow shirt collar and the long mustard-yellow fringed scarf, black watch on his left wrist, black "
"trousers. His right eye is golden-amber (as in image 2). He is ringing his mother's doorbell after many years away.\n"
"THE SWITCH: the square brass plate with four corner screws and a round brass button (images 3 and 5) is fixed on the cream wall "
"just RIGHT of the door's right-hand wooden frame (as seen from the lane), a hand's width from the frame, at his shoulder height. "
"There is no switch anywhere else and nothing on the left of the door.\n"
"HIS BODY: he stands on the top landing in front of the switch, close to the wall (about one forearm away), FACING THE WALL: "
"feet, hips and shoulders square to the wall, weight on both feet, both shoes flat on the floor. His RIGHT arm reaches forward "
"and a little up to the switch: upper arm forward, elbow only slightly bent, wrist straight, the tip and pad of his index finger "
"flat on the round button, pressing it and holding it down, the middle, ring and little fingers curled into the palm, the thumb "
"resting along the side of the curled middle finger. Five fingers in all, a normal adult hand the size of his face. His LEFT hand is "
"in his left coat pocket. His head turns only a little from the wall, toward the door, the neck not twisted. His face: a big "
"helpless grin, eyes wet and glistening with welling tears on the lower lids, brows lifted, crow's feet, happy and about to cry.\n"
"THE TROLLEY: his grey hard-shell suitcase stands upright on its wheels at his right side, handle pulled up, in front of the low "
"cream parapet wall (as in image 3).\n")
var = {
"bellA": "CAMERA: on the landing behind him and to his right, at chest height, looking at the wall at about 45 degrees: we see him three-quarter from behind on his right side, the right side of his face in three-quarter (right eye, cheek, the grin and the wet lower lid visible), his right arm and the back of his right hand toward us with the knuckles toward the camera and the thumb on the far side of the hand. The door and its frame are on the left of the picture, receding into depth; the lamp at the top left; the switch left of centre at his fingertip; the trolley at the bottom right edge, partly cut by the frame. Framed from his knees up, his head about one seventh of the frame height, in the upper third.",
"bellB": "CAMERA: on the landing at his right side, at shoulder height, looking along the house front at about 65 degrees to the wall: we see him almost in profile from his right side, facing the wall on the left of the picture, his right profile clear (golden right eye, nose, the grin, a tear welling on the lower lid). His right arm reaches to the switch on the left; we see the outer side of his right forearm and the back of his hand, thumb on the far side. The door and frame further left and deeper, the lamp at the top left, the trolley beside him at the right edge. Framed from mid-thigh up, his head about one sixth of the frame height, in the upper third.",
"bellC": "CAMERA: behind him and to his right, slightly low (at his waist height looking a little up), about 40 degrees to the wall: we see him three-quarter from behind on his right side, his face turned a little toward the door so we see his right cheek, the grin, the wet glistening right eye and lashes. His right arm reaches forward to the switch, back of his right hand toward us, knuckles visible, thumb on the far side. The door frame and wooden door on the left, the lamp glowing at the top left above the door, the canopy and vines above, the switch left of centre; the trolley handle and top at the bottom right. Framed from his hips up, his head about one sixth of the frame height."}
jobs = [{"id": k, "prompt": base + v, "refs": refs, "aspect": "9:16", "out": f"{P}/raw/{k}.png"} for k, v in var.items()]
json.dump({"jobs": jobs}, open(f"{P}/jobs-bell.json", "w"), indent=1)
