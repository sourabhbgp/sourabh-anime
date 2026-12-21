import json
exec(open('projects/reel16-kitne-aaye/board/work-s2r3b/mk_jobs1.py').read().split('jobs=[]')[0])
ONLY=" Everything not named stays exactly as in image 1, pixel for pixel where possible. "+NEVER
EMP=W+'E3-empty.png'
DOWN=" The arch behind him is EMPTY; his head, face, eyes (down on the book), shawl, body and the plate do not move. The shoulder of that arm stays exactly where it is; only the forearm and hand move, slowly, like a tired arm. A thumb and four fingers."
jobs=[]
def j(i, ref, p, extra=None):
    jobs.append(dict(id=i, refs=[ref]+(extra or []), out=W+i+'.png', prompt=EDIT+" "+p+ONLY))
j('E3-papa-smile2', W+'E3-chin-comp.png', "CHANGE ONLY Papa's face (the man in the arch): a pleased warm closed-mouth smile, both mouth corners up under the moustache, cheeks lifted a little, eyes OPEN on the boy, lower lids up a little (never closed crescent eyes). His head position and tilt, hair, glasses, body, bag and hands do not move; nothing of the boy changes.")
j('E3-down1', EMP, "CHANGE ONLY the boy's raised RIGHT forearm and fist (at picture left): it has come down a third of the way: the fist now at 33 percent across and 47 percent down, at his chest beside the shawl, the thumb still half up and loosening, the forearm slanting."+DOWN)
j('E3-down2', EMP, "CHANGE ONLY the boy's raised RIGHT forearm and fist (at picture left): it has come down two thirds of the way: the hand now at 31 percent across and 55 percent down, just above the table edge, the fist opening, the thumb folding down along the fingers, the forearm low."+DOWN)
j('E3-down3', EMP, "CHANGE ONLY the boy's raised RIGHT forearm and fist (at picture left): it is down: his right hand rests on the table edge at 30 percent across and 62 percent down, just above and right of the plate, relaxed, fingers loosely curled, palm down, the thumb beside the index finger; the forearm lies along the table edge, coming out of the shawl."+DOWN)
json.dump({'jobs':[dict(aspect='9:16',**x) for x in jobs]},open(W+'jobs-6.json','w'),indent=1)
