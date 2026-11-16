# Step 1 masters: make him the SAME person in S2-11a, S2-12b, S2-14a, S2-15a. Usage: make_masters.py OUT.json ID [ID ...]
import json, sys
BD='projects/thoda-waqt-hi/board'; F=f'{BD}/frames'
WHO=("HE IS ONE FIXED PERSON, EXACTLY the young man of image 2 (Scene 1, approved): the same FACE (a defined adult jaw and chin, defined cheekbones, the same nose, mouth and eye shape) and the same PROPORTIONS: an AVERAGE build, neither skinny nor muscular; a normal ADULT neck about HALF the width of his face, with the neck muscles visible; shoulders, seen from the front, about 1.5 times the width of his head including the hair; not thin, not boyish; the GOLD eye is his RIGHT eye on picture LEFT, the dark BROWN eye on picture right; black hair in the same shape, here damp and half dried, a heavy fringe with strands over the forehead. AGE: a young adult of about 20: an adult jaw and neck (a hint of the Adam's apple), adult proportions, NEVER boyish, never a child's round face or big head. CLOTHES and POSE from image 3 (his sheet for this morning): the oversized navy ringer tee hanging loose, DAMP and MATTE with darker damp patches on the shoulders and sleeves (no gloss), mustard collar and cuffs, damp black shorts, bare feet; head the right size for his body. RENDERING: the rich rendering of image 2 (fine ink lines, soft painted shading and highlights), in this frame's cool grey morning light. ")
SPEC={
 'S2-12b':("Image 4 is another approved Scene 1 close-up of him (the same person).",f'{F}/S1-02a.png',
   "Keep his gaze (a little to picture RIGHT), his restrained expression (inner brows slightly up, eyes full of standing water on the lower lids, rims a little red, mouth closed, no tear on the cheek), the framing, the window and curtain behind him."),
 'S2-11a':("Image 4 is his approved face close-up in this same scene (the same person).",f'{F}/S2-12b.png',
   "Here he is seen three-quarter from BEHIND, sitting on the bed's edge, head bowed: keep the pose, the camera, the room exactly; fix his build, hair shape and clothes to the master, and the little of his face that shows."),
 'S2-14a':("Image 4 is his approved face close-up in this same scene (the same person).",f'{F}/S2-12b.png',
   "Keep his pose (leaning forward a little, fingers interlaced between his knees, head lifted a little), his expression (eyes full, mouth closed, no tear on the cheek), and keep his mother, the room, the camera and the light exactly."),
 'S2-15a':("Image 4 is his approved face close-up in this same scene (the same person).",f'{F}/S2-12b.png',
   "Keep his pose (hands loose on his thighs, head lifted a little), his expression (eyes full, mouth closed, no tear on the cheek), and keep his mother with her hand on his shoulder, the room, the camera and the light exactly."),
}
def job(fid):
    four,ref4,keep=SPEC[fid]
    p=("Portrait 9:16 vertical film frame (keep it a tall 9:16 portrait). Image 1 is the frame to EDIT. Image 2 is the FACE and PROPORTION MASTER: the young man in an approved Scene 1 frame (copy his face, neck, shoulders, age and the rich rendering, not the night light or the wet skin). Image 3 is his sheet for this morning: his CLOTHES (damp) and pose only. "+four+
       " Edit image 1. Change ONLY THE YOUNG MAN so he is exactly this one person. "+WHO+keep+" No text, no borders.")
    return {"id":fid,"prompt":p,"out":f"{F}/{fid}.png","note":"master for this camera: him as ONE person (S0-lead-morning build and clothes, Scene 1 face, young adult)",
            "refs":[f"{F}/{fid}.png",f"{F}/S1-03d.png",f"{F}/S0-lead-morning.png",ref4]}
json.dump({"defaults":{"aspect":"9:16","board":BD},"jobs":[job(i) for i in sys.argv[2:]]},open(sys.argv[1],'w'),indent=1)
print(sys.argv[2:])
