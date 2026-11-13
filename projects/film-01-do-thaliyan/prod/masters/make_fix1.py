# Fix round 1 jobs for the Scene 1 set masters. Run from the repo root.
# Cause fixes: WIDE-N is attached only where the verandah row is in the picture; every state is said in words;
# board panels are camera-only; each prompt says what is NOT in the picture.
import json
from PIL import Image
P="projects/film-01-do-thaliyan/"
M=P+"prod/masters/"; W=M+"fix-r1/"
# look-only crops (no whole house in them)
Image.open(M+"old-r1/DOOR-N.png").crop((1130,130,1560,750)).save(W+"ref-door.png")
Image.open(M+"WIDE-N.png").crop((1050,150,1672,450)).save(W+"ref-bulbdoor.png")
Image.open(M+"WIDE-N.png").crop((900,100,1672,780)).save(W+"ref-doorside.png")
jobs=[]
ED=("In-place edit of the FIRST attached picture (a set master: a background painting for a 2D anime film). Keep the SAME drawing, "
    "camera, framing, light, colours, brush texture and every object exactly in place. Change ONLY what is named below; everything "
    "else stays identical. No people, hands or animals, no steam, moths, mist bands or dust, no text. ")
def edit(id,src,change,extra=[]):
    jobs.append({"id":id,"aspect":"16:9","out":W+id+".png","refs":[M+src]+extra,"prompt":ED+"CHANGE ONLY: "+change})
NIGHT="exactly the paint style and palette of the attached LOOK night picture (deep blue-green night, soft depth haze)"
MORN="exactly the paint style and palette of the attached LOOK morning picture (pale low sun, cool shadows warming, dew, soft painted depth haze, no mist bands)"
def draw(id,panel,body,morning=False,extra=[]):
    refs=([P+"board/frames-ek/"+panel+".png"] if panel else [])+[P+("prod/look/LOOK-B-morning.png" if morning else "prod/look/LOOK-B-night.png")]+extra
    pan=("The FIRST attached picture is a greyscale storyboard panel: use it for the CAMERA and COMPOSITION ONLY; ignore its props, "
         "people, animals, steam and shadows, they are old. " if panel else "")
    p=(f"SET MASTER for a Japanese 2D anime film, full colour, 16:9, a painted cinematic background in {MORN if morning else NIGHT}. "
       f"The LOOK picture is for paint style and colour ONLY: draw none of its objects. {pan}"
       f"NO people, NO hands, NO animals, NO steam, moths, mist bands or dust (added later as overlays). No text. {body}")
    jobs.append({"id":id,"aspect":"16:9","out":W+id+".png","refs":refs,"prompt":p})

edit("DOOR-N-plate","old-r1/DOOR-N.png","the LEFT woven mat (his mat). Remove the steel plate with the food completely; where it was the mat is bare woven straw. "
     "The brass lota stays exactly where it is, standing on that mat near its back edge. There is NO plate anywhere in the picture.")
edit("DOOR-N-post","old-r1/DOOR-N.png","the far LEFT end of the verandah. Add ONE round weathered wooden post, the same post as in the SECOND attached picture "
     "(the approved wide view of this same house). It stands on the cement verandah floor at the front left corner, just left of the left mat's left end, "
     "and rises straight up to hold the front left corner of the tin roof. Warm bulb light on its right side, dark on its left. The night trees stay behind it. "
     "Do not copy anything else from the second picture.",[M+"WIDE-N.png"])
edit("TOP-N-lota","old-r1/TOP-N.png","the brass lota on the LEFT mat. Move it from the left end of that mat to the TOP RIGHT corner of the same LEFT mat: "
     "it stands about one lota-width in from that mat's right edge and one lota-width below that mat's top edge. Where it stood before, the mat is bare weave. "
     "Same lota, same size, still seen straight from above, full of water, with its small soft shadow. Exactly ONE lota in the picture; the RIGHT mat stays empty.")
edit("TOP-N-jamb","old-r1/TOP-N.png","the top right corner, where a wooden door jamb is drawn in side perspective with a lit tiled floor behind it. Remove both. "
     "This is a straight-down view of a floor, so nothing stands up there: the pale stone line of the wall foot along the top edge runs on straight to the right edge, "
     "and below it is the same bare cement floor, with a soft warm glow of light on the cement at the far right edge. Flat, seen from straight above.")
edit("LAP-N","old-r1/LAP-N.png","two things. (1) Remove the brass lota at the top right completely: the woven mat edge and the cement floor continue there. "
     "There is no lota in this picture. (2) The saree cloth on her legs: add the print of the saree in the SECOND attached picture (her colour sheet): small maroon "
     "five-petal flowers scattered evenly ALL OVER the cream cloth, following the folds. Keep every fold, the border bands, both hands, the green bangles, "
     "the plate with its food and the mat exactly as they are.",[P+"prod/look/AMMA-colour-sheet.png"])
edit("HIGH-N","old-r1/HIGH-N.png","two small things on the house at the upper right. (1) The small brass lota on the LEFT mat: move it from the left of the plate "
     "to BEHIND the plate, between the plate and the foot of the wall, standing on the mat; where it stood, bare mat. One lota only. "
     "(2) The door leaf: redraw it as the door in the SECOND attached picture: weathered grey-green vertical planks, ONE horizontal mid-rail with a round iron ring handle, "
     "in a grey-green wooden frame; no ledge boards at top and bottom, no sliding bolt. The door stays shut, same size and place.",[W+"ref-door.png"])
edit("HAND-N","old-r1/HAND-N.png","the brass lota. Its whole base must stand ON the woven mat, no part of it on the bare cement behind the mat. "
     "Move it a little toward the camera so it stands on the mat directly behind the plate's far rim, the bottom of the lota hidden behind that rim, "
     "woven mat visible on both sides of it. Behind the mat the bare cement floor is empty. Same lota, same size, still full of water.")
edit("BULB-N","old-r1/BULB-N.png","two things. (1) Remove the grey cone-shaped shadow on the wall to the right of the bulb: plain warm lit plaster there. "
     "(2) In the lower right corner add the top left corner of the door frame of this house, as in the SECOND attached picture (look of the frame only): "
     "a weathered grey-green wooden frame whose top left outer corner is about 85 percent across and 36 percent down the picture; the frame runs to the right edge "
     "and down to the bottom edge; inside it the plain dark opening of the open doorway. The bulb, its pipe, the roof and the rest of the wall do not change.",[W+"ref-bulbdoor.png"])
edit("LATCH-N","old-r1/LATCH-N.png","the iron chain hanging on the door frame. Remove the whole chain, every link. The small iron plate with its screw may stay, with a plain empty iron staple. "
     "Where the chain hung there is only the weathered painted wood of the frame.")
edit("PUMP","old-r1/PUMP.png","two things. (1) In the far middle distance, left of centre: remove the small padlocked hut, the straw stack beside it, the bamboo clump, the tree next to them, "
     "the pole and the small street light. Replace them with the same misty open field and soft far tree line as the rest of the distance. "
     "(2) The pump spout: no water runs from it; the spout is dry, the bucket under it holds still water. Nobody is pumping.")
edit("WHEEL","old-r1/WHEEL.png","the small things on the LEFT mat (his mat). The steel plate stays exactly where it is. Move the brass lota so it stands IN FRONT of the plate: "
     "on the front strip of the mat, between the plate and the camera, overlapping the plate's near rim. Remove the wet ring that is left of the lota: bare dry mat there. "
     "Add one faint wet ring on the mat BEHIND the plate, between the plate and the wall: a thin flat dark ellipse of damp weave, partly hidden by the plate's far rim. "
     "The ring is on the mat, never on the cement. The lota is empty.")
edit("OTS","old-r1/OTS.png","two things. (1) Remove the man's shoulder and the red check cloth in the bottom left corner completely: there is the dirt lane, the grass and the "
     "corner of the cement step, continuing as around it. No person in the picture. (2) On the LEFT mat (his mat): the steel plate stays where it is; move the brass lota "
     "to stand IN FRONT of the plate, on the front strip of the mat between the plate and the camera, overlapping the plate's near rim; add one faint wet ring on the mat "
     "BEHIND the plate, between the plate and the wall, a thin flat dark ellipse of damp weave. The ring is on the mat, never on cement.")
edit("POV-M","old-r1/POV-M.png","the bottom right corner. The steel plate stays exactly where it is. Remove the brass lota from behind the plate. "
     "Put the same lota, empty, on the woven mat to the picture LEFT of the plate (the lane side), touching the plate's left rim, standing fully on the mat. "
     "Where the lota stood before, behind the plate toward the wall, the woven mat continues and carries one faint wet ring: a thin dark circle of damp weave, "
     "partly hidden by the plate's far rim. The ring is on the mat, never on the cement.")

draw("LOW-N","S1-02-P1",
     "CAMERA: knee height, 40 cm above the verandah floor, just outside the threshold of the door, close to it, looking UP and along the front wall toward the lane end. "
     "RIGHT third: the open doorway seen from close and low: its weathered grey-green wooden frame rises out of the top of the picture; the doorway is a plain dark opening "
     "with a dim warm room beyond (the door leaf is inside, out of sight). Just left of the frame top: one bare bulb on a short pipe, glowing warm, the edge of the tin roof above it. "
     "CENTRE: the plain plaster front wall running away to the left in perspective, peeled at its foot. LEFT: at the far end of the verandah ONE wooden post holds the roof corner; "
     "beyond it dark night, neem leaves and bamboo. BOTTOM: a strip of the cement verandah floor; a soft wedge of warm room light on the floor in front of the door only; "
     "in the bottom LEFT corner the door end of one woven straw mat, BARE. Because the camera looks up, the rest of the floor is below the picture. "
     "The THIRD attached picture shows the look of this door frame, bulb, wall and mat weave from another camera: copy the look, not its camera. "
     "NOT in the picture: no plate, no bowl, no food, no lota, nothing on the mat; no second mat; the post stands on bare cement at the far end, never on a mat; "
     "no second house, no hut, no street light.",extra=[W+"ref-doorside.png"])
draw("FACE-N",None,
     "BACKDROP for a close-up: the whole picture is out of focus. It shows ONLY: empty deep blue-green night air, very dark; a few large soft blurred neem leaf sprays "
     "hanging in from the top left corner and the left edge; soft dark depth haze behind them. At the far RIGHT edge a faint warm orange glow fades in, from a bulb that is outside the picture. "
     "Nothing is sharp. NOT in the picture: no house, no wall, no fence, no boundary wall, no door, no roof, no verandah, no mats, no plates, no lota, no lane, no ground detail, "
     "no street light, no pole, no wire, no moon, no stars.")
draw("DOG-N","S1-12-P1",
     "CAMERA: low in a dirt village lane at night, long lens. The picture shows ONLY: the dirt lane running away into the dark at the left; one small cold street light on a pole, far and small at the left, "
     "with a little cold light on the lane under it; right of centre one round rice-straw stack; behind it at the right a bamboo clump; dark soft trees behind; a few weeds. "
     "The lane in the foreground centre is empty and flat (a dog is added later). "
     "NOT in the picture: no house of any kind, no hut, no wall, no roof, no verandah, no door, no bulb, no warm light anywhere, no mats, no plates, no lota, no moon, no dog.")
draw("ROOSTER","S1-27-P1",
     "CAMERA: eye height, medium shot, looking into an empty plot beside a village lane at first light. The picture shows ONLY: at the left a neem tree with its trunk and leaves; "
     "right of centre one round rice-straw stack on the bare plot, first sun on its top; behind it at the right a bamboo clump; far soft trees in painted depth haze; a small pale sun low in the haze. "
     "The top of the stack is empty (a bird is added later). "
     "NOT in the picture: no house of any kind, no hut, no wall, no roof, no verandah, no post, no door, no bulb, no mats, no plates, no lota, no pole, no street light, no bird.",morning=True)
json.dump({"jobs":jobs},open(M+"jobs-fix1.json","w"),indent=1)
print(len(jobs),"jobs")
