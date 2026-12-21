import json
P='projects/reel16-kitne-aaye/board/'; D=P+'work-s6-4/'
T="""Finish image 1, a rough of one anime film frame (9:16). Image 1 fixes the camera, the size and the place of everything. The head, face, hair, glasses, neck, collar, button strip and his near shoulder (picture left) are FINAL: keep them at exactly the same place, same size, same line weight, same flat cel colours. Turn the flat blocks into finished drawing in the same style (clean dark ink outline, flat blue-grey kurta colour, one darker tone for folds):
1. BODY: the plain kurta goes on down to the bottom edge of the picture, chest and belly of a slim man of 50, seen three-quarter like the head. The seams of the kurta run on without a break.
2. HIS NEAR ARM (picture left): the upper arm hangs down relaxed beside the body, sleeve on, and runs out of the picture through the bottom edge. No near hand and no near forearm is seen.
3. HIS FAR ARM (picture right): exactly where the blocks are. The far shoulder is at the same height as the near one, the arm goes forward to picture right and a little down, as when a man has just pushed a door open and his hand is still on it. The sleeve is ROLLED UP to a thick cuff just below the elbow, like the lifted sleeve in image 2; a short piece of bare forearm leaves the picture through the RIGHT edge between 53 and 63 percent of the height. No hand is seen. The arm is slim, one natural bend at the elbow, correct length.
BACKGROUND: completely plain flat light grey, exactly as in image 1, up to the clean outline. No shadow, no door, no wall, no text, no frame.
Image 2 shows the same man and kurta: use it only for the rolled sleeve, the folds and the forearm."""
J=[dict(id=f's64-body-{i}',out=D+f'body-{i}.png',aspect='9:16',refs=[D+'c/guide.png',D+'c/ref-sleeve.png'],prompt=T,note='body for the locked head of S6-4') for i in (1,2)]
json.dump({'board':P[:-1],'jobs':J},open('board/work-s6-4/jobs/j1.json','w'),indent=1)
