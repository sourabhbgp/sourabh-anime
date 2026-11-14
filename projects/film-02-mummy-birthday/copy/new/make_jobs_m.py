import json, shutil, os
C="projects/film-02-mummy-birthday/chars/"; NW="projects/film-02-mummy-birthday/copy/new/"
W1=json.load(open(NW+"jobs-w1.json"))["jobs"]; W2=json.load(open(NW+"jobs-w2.json"))["jobs"]
MUMFACE=("HER FACE (most important): she must be EXACTLY the woman in image 1 (face close-up) and image 2 (her sheet): an "
"oval adult face with soft full cheeks, almond-shaped dark-brown eyes with visible upper lids and lashes, thin arched brows, a small "
"defined nose, natural lips, loose wavy hair strands framing her face, centre parting with red sindoor, red bindi, black-bead "
"mangalsutra. The woman in the LAST image is an OLD design that must NOT appear: no round baby face, no huge round eyes, no "
"chibi proportions. Keep only her pose, place, action and feeling from the last image.")
LEADX=("If he is in the frame: the young man of the lead sheet (spiky black hair, NOT curly; navy t-shirt with mustard collar "
"and cuffs; BLACK SHORTS, never grey track pants; barefoot).")
EYE={"s1a-twirl":1,"s1b-ask":1}
EYETXT=(" EYELINE: her son's bare feet on the sofa arm are at the LEFT EDGE of the picture; she looks AT them: face turned to "
"picture-left, pupils in the picture-left corners of her eyes, gaze slightly down. NOT to the right, NOT at the camera.")
REDO1=["s1a-twirl","s1b-ask","s1b-two","s3h-give","s3h-wave","s3h-hurt","s4i-look","s5k-call","s5r-door","s6a-bed-sad","s6a-switch"]
TOD={"s5k-call":"evening","s5r-door":"evening","s6a-bed-sad":"night","s6a-switch":"night"}
SHEET={"morning":C+"mummy-sheet-E.png","evening":C+"mummy-sheet-evening-d.png","night":C+"mummy-sheet-night-d.png"}
def build(j,tod):
    old=j["refs"][0]; lead=[r for r in j["refs"] if "lead-sheet" in r]
    refs=[C+"mummy-face-D2.png",SHEET[tod]]+lead+[old]
    p=j["prompt"].replace("Image 1 is one vertical frame","The LAST image is one vertical frame").replace("image 1","the last image").replace("Image 1","The last image")
    p=MUMFACE+(EYETXT if j["id"] in EYE else "")+" "+LEADX+"\n\n"+p
    return {"id":j["id"],"refs":refs,"out":j["out"],"prompt":p}
A=[build(j,TOD.get(j["id"],"morning")) for j in W1 if j["id"] in REDO1]
B=[]
for j in W2:
    if j["id"] in ["s1b-falter","s1b-odd","s3h-busy","s5k-hurt","s6a-dark"]:
        tod=TOD.get({"s5k-hurt":"s5k-call","s6a-dark":"s6a-bed-sad"}.get(j["id"],"x"),"morning")
        refs=[j["refs"][0],C+"mummy-face-D2.png"]+[r for r in j["refs"] if "lead-sheet" in r]
        B.append({"id":j["id"],"refs":refs,"out":j["out"],"prompt":j["prompt"]+" Her face stays exactly the woman of image 1 and image 2 (same oval adult face, almond eyes, wavy strands)."})
os.makedirs(NW+"rejected",exist_ok=True)
for j in A+B:
    if os.path.exists(j["out"]): shutil.copy(j["out"],NW+"rejected/"+j["id"]+"-oldmum.png")
json.dump({"defaults":{"aspect":"16:9"},"jobs":A},open(NW+"jobs-m1.json","w"),indent=1)
json.dump({"defaults":{"aspect":"16:9"},"jobs":B},open(NW+"jobs-m2.json","w"),indent=1)
print(len(A),len(B))
