"""Agent B Scene 2 batch 1: 02 bully closed mouth, blink, lean key, the boy's tear; 04 food fix, kid in-betweens,
roar alternates, settle (closed mouths), bully states, KID2 small mouths."""
import json
P = "projects/reel13-story-copy"
TB = f"{P}/s2anim/tools-b"
C = lambda n: f"{TB}/crops/{n}.png"
R = lambda s, n: f"{P}/s2anim/shots/{s}/raw/{n}.png"
FR = lambda n: f"{P}/board/frames/S2-{n}.png"
G = ("Image 1 is a crop of an approved frame of our anime short. Return the SAME image edited in place: identical "
     "camera, framing, crop, scale, colours, lighting, outlines, line style and every detail, except the change below. "
     "Change ONLY: {c} Everything else stays exactly as in image 1 (do not move, redraw, restyle or recolour anything "
     "else). Eyes dry, no tears. No text.")
jobs = []


def J(id_, out, refs, prompt, aspect):
    jobs.append({"id": id_, "prompt": prompt, "refs": refs, "out": out, "aspect": aspect})


KEEPB = ("Keep the big boy's eyes, eyebrows, hair, ears, head position, face outline, jaw and chin line, nose and line "
         "weight exactly as they are. ")
CLOSED = ("the big boy's mouth only: his mouth is now CLOSED in a smug, mocking smirk: lips together, no teeth, no "
          "opening, a small mouth at the scale of his face; the corner on the picture-right curls up into his cheek, "
          "the other corner stays flat; where the open mouth was is now his skin (same orange-brown skin, same "
          "shading). No tongue. ")
for v in "ab":
    J(f"02-closed{v}", R("02", f"closed{v}"), [C("02face-a")], G.format(c=CLOSED + KEEPB), "1:1")
EYES = "Keep his mouth, eyebrows, hair, face outline and everything else exactly as they are. "
J("02-half", R("02", "half"), [C("02face-a")], G.format(c=(
  "the big boy's eyes only: a smug half blink: both upper eyelids come down to HALF, covering the top half of the "
  "irises, lashes along the lid edge, the pupils still looking down-left at the small boy's food. ") + EYES), "1:1")
J("02-blink", R("02", "blink"), [C("02face-a")], G.format(c=(
  "the big boy's eyes only: a smug blink: both eyes fully CLOSED, each a curved dark lash line (curving down), "
  "same eye width and place, eyebrows unchanged. ") + EYES), "1:1")
LEAN = ("the big boy on the right leans in toward the small boy to mock his food: his head and shoulders lean a little "
        "toward the picture-left (about the width of his eye) and a little down toward the small boy's tin, his head "
        "tilts a little toward the small boy, his eyes look down sideways at the small boy's burnt food, a CLOSED smug "
        "smirk (lips together, picture-right corner curled up). His forearms stay folded on the desk where they are, "
        "the black watch on the same wrist, the tiffin stack unchanged; same size, same white shirt, same hair. Only "
        "his head, neck and shoulders move, a small lean; his legs and the desks do not change. The small boy on the "
        "left, his face, hair, hands, his food and the lid do not change at all. ")
for v in "ab":
    J(f"02-lean{v}", R("02", f"lean{v}"), [FR("02a")], G.replace("a crop of ", "").format(c=LEAN), "9:16")
HAND = ("Keep his hand at the same size and place, five fingers, child-sized, bare forearm; the steel tin, the other "
        "food, the cloth and his shirt stay exactly as they are. ")
J("02-tear1", R("02", "tear1"), [C("02hand-a")], G.format(c=(
  "the small boy's right hand (picture-left) and the burnt black roti piece it holds above the tin: his thumb and "
  "fingers pinch and bend one corner of the burnt piece, a crack opens across that corner (the corner about to break "
  "off). ") + HAND), "1:1")
J("02-tear2", R("02", "tear2"), [C("02hand-a")], G.format(c=(
  "the small boy's right hand (picture-left) and the burnt black roti piece it holds above the tin: he has torn a "
  "small corner off the burnt piece: his fingers hold the piece, now a little smaller with a ragged torn edge, and "
  "the small torn black bit is pinched between his thumb and first finger right next to the piece. ") + HAND), "1:1")

FOOD = ("on the small boy's desk (top left, head bowed over his food, black messy hair, grey-beige shirt): the round "
        "steel bowl becomes HIS rectangular dull steel tiffin box (dabba), open, rectangular with rounded corners, worn "
        "and scratched matte steel like image 2, filled with BLACK burnt food (charred burnt roti pieces, all black), "
        "standing on the red checked cloth; its flat rectangular lid lies FLAT on the cloth just to the LEFT of the "
        "box. Same small scale as the bowl it replaces (this is a high wide shot). His head, hair, arms and hands stay "
        "exactly where they are; the big boy, his tiffin stack and the desk do not change. Nothing shiny or new. ")
for v in "ab":
    J(f"04-food{v}", R("04", f"food{v}"), [C("04food-a"), C("dabba-ref-02a")], G.format(c=FOOD).replace(
        "Image 1 is", "Image 2 shows the boy's real tiffin box from another shot (shape and material only). Image 1 is"),
      "3:2")

MID = ("Image 1 and image 2 are two keyframes of the same shot of our anime short (same camera, same room). Draw the "
       "IN-BETWEEN drawing exactly HALFWAY from image 1 to image 2: {who} each turn only HALFWAY from their image 1 pose "
       "toward their image 2 pose (heads and shoulders halfway turned, a three-quarter view where image 1 shows the "
       "back of the head and image 2 a profile), eyes open, mouths just opening (not yet the big laugh of image 2). "
       "Same children, same hair, clothes, size and seat; every body anatomically possible. Everything else is image "
       "1 exactly: the camera, crop, desks, bowls, floor, walls, windows{keep}. No text.")
J("04-Lmid-a", R("04", "Lmid-a"), [C("04L-a"), C("04L-b")], MID.format(
    who=("the four children in the middle and front of the picture (the boy at the second desk, the girl with a long "
         "braid and glasses, the girl with the yellow hairband, the girl with the red bow and braid)"),
    keep=", and the two boys at the back desk at the top"), "2:3")
J("04-Lmid-b", R("04", "Lmid-b"), [C("04L-a"), C("04L-b")], MID.format(
    who=("the four children in the middle and front of the picture (the boy at the second desk, the girl with a long "
         "braid and glasses, the girl with the yellow hairband, the girl with the red bow and braid)"),
    keep=", and the two boys at the back desk at the top"), "2:3")
for v in "ab":
    J(f"04-Rmid-{v}", R("04", f"Rmid-{v}"), [C("04R-a"), C("04R-b")], MID.format(
        who=("the five seated children (the curly-haired boy and the boy beside him at the back desk, the girl with "
             "the white bow and ponytail, whose right arm rises halfway toward her point of image 2, the boy at the "
             "middle desk, the boy in the navy turban)"),
        keep=", and the standing curly-haired boy with glasses who points (he stays exactly as in image 1)"), "2:3")
ROAR = ("Image 1 is a crop of an approved frame of our anime short. Return the SAME image edited in place: identical "
        "camera, framing, crop, scale, colours, lighting, outlines and line style. Change ONLY: the alternate drawing "
        "of a laugh shake: every laughing child's head dips a little down and forward and the shoulders rise a little "
        "(hunched with laughter), mouths still laughing open but a little smaller, eyes stay OPEN (not closed "
        "crescents). Same positions, same seats, same size, same hair and clothes; pointing arms stay where they are. "
        "The desks, bowls, floor, walls and windows do not change. Eyes dry, no tears. No text.")
SETTLE = ("Image 1 is a crop of an approved frame of our anime short. Return the SAME image edited in place: identical "
          "camera, framing, crop, scale, colours, lighting, outlines and line style. Change ONLY the children's "
          "mouths: the laughter has died down, every child's mouth is now CLOSED (lips together, no teeth): a small "
          "mocking closed smirk on some, a blank cold stare on others; eyes open. Heads, bodies, arms (pointing arms "
          "too), hair and clothes stay exactly as in image 1. The desks, bowls, floor, walls and windows do not "
          "change. Eyes dry, no tears. No text.")
for side in "LR":
    J(f"04-{side}roar", R("04", f"{side}roar"), [C(f"04{side}-b")], ROAR, "2:3")
    J(f"04-{side}settle", R("04", f"{side}settle"), [C(f"04{side}-b")], SETTLE, "2:3")
J("04-bully-mid", R("04", "bully-mid"), [C("04bully-a"), C("04bully-b")], (
  "Image 1 and image 2 are two keyframes of the same shot of our anime short. Draw the IN-BETWEEN exactly HALFWAY: "
  "the big boy's head halfway from its image 1 position and tilt to its image 2 position, his grin opening halfway "
  "into the laugh (mouth half open), eyes open. Same body, shirt, arms, watch, tiffin stack; the small boy beside him "
  "and his food are image 1 exactly. No text."), "1:1")
J("04-bully-roar", R("04", "bully-roar"), [C("04bully-b")], G.format(c=(
  "the big boy's head only: the alternate drawing of his laugh: his head dips a little down and forward, mouth still "
  "laughing open but a little smaller, eyes OPEN. Same face, hair, size. The small boy and his food do not change. ")),
  "1:1")
J("04-bully-settle", R("04", "bully-settle"), [C("04bully-b")], G.format(c=(
  "the big boy's mouth only: the laugh ends in a CLOSED smug grin (lips together, both corners up, no teeth), eyes "
  "open looking down at the small boy. Head, hair and body unchanged. The small boy and his food do not change. ")),
  "1:1")
KID2 = ("Keep the curly-haired boy's glasses, curly hair, ear, eyes, head position, face outline, chin and nose exactly; "
        "his pointing arm and everything else unchanged. ")
J("04-kid2-closed", R("04", "kid2-closed"), [C("04kid2-a")], G.format(c=(
  "the curly-haired boy's mouth only (he is seen in profile, pointing): his mouth CLOSED in a gleeful mocking grin, "
  "lips together with his two buck front teeth resting over the lower lip, mouth corner up. ") + KID2), "1:1")
J("04-kid2-slight", R("04", "kid2-slight"), [C("04kid2-a")], G.format(c=(
  "the curly-haired boy's mouth only (he is seen in profile, pointing): mouth only SLIGHTLY open (a small dark gap, "
  "his two buck front teeth showing), about a third as open as now. ") + KID2), "1:1")
json.dump({"jobs": jobs}, open(f"{TB}/jobs1.json", "w"), indent=1)
print(len(jobs), "jobs")
