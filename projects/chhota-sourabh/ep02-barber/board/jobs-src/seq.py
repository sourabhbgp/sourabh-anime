"""Sequence sheets for the feeling pass (FABLE-BRIEF-FEELING.md): one 1:1 image per section, 6 panels (3 columns x 2 rows)."""
import json
B = "projects/chhota-sourabh/ep02-barber/board"
F = B + "/frames/"
MASTER = "brand/characters/chhota-sourabh/master.png"
# Codex image_gen takes at most 5 reference images: the barber body sheet and the brush sheet are stacked in one
# picture, and shop views A and C sit side by side in one picture.
REFS = [F + "S0-boy-barber.png", MASTER, F + "S0-barber-B.png", B + "/jobs-src/REF-barber-body+brush.png",
        B + "/jobs-src/REF-shop-A+C.png"]

SHEET = ("A storyboard sequence sheet: ONE square image divided into 6 equal upright (portrait) panels in a grid of 3 columns "
 "and 2 rows, with thin white gutters between the panels. Reading order: top row 1, 2, 3 from left to right, bottom row "
 "4, 5, 6 from left to right. Each panel carries only its own number (1 to 6), small, in its top-left corner. There is NO "
 "other text anywhere: no captions, no labels, no speech bubbles, no letters on signs, no logos, no watermark. The six "
 "panels are consecutive moments of ONE continuous silent scene in the SAME small Indian neighbourhood barber shop, with "
 "the SAME two people in the same clothes and the same light in every panel. Finished full colour, in the same illustrated "
 "anime style as the attached character sheets: clean dark ink outlines, flat cel colour, one or two shade tones. ")

PLACE = ("THE PLACE (exactly as the attached picture that shows two views of the empty shop side by side): pale green walls with cream tiles on the lower half, a wooden "
 "waiting bench, a hairstyle chart and a calendar on the back wall, a wall fan, a ceiling fan and a tube light, the open "
 "shop front with bright warm morning daylight at the far picture-LEFT, grey floor. A maroon barber chair with chrome arms; "
 "a wooden plank lies across its arms and the small boy sits on the plank. The camera always stands on the counter side "
 "and looks into the room; the wall mirror is behind the camera and is NEVER seen in any panel. ")

BOY = ("THE BOY (exactly the child on the attached sheet with the cape and cut hair, and the attached boy master): Chhota "
 "Sourabh, about 4 years old, round soft cheeks, small nose and mouth, messy spiky black hair in the middle of a haircut. "
 "His RIGHT eye is gold (it is on the picture-left when he faces us) and his LEFT eye is brown. An off-white barber cape "
 "is tied at his neck and covers his whole body; BOTH HIS HANDS STAY UNDER THE CAPE and are never visible. Short black "
 "cut-hair clippings are stuck all over his face in every panel (nose, both cheeks, forehead, upper lip, chin), a few "
 "sticking out past the outline of his cheeks, and many lie on the cape; none are ever removed. HE NEVER SMILES IN ANY "
 "PANEL: no grin, no smirk, no upturned mouth corners. His mouth is small and quiet, and his feeling shows only in his "
 "eyes, his brows and where his head points. His HEAD always turns and tips toward the thing he looks at, and BOTH "
 "irises point exactly at that thing. No sweat drops, no blush lines, no sparkles, no anime emotion marks. ")

BARBER = ("THE BARBER (exactly the man on the attached grey-moustache face sheet, wearing the body and shirt of the attached "
 "barber sheet): about 50, tall and lean, warm brown skin, a long hard face with deep frown lines, heavy-lidded narrow "
 "eyes, thick grey brows, a big curled GREY handlebar moustache, grey hair slicked straight back. Pale blue small-check "
 "half-sleeve shirt, a black comb in the breast pocket, a small white napkin over his LEFT shoulder, dark trousers. A "
 "steel kada and a thin red thread on his LEFT wrist only; nothing on his right wrist. He looks stern and a little scary "
 "to a small child, but he is not cruel: he is simply a busy craftsman lost in his work. He is drawn as a WHOLE person "
 "with his head and face inside the panel wherever the panel says so. He stands at the boy's left side, which is the "
 "picture-RIGHT side of the chair. HE NEVER LOOKS AT THE BOY'S FACE and never at the viewer: his eyes are only on the "
 "hair he is cutting, on his tools, or on his own arm. His arms have normal human length and his hands normal size; when "
 "he needs something he moves his whole body to it. He never rests a flat palm on the boy's head. No glasses. ")

BRUSH = ("THE BRUSH (exactly the brush on the lower half of the attached sheet that shows the barber's body, hands and arms on top and the brush below): a barber's neck brush with a round soft pure white bristle dome on a glossy "
 "red handle with a round red base; the dome is about as wide as a man's fist. THE BRUSH NEVER TOUCHES THE BOY, his face, "
 "his hair or his cape in any panel. ")

END = (" Keep the boy, the barber, the brush, the chair, the cape and the shop identical from panel to panel. Check before "
 "finishing: the boy does not smile anywhere; his hands are never visible; the barber never looks at the boy; the brush "
 "touches nothing of the boy; the kada and red thread are on the barber's LEFT wrist; nobody has an extra or a missing "
 "hand; only the six panel numbers are written.")

HOPE = (SHEET + PLACE + BOY + "His eyes are dry in every panel: no tears. His lips are pressed shut in every panel. " + BARBER +
 "In this section he holds long steel scissors in his RIGHT hand and his LEFT hand lifts a lock of the boy's hair between "
 "two fingers. " + BRUSH +
 "In this section it stands upright on the counter in the foreground, at the bottom picture-LEFT. "
 "THE FEELING OF THIS SECTION: the boy's face itches from the cut hair, he has seen the one thing that could clean it, and "
 "he silently hopes the stern barber will use it on him, but he is too scared to ask. Quiet, still, a little sad, very "
 "cute. "
 "PANEL 1 (close-up of the boy alone, camera straight in front of him at his eye height): his face fills about half the "
 "panel width, the cape shoulders at the bottom edge. His head is tipped DOWN and turned a little toward picture-LEFT, and "
 "both irises sit in the lower-left corners of his eyes: he is staring at something low and off the panel at picture-left "
 "(the brush). Longing: eyes wide open and steady with big highlights, upper lids high, the inner ends of the brows lifted "
 "a little, the mouth a small closed flat line, a touch sad. At the very top edge only the barber's two working hands: "
 "left fingers lifting a lock, the scissor tips snipping; a few cut hairs drifting down. "
 "PANEL 2 (two-shot from the counter, lens at counter height looking slightly up): the white brush stands big and a "
 "little soft in the foreground at the bottom-left corner, the brightest thing in the panel. Behind it, in the middle of "
 "the panel, the boy in the chair seen from the lap up, his face about a fifth of the panel width, head tipped down and "
 "turned toward the brush, both irises down-left on it, the same longing face. At picture-right, just behind the side of "
 "the chair, the barber stands, seen from the belt up, his WHOLE head and face inside the panel near the top-right, in "
 "three-quarter view facing picture-left, head bent over the boy's hair, heavy-lidded eyes on his scissor tips, cutting. "
 "PANEL 3 (exactly the same camera and framing as panel 2; only the boy's head and eyes have changed): the boy has turned "
 "his head UP and toward picture-RIGHT to look at the barber's face: chin lifted, both irises in the upper-right corners "
 "of his eyes, aimed at the barber's face. A silent question, hope mixed with fear: eyes very wide, both brows raised "
 "high with the inner ends up, lips pressed tight and small. The barber is exactly as in panel 2, still looking down at "
 "the hair he is cutting, NOT at the boy, noticing nothing. The brush is still in the foreground at the bottom-left. "
 "PANEL 4 (low-angle close-up of the barber alone, seen from the boy's eye height looking up at him): his head and chest, "
 "the face about a third of the panel width, head tilted down toward picture-left, stern concentration: brows drawn "
 "together, heavy lids, both irises visible and looking down at the tips of his scissors, which snip the tips of the "
 "boy's black hair spikes just entering the bottom-left corner. The ceiling fan and the tube light behind his head. He "
 "looks at nobody. "
 "PANEL 5 (the same camera and framing as panel 2): the boy has turned back: head tipped down and toward picture-left "
 "again, both irises down-left on the brush in the foreground. Smaller and quieter than in panel 2: shoulders a little "
 "lower under the cape, inner ends of the brows up, eyes still wide on the brush, mouth closed and flat. The barber is "
 "unchanged, busy, scissors open above the boy's head, eyes on the hair. "
 "PANEL 6 (from the counter, the camera turned a little toward the barber): the barber has STEPPED FORWARD to the counter "
 "beside the chair and BENDS at the waist over it. He is now nearer to us and fills the right half of the panel, his head "
 "and face inside the panel at the upper right, looking down at the counter. His scissors now lie flat on the counter. "
 "The brush stands on the counter at the bottom centre-left, directly below his right shoulder, and his RIGHT hand, on a "
 "short naturally bent arm, is just closing around its red handle. Behind, at centre-left and further away, the boy in "
 "the chair, his whole face visible and not covered by anything: his head has come up and turned toward the barber's hand "
 "and the brush, both irises on the brush, eyes very wide, brows raised high, lips pressed shut, holding his breath: he "
 "thinks it is for him. The barber looks only at the brush." + END)

BETRAYAL = (SHEET + PLACE + BOY +
 "His lips are pressed shut in every panel except panels 2 and 3, where his mouth has fallen a little open. Panels 1 to 4: "
 "eyes dry, no tears. Panels 5 and 6: his eyes are FILLED with water, but NOTHING falls: no tear drop, no streak, his "
 "cheeks stay completely dry. " + BARBER + BRUSH +
 "THE FEELING OF THIS SECTION: the boy thinks the brush is finally coming for his itchy face and offers it; the barber "
 "dusts his own arm instead, puts the brush back and goes on cutting, noticing nothing. The boy is stunned, then quietly "
 "heartbroken: a small child holding back tears. Still, sad and very cute; never loud, never angry. "
 "PANEL 1 (close-up of the boy, camera in front of him at his eye height): his face fills about half the panel width. He "
 "offers his face: chin lifted high, face turned a little toward picture-right where the barber is, BOTH eyes squeezed "
 "tightly shut with small creases at the outer corners, nose scrunched, brows raised, lips pressed in a tight flat closed "
 "line (no smile), shoulders raised a little under the cape: the face a small child makes when his mother comes at him "
 "with a wet towel. At the far right edge of the panel the barber's RIGHT hand and forearm come in with the brush held "
 "upright by its red handle; a wide gap of background between the white dome and the boy; the barber's checked shirt "
 "behind his arm. "
 "PANEL 2 (two-shot from the counter, lens at counter height looking slightly up): the barber stands upright at the "
 "counter at picture-right, nearer to us than the chair, seen from the belt up, his WHOLE head and face inside the panel, "
 "in three-quarter view, head bowed, eyes on his OWN LEFT forearm, which he holds level across his own belly (the kada "
 "and red thread on that wrist, black cut hairs stuck on the forearm). With the brush in his RIGHT hand he sweeps down "
 "his own left forearm; behind the brush a clean stripe of skin, loose cut hairs falling straight down to the floor. He is "
 "cleaning HIMSELF. At centre-left and further back, the boy in the chair, his face still covered in cut hair, untouched: "
 "his chin has come down, his head is turned toward the barber's forearm, both eyes open and round, both irises on the "
 "brush on that arm, brows up, mouth fallen a little open in a small oval. Frozen. The brush's own place on the counter "
 "in the foreground at the bottom-left is EMPTY: only the scissors lie there. "
 "PANEL 3 (close-up of the boy): his face fills about half the panel width, head turned three-quarter toward "
 "picture-right, both irises in the right corners of his eyes, looking a little down at the barber's arm off the panel. "
 "Stunned and perfectly still: eyes wide and round, brows raised and pulled together at the inner ends, mouth dropped a "
 "little open in a small soft oval, every cut hair still on his face. At the right edge, soft and out of focus, a slice "
 "of the barber's checked shoulder and bowed head in profile, looking down at his own arm, away from the boy. "
 "PANEL 4 (two-shot from the counter, the camera turned a little toward the barber): the barber has stepped to the "
 "counter and BENDS at the waist over it; he fills the right half of the panel, his head and face inside the panel at the "
 "upper right, looking down at the counter. His RIGHT hand, on a short naturally bent arm directly below his shoulder, "
 "sets the brush back down on its place on the counter at the bottom centre-left; a few black cut hairs are now caught in "
 "the white bristles. Behind, at centre-left and further away, the boy in the chair, his whole face visible: head tipped "
 "down toward the brush, both irises on it as it lands, inner ends of the brows pinched up, mouth closed with the corners "
 "a little down, shoulders sunk under the cape. "
 "PANEL 5 (close-up of the boy from straight in front at his eye height): his face fills about half the panel width. Head "
 "tipped down, both irises looking down at his own chest, upper lids a little lowered but the irises and highlights "
 "clearly visible. Both eyes brimming: a thick glossy pool of tears along each lower lid, big wet shimmering highlights, "
 "nothing falling, cheeks dry. Inner ends of the brows raised and pinched together; lips pressed into a small flat line "
 "with the corners slightly down. Every cut hair still on his face. Behind him at picture-right, a little soft, the "
 "barber is back behind the chair at work, face visible, scissors in his RIGHT hand, left fingers lifting a lock, eyes on "
 "the hair, not on the boy. "
 "PANEL 6 (the same close-up framing as panel 5): the hurt side look. His head has turned a little toward picture-right "
 "and BOTH irises have slid to the far upper-right corners of his eyes, toward the barber: a slow, wounded sideways look. "
 "The eyes still brimming with water, nothing falling; brows still raised and pinched; the same small flat closed mouth. "
 "The barber behind him at picture-right is exactly as in panel 5, absorbed in the hair, not noticing at all." + END)

jobs = {"board": B, "defaults": {"aspect": "1:1", "refs": REFS}, "jobs": [
 {"id": "SEQ-hope", "prompt": HOPE, "out": F + "SEQ-hope.png",
  "note": "Sequence sheet, section 1 (the hope beat): eyes on it, two-shot, he looks up at the barber, barber busy, eyes back, he reaches"},
 {"id": "SEQ-betrayal", "prompt": BETRAYAL, "out": F + "SEQ-betrayal.png",
  "note": "Sequence sheet, section 2 (betrayal and ending): face offered, he dusts his own arm, stunned, brush back, brimming eyes, the hurt side look"}]}
json.dump(jobs, open(B + "/jobs-seq-1.json", "w"), indent=1)
print(len(HOPE), len(BETRAYAL))
