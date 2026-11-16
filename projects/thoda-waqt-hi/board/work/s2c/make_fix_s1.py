# Edit ONLY the lead in a Scene 2 frame to match Scene 1's lead (build, face, rendering). Usage: make_fix_s1.py OUT.json ID [ID ...]
import json, sys
BD='projects/thoda-waqt-hi/board'; F=f'{BD}/frames'; W=f'{BD}/work/s2c'
EXTRA={
 'S2-12a':"This is an extreme close-up of his eyes only: change only the eyes, brows, lids and the visible skin and hair to match Scene 1's face and rendering (the eye drawing, lashes and layered iris highlights of image 2's first panel); keep the framing, the full standing water on the lower lids, no tear on the skin.",
 'S2-12b':"This is a close-up of his face and shoulders: his face must be the face of image 3 (Scene 1), in the cool morning light; keep his gaze, the eyes full of standing water on the lower lids, mouth closed, no tear on the cheek.",
}
def job(fid):
    p=("Portrait 9:16 vertical film frame (keep it a tall 9:16 portrait). Image 1 is the frame to EDIT. Image 2 shows the young man in four APPROVED frames from Scene 1 of this same film: he must look exactly like THAT young man. Image 3 is his Scene 1 face close-up (the face to copy). Image 4 is his master face. "
       "Edit image 1. Change ONLY THE YOUNG MAN; keep his mother, the room, the camera, the framing, the light, every position and pose, his clothes and their damp state, and every contact exactly as they are. Make him match Scene 1: "
       "BUILD as Scene 1 (measured on S1-02a): his shoulder width is only about 1.6 times the width of his head including the hair (about 2.8 times the width of his face): NARROW, gently SLOPING shoulders, a thin neck, thin upper arms and wrists, a slim lean chest, no muscle at all; the oversized navy tee hangs LOOSE off his shoulders with soft folds and drop-shoulder seams. The tee is DAMP, not wet: MATTE cloth with a few darker damp patches on the shoulders and sleeves, NO gloss, NO shine, NO wet sheen; skin dry. "
       "FACE: the Scene 1 face of images 2 and 3: a slightly long face with a defined, slim jaw and chin, high cheekbones, the same eye shape (gold eye = his RIGHT eye on picture LEFT, dark brown on picture right), the same nose and mouth, about 20; "
       "HAIR: the same black hair shape as Scene 1, here damp and half dried, strands over the forehead; "
       "RENDERING: the rich Scene 1 rendering on him: fine ink lines, soft painted shading and highlights on skin, hair and cloth (not flat), in this frame's cool morning light. "
       "His head stays the right size for his body (about 8 heads tall), never bigger. Keep his expression and the no-tears-on-the-cheek rule. "
       +EXTRA.get(fid,"")+" No text, no borders.")
    return {"id":fid,"prompt":p,"out":f"{F}/{fid}.png","note":"him matched to Scene 1 (slimmer build, S1 face, S1 rendering); everything else kept",
            "refs":[f"{F}/{fid}.png",f"{W}/S1-HERO-REF.png",f"{F}/S1-03c.png","brand/characters/lead/master-face.png"]}
json.dump({"defaults":{"aspect":"9:16","board":BD},"jobs":[job(i) for i in sys.argv[2:]]},open(sys.argv[1],'w'),indent=1)
print(sys.argv[2:])
