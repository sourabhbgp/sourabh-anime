import json
B='projects/100k-thank-you/'; r='anim/A10x/raw/'
K='Edit image 1, a finished anime drawing of a man seen from behind on flat pure chroma green (#00FF00). Keep EVERYTHING else exactly as it is, pixel for pixel in the same place and size: head, hair, jacket back, hem, left arm, left bag, shorts, both legs, sandals, outlines, colours, light, and the flat green. Do not move, zoom, crop or restyle anything. Change ONLY this: '
N='remove the RIGHT black garbage bag (picture right) completely, with its knot, tied ends and the yellow banana peel; pure flat green (or the plain denim jacket, where the bag covered him) takes its place. His right arm stays exactly as drawn, ending in a closed fist gripping nothing, back of the hand and four knuckles clean. No text.'
P=K+'his RIGHT arm (picture right), and nothing else. There is no right bag and no banana peel. '
Z=' One right arm only, same length and thickness as his left arm, rolled yellow cuff just below the elbow, bare forearm, closed empty fist. Plain denim on the rest of the right half of his back. No text.'
J=[(n+'n',[n+'.png'],K+N) for n in ('sw0','sw05','sw1','sw15','sw2','sw25')]
J+=[('sw12n',['sw1.png'],P+'The whole arm is straight out to the side, exactly level with the shoulder (90 degrees from the body), the fist at shoulder height, far out to the right.'+Z),
('sw17n',['sw15.png'],P+'The upper arm is straight out to the side at shoulder height; the elbow is bent 90 degrees and the forearm points straight UP, the fist at the height of the top of his ear, right above the elbow.'+Z),
('sw22n',['sw2.png'],P+'The elbow is lower than in the drawing: the upper arm slopes down and out from the shoulder about 30 degrees below level, the elbow sharply bent, the forearm slopes up and in, the fist just outside and above the right shoulder, at the height of his chin.'+Z),
('bag',['green.png'],'Edit image 1. Keep ONLY the black garbage bag that hangs on his right shoulder (picture right), with its knot, its two tied ends and the yellow banana peel, exactly where it is, pixel for pixel the same size, shape, shine and colours. Remove everything else: the whole man, his arms, the other bag. All the rest is flat pure chroma green (#00FF00). No text.')]
json.dump({'jobs':[dict(id='A10x-'+n,aspect='9:16',refs=[B+r+x for x in f],out=B+r+n+'.png',prompt=p) for n,f,p in J]},open('anim/jobs-b7.json','w'),indent=1)
