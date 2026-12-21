import json
exec(open('projects/reel16-kitne-aaye/board/work-s2r3b/mk_jobs1.py').read().split('jobs=[]')[0])
R1=W+'r1/'
p=EDIT+" Image 1 is a rough composite with a few broken edges. Keep its layout EXACTLY: the plate, hand, forearm, shawl, head, book and room stay at the same place and size, the hand and plate do not slide at all. CHANGE ONLY the line work of the forearm and hand: one unbroken dark ink outline down BOTH sides of the forearm and round the hand, the forearm coming out from under the shawl's lip, the table's far edge one straight dark line that passes behind the arm, one soft clean shadow on the wood just right of the arm and under the plate, no stray marks on the wood. The hand: a thumb and four fingers, tips on the plate's far rim. Everything else stays pixel for pixel as in image 1. "+NEVER
json.dump({'jobs':[dict(id='P-mid3-'+v,aspect='9:16',refs=[R1+'P-mid-rough.png'],out=R1+'P-mid3-'+v+'.png',prompt=p) for v in 'ab']},open(R1+'jobs-9.json','w'))
