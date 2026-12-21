import json
exec(open('projects/reel16-kitne-aaye/board/work-s2r3b/mk_jobs1.py').read().split('jobs=[]')[0])
R1=W+'r1/'
P_=EDIT+" CHANGE ONLY his two EYES, nothing else at all: he now looks DOWN at the food on the plate, to picture lower left: both irises moved to the lower left of the eyes, upper lids lowered a little over them, both irises still visible, the picture-left iris GOLD, the picture-right iris BROWN. No tears, no shadow under the eyes. The head does not move, turn or tilt: hair, brows, nose, mouth, ears, jaw and shawl stay exactly where they are, pixel for pixel, and so do the hand, plate, book and room. "+NEVER
json.dump({'jobs':[dict(id='P-eyes-'+v,aspect='9:16',refs=[R1+'P-end-noeyes.png'],out=R1+'P-eyes-'+v+'.png',prompt=P_) for v in 'ab']},open(R1+'jobs-7.json','w'))
