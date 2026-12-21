import json
exec(open('projects/reel16-kitne-aaye/board/work-s2r3b/mk_jobs1.py').read().split('jobs=[]')[0])
jobs=[dict(id='E3-master-e',refs=[W+'E3-master-d.png'],out=W+'E3-master-e.png',prompt=EDIT+" CHANGE ONLY the steel plate on the table at the left: draw it SMALLER, about one fifth of the picture width (from 12 to 33 percent across), its centre at 23 percent across and 71 percent down, the same FULL untouched food (folded roti, white rice, small bowl of yellow dal, green sabzi, the spoon) at the smaller size; where the bigger plate was, bare dark wooden table with the same lamp glow and grain. The boy, his raised fist, Papa, the book and the room stay exactly as they are. "+NEVER)]
json.dump({'jobs':[dict(aspect='9:16',**j) for j in jobs]},open(W+'jobs-4.json','w'),indent=1)
