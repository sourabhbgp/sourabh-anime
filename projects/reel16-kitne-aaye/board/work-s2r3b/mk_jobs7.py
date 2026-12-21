import json
exec(open('projects/reel16-kitne-aaye/board/work-s2r3b/mk_jobs1.py').read().split('jobs=[]')[0])
ONLY=" Everything not named stays exactly as in image 1, pixel for pixel where possible. "+NEVER
j5={j['id']:j for j in json.load(open(W+'jobs-5.json'))['jobs']}
th=j5['E2-thumb']; th['prompt']=th['prompt'].replace('the fist beside his head at picture left at 50 percent across and 40 percent down, the knuckles toward picture left','the fist beside his chin at picture left, in front of his collar, at 55 percent across and 42 percent down, the thumb tip up beside his cheek, the knuckles toward picture left')
assert '55 percent' in th['prompt']
HANDP=" His right hand lies FLAT, palm down, on the table, fingers straight and together pointing toward us, and only the TIPS of his four fingers touch the OUTSIDE of the plate's far rim (the top edge of the steel plate, where it now lies), pushing it toward us; no finger over the rim or in the plate; the thumb on the table beside the index finger; a thumb and four fingers. The forearm comes straight from his right shoulder out of the shawl along the table. His shoulder, head, shawl and body do not move. The plate, the food, the book and the table do not change at all."
jobs=[th]
jobs.append(dict(id='P-slide-mid',aspect='9:16',refs=[W+'P-plate-mid.png'],out=W+'P-slide-mid.png',prompt=EDIT+" The plate has just slid a little toward us. CHANGE ONLY the boy's RIGHT hand and forearm: they follow the plate, reaching a little further."+HANDP+" His eyes stay on the book."+ONLY))
jobs.append(dict(id='P-slide-end',aspect='9:16',refs=[W+'P-plate-end.png'],out=W+'P-slide-end.png',prompt=EDIT+" The plate has slid a hand's width toward us. CHANGE ONLY two things. 1) The boy's RIGHT hand and forearm: they have followed the plate and stop, the arm reaching further than before."+HANDP+" 2) His eyes: now looking down at the food on the plate (to picture left and down), lids lowered, iris visible, brows level, mouth closed; his head does not move."+ONLY))
json.dump({'jobs':jobs},open(W+'jobs-7.json','w'),indent=1)
