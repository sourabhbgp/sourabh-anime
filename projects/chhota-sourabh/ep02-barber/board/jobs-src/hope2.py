import json, sys
sys.path.insert(0, 'projects/chhota-sourabh/ep02-barber/board/jobs-src')
from blocks import *
from hope1 import C4B, LIPTUFT, BARB_B
only = sys.argv[1].split(",") if len(sys.argv) > 1 else None
OUTF = sys.argv[2] if len(sys.argv) > 2 else B + "/jobs-board-14-hope2.json"
J = []
def job(id, refs, prompt, note, aspect="9:16"):
    if only and id not in only: return
    J.append({"id": id, "aspect": aspect, "refs": refs, "prompt": prompt, "out": F + id + ".png", "note": note})
H1F = F + "S1-03h1.png"; W1 = F + "S1-03w1.png"
KEEPC = ("Edit the first attached image. Keep the camera, the framing, the shop background, the light, the chair, the boy's "
         "size, place and head pose, his hair, the cape and every cut-hair clipping on his face and cape, the tuft on his "
         "upper lip, the barber's LEFT hand on his crown and the shirt at the right edge exactly the same, and the same "
         "drawing style. Change only what follows. ")
KEEPW = ("Edit the first attached image. Keep the camera, the framing, the whole shop, the light, the chair and plank, the "
         "boy's size and place, his hair, the cape and every clipping on it, the tuft on his upper lip, the barber's body, "
         "shirt, belt and LEFT hand on the boy's crown with the kada and red thread exactly the same, and the same drawing "
         "style. Change only what follows. ")
FULLEYES = ("his eyes are FILLED with water: a thick glossy pool of tears along each lower lid, brimming right up to the "
            "edge, big wet highlights in the irises, the eyes visibly shimmering, about to cry; NOTHING falls: no tear drop, "
            "no streak, cheeks completely dry. ")
job("S1-03h2", [H1F, MASTER, C1], KEEPC +
 "Keep the brush dome in the corner, the scissor tips at the top-right and his eyes (both irises down-left on the dome) "
 "exactly the same. Change ONLY his mouth and cheeks: both mouth corners lift just a hair into a tiny smile with the lips "
 "still sealed and pressed, cheeks pushed up a little so the lower lids rise a touch. Nothing else changes. "
 + guards("dry") + NOTEXT,
 "S03 H2: features only, a tiny sealed smile starts")
job("S1-04a", [H1F, P1, C3, MASTER, C1], KEEPC +
 "1) The scissor tips at the top-right are gone (the scissors were laid down). "
 "2) THE BRUSH RISES FROM ITS PLACE: the barber's RIGHT hand has come down and now holds the neck brush by its red handle, "
 "lifting it straight up out of the bottom-left corner where it stood: the white dome is now fully in frame in the "
 "lower-left, still big and a little soft (it is near the lens), bristles up. Between the right edge of the dome and the "
 "cape there is a clear gap of background (the chair and the wall), at least 90 pixels wide: the brush touches nothing. "
 "3) The hand is a NORMAL adult hand size for its distance (only a little bigger than his left hand on the crown), five "
 "fingers wrapped round the red handle under the dome, thumb on top, NO kada or thread on this wrist. His right forearm "
 "runs from that hand low across the bottom of the frame, in front of the lower cape, to the right edge where it goes "
 "into the pale blue checked half sleeve of his shirt and his body: one continuous arm. "
 "4) FACE (hope, he is taking it): eyes wide open with big highlights, BOTH irises down and toward picture-left on the "
 "white dome; both brows lifted high; mouth shut in a tiny smile with both corners up; cheeks lifted. "
 + guards("dry") + NOTEXT,
 "S04 F6: the brush rises from where S1-03h1 has it; normal-size right hand joined to the sleeve; a clear gap to the cape")
job("S1-03w2", [W1, MASTER, C1], KEEPW +
 "Keep the brush and the scissors exactly as they are. Change ONLY his head and eyes: his chin lifts about 3 degrees; "
 "BOTH irises move to the UPPER-RIGHT corners of his eyes, looking up past the top-right corner of the frame at the "
 "barber's face (above the frame); upper lids high, brows raised a little more than before, inner ends up; the tiny "
 "sealed smile still there, the lips pressed a little tighter; no frown. " + guards("dry") + NOTEXT,
 "S03W H3: chin up 3 degrees, eyes up-right at the barber's face; lips a little tighter")
job("S1-04w1", [W1, MASTER, C1], KEEPW +
 "1) The barber's right hand stays where it is with the scissors, but the scissors have STOPPED: blades open in the air "
 "above the boy's head, not touching the hair. 2) FACE (the fear flicker, cute not terrified): he has just looked up at "
 "the stern barber and his eyes have dropped back fast: BOTH irises in the lower-left corners on the white brush dome; "
 "upper lids high; both brows raised up; lips rolled in and pressed tighter than before, mouth a short flat line, the "
 "smile gone (not turned down); his shoulders raised a hair and pulled in under the cape, a tiny shrink. No white all "
 "round the irises, no open mouth, no trembling, no sweat. " + guards("dry") + NOTEXT,
 "S04W H3f to H4: eyes snapped back to the brush, brows up, lips tight, shoulders a little in; scissors stopped open")
job("S1-04w2", [W1, P1, C3, MASTER, C1], KEEPW +
 "1) The barber's RIGHT hand no longer holds the scissors (laid down below the bottom edge, not visible). His right arm "
 "now reaches down and forward: traceable from the checked half sleeve at his shoulder on the right, the bare forearm "
 "passes down in front of the lower cape toward the camera, to the brush in the foreground at the bottom-left. His "
 "five fingers are closed round the red handle, thumb on top, NO kada on this wrist; the hand is bigger than his left "
 "hand on the crown only because it is much nearer the camera. The brush is lifting just off the counter, its base "
 "about a finger above its place, the white dome the same size as before. The dome stays more than a finger width away "
 "from the boy and the cape. 2) FACE (hope, he is taking it): eyes wide open with big highlights, BOTH irises down-left "
 "on the rising dome; both brows lifted high; mouth shut in a tiny smile with both corners up; cheeks lifted. "
 + guards("dry") + NOTEXT,
 "S04W F6: the barber's right hand closed on the red handle, the dome lifting; his eyes wide on it")
job("S1-03g1", [BARB_B, F + "S0-shop-E.png", C3, C1],
 "A 9:16 vertical storyboard frame, final colour. CAMERA: a small boy's point of view from the barber chair: low, at a "
 "seated child's eye height, looking UP about 30 degrees at a grown man standing close beside him; he is big and above "
 "us. Slow, steady, no tilt. " + C4B +
 "Use the first attached image for his face, moustache, hair, age and shirt, the third for the shirt, sleeve, comb and "
 "napkin. FRAME: the barber from mid-chest up, his face about 36 percent of the frame width, centred at about 58 percent "
 "across, his eyes about 30 percent from the top; his head tilted down toward picture-left, toward the boy's head (off "
 "frame at the bottom-left). His checked half sleeve and the napkin on his left shoulder (picture-right) show. His RIGHT "
 "hand (on the picture-left) holds the long steel scissors at the bottom-left of the frame, the blade tips cutting the "
 "tips of a few black spikes of a child's hair that just enter the bottom-left corner; a few black clippings fall. "
 "FACE (key expression B1, total concentration): heavy-lidded narrow eyes looking down at the scissor tips (the line "
 "from each pupil ends on the blade tips), both irises clearly visible under the lids; brows drawn together over the "
 "deep frown lines; mouth a hard flat line under the grey handlebar; absorbed, stern-looking, not angry at anyone; he "
 "does not look at the viewer. BEHIND HIM: the ceiling and the top of the east wall exactly as the second attached "
 "image: the cool tube light behind his head, the brown ceiling fan, the pale green wall with towels on hooks and the "
 "top of the striped curtain. Warm daylight from the street on the picture-left side of his face, cool tube light on "
 "his hair. No mirror. " + STYLE.replace("A 9:16 vertical storyboard frame, final colour. ", "") + NOTEXT,
 "S03G B1: the barber's stern face from below (C4 option B), eyes on the scissor tips; PL-E behind")
job("S1-08a", [F + "S1-08a.png", MASTER], "Edit the first attached image. Keep EVERYTHING exactly the same: camera, "
 "framing, background, the barber's hand, the boy's head, hair, every clipping, brows, eyelids, gaze (eyes looking down "
 "at his chest), the flat pressed mouth and the drawing style. Change ONLY the eyes themselves: " + FULLEYES +
 "Brows stay up and pinched, lips stay pressed flat (cute, holding it in). " + NOTEXT,
 "F13 (Sourabh): eyes filled with water, brimming, nothing falls")
json.dump({"board": B, "jobs": J}, open(OUTF, "w"), indent=1)
print(len(J), "jobs ->", OUTF)
