import json
B='projects/100k-thank-you/'
P='Image 2 is only a pose guide (a small animation drawing of the same leg); take the angle of the foot, the sandal and the shin from it, nothing else. Edit image 1 in place: same flat pure chroma green (#00FF00) background, same size of leg and foot, same ink lines, colours, golden rim light on the right edge of the shin, leg still leaving by the top edge of the picture. Change ONLY the pose: '
E=' Pure side view: the sole is seen only as its thin pale side edge, never its underside, no toenails. One leg only. No text.'
J=[('air','the foot is in the air just before it lands: toes pulled up about 25 degrees, the heel is the lowest point; the back end of the sandal hangs about 1 percent of the picture width away from the heel. The back end of the sandal is at 20 percent of the picture width and 72 percent of the height; the shin leans back a little more, as in image 2.'),
('heel','the back edge of the sandal has just touched the road: the lowest back corner of the sole stays at exactly the same point as in image 1 (20 percent of the width, 72 percent of the height), the toes are up about 22 degrees; the shin leans back a little more, as in image 2.'),
('t16','the heel is on the road at exactly the same point as in image 1, the toes are still up about 14 degrees, the sandal bends slightly; the shin leans back almost as in image 1.'),
('t8','the heel is on the road at exactly the same point as in image 1, the toes are up only about 7 degrees, the front of the sandal just over the road. The shin is the same as in image 1.')]
json.dump({'jobs':[dict(id='A1-'+n,aspect='9:16',refs=[B+'anim/A1/raw/green.png',B+f'anim/A1/raw/cell-{n}.png'],out=B+f'anim/A1/raw/{n}.png',prompt=P+t+E) for n,t in J]},open('anim/jobs-b3.json','w'),indent=1)
