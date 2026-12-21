import json
exec(open('projects/reel16-kitne-aaye/board/work-s2r3b/mk_jobs1.py').read().split('jobs=[]')[0])
R1=W+'r1/'
ONLY=" Everything not named stays exactly as in image 1, pixel for pixel where possible. "+NEVER
jobs=[]
def j(i, refs, p): jobs.append(dict(id=i, aspect='9:16', refs=refs, out=R1+i+'.png', prompt=p))
POS=" The fist is at 33 percent across and 48 percent down: OUTSIDE his body, to picture LEFT of the shawl, seen against the purple floor tiles, never in front of his chest. Loose curled fingers, the thumb still pointing up but tilting, a thumb and four fingers, complete. "
j('down1b',[R1+'down2.png',R1+'E3-empty.png'],EDIT+" This is the moment just BEFORE image 1 and just AFTER image 2: his RIGHT forearm is still half raised. CHANGE ONLY that hand and forearm: the forearm rises from the same shawl opening as in image 1, short and slanting up."+POS+"The shawl, body, head, face, plate, book and room stay as in image 1."+ONLY)
j('down1c',[R1+'E3-empty.png',R1+'down2.png'],EDIT+" CHANGE ONLY the raised RIGHT arm at picture left: the same fist, same view of the hand as in image 1, has simply sunk straight DOWN by a sixth of the picture height, the elbow now below the table edge and hidden by the table."+POS+"The shawl falls softly behind the forearm. Where the fist was, draw the wall, door frame and floor behind it."+ONLY)
json.dump({'jobs':jobs},open(R1+'jobs-3.json','w'),indent=1)
