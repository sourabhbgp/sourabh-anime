import json
exec(open('projects/reel16-kitne-aaye/board/work-s2r3b/mk_jobs1.py').read().split('jobs=[]')[0])
R1=W+'r1/'; PM=R1+'P-master-a.png'
ONLY=" Everything not named stays exactly as in image 1, pixel for pixel where possible. "+NEVER
jobs=[]
def j(i, refs, p): jobs.append(dict(id=i, aspect='9:16', refs=refs, out=R1+i+'.png', prompt=p))
j('Papa-chin',[R1+'Papa-neutral.png'],"Image 1 is a cut-out of a man on flat pure green 00FF00. Edit it IN PLACE; the green stays completely flat. CHANGE ONLY his head: he lifts his chin a little (head tilted back a few degrees on the same neck, same place, same size), brows raised a little, eyes open looking to picture right and slightly down, mouth closed, warm: a silent 'all good?'. Neck, collar, body, bag, hands, legs and bare feet do not move at all. "+STYLE)
def slide(px_,py_,how): return EDIT+" His right hand has pushed the plate "+how+" toward us. CHANGE ONLY: the steel plate and his right hand have moved TOGETHER, as one, to the lower left: the plate, same size, same full food in the same arrangement, now with its centre at %s percent across and %s percent down; his open right hand still directly behind it, palm down, the tips of the four straight fingers against its far rim, thumb at picture right, the whole hand visible ABOVE the rim, nothing covering it. The bare forearm is longer now, reaching out of the shawl to the hand; the shawl over his upper arm hangs in ONE clean unbroken drape with smooth folds, NO blue cuff. Where the plate was, plain wood with the same grain and light. His head, face, body, left side, the book and the room do not move."%(px_,py_)
j('P-mid',[PM],slide(28,64.5,'a little')+ONLY)
j('P-end',[PM],slide(25,68,"a hand's width")+" His eyes now look DOWN at the food on the plate (to picture lower left), lids lowered, irises visible, gold at picture left, brown at picture right."+ONLY)
j('P-clean',[PM],EDIT+" CHANGE ONLY: remove the steel plate with all its food, and his right hand and forearm. The shawl hangs closed over that arm down to the table edge. Where the plate and hand were: plain bare dark wood with the same grain and lamp light, no mark, no ring."+ONLY)
json.dump({'jobs':jobs},open(R1+'jobs-2.json','w'),indent=1)
