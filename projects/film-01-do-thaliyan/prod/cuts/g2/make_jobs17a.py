import json
P='projects/film-01-do-thaliyan/'
LA=P+'prod/look/LOOK-A-face.png'; AM=P+'prod/look/AMMA-colour-sheet.png'; G=P+'prod/cuts/g2/plates/'; C=P+'prod/cuts/'
j=json.load(open('prod/cuts/g2/jobs1.json'))['jobs']; k=[x for x in j if x['id']=='K17'][0]
k=dict(k); k['id']='K17b'; k['out']=C+'S1-17/K17b.png'; k['refs']=[G+'gen-W.png',LA,AM,C+'S1-17/gif/G01.png']
k['prompt']=k['prompt'].replace("POSE (as in the greyscale storyboard panel, image 4: use image 4 ONLY for her pose and place, not its framing, style or background)","POSE, PLACE AND SIZE exactly as the small rough figure pasted into image 4 (image 4 is a low-quality layout guide in the same framing as image 1: put her in exactly the same place on the mat, at exactly the same size, in the same pose; do NOT copy its blurry drawing quality, redraw her clean and sharp from the model sheet)").replace("Seated, the top of her head reaches about two fifths of the height of the doorway beside her; she","She")
json.dump({"jobs":[k]},open('prod/cuts/g2/jobs17a.json','w'),indent=1)
