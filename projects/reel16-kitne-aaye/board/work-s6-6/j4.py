import json,cv2,numpy as np
W='projects/reel16-kitne-aaye/board/'
m=cv2.imread('board/work-s6-6/poses-1.png'); g=np.full((941,1672,3),(232,227,228),np.uint8)
X=[2,336,670,1004,1338]; w=330
for col,src in ((0,1),(2,2),(4,3)): g[:,X[col]:X[col]+w]=m[:,X[src]:X[src]+w]
for i in range(1,5): cv2.line(g,(334*i,0),(334*i,941),(200,196,197),2)
cv2.line(g,(0,872),(1672,872),(210,206,207),1); cv2.imwrite('board/work-s6-6/guide-inb.png',g)
p="""Image 1 is an animator's sheet: five equal columns on a plain light grey page with one thin common floor line at 93 percent down. Columns 1, 3 and 5 hold finished drawings of the same man as his knees give way and he sinks straight down onto his knees. KEEP columns 1, 3 and 5 exactly as they are. DRAW ONLY the two missing IN-BETWEENS: column 2 is exactly half way between columns 1 and 3; column 4 is exactly half way between columns 3 and 5. Image 2 is the full sheet for the drawing.
Column 2: the top of his hair at 15.5 percent down (between 11 and 20). Knees bent halfway between the two poses, pushed forward toward us, the heels just leaving the floor, weight on the toes, feet in the same place, the kurta hem and lap folds halfway.
Column 4: the top of his hair at 24 percent down (between 20 and 28.5). The knees are low, a hand's height above the floor and further forward, shins almost flat behind them, feet up on the toes behind, heels high, hips low, the kurta covering the thighs, the hem close to the floor.
Same man, same fixed camera, same scale: head, shoulders, arms and hands exactly as big as in the neighbour columns; back upright, head level, turned to the same point beyond picture right with the same frozen face; both arms hang straight down, limp, open empty hands with five fingers; two arms, two legs, believable weight. Same position in the column as the neighbours. No shadow, no ball, no text, no numbers, no arrows. Style: identical to the sheet: 2D TV anime, clean dark ink outlines, flat cel colour with one shade tone."""
json.dump({"defaults":{"aspect":"16:9","refs":[W+'work-s6-6/guide-inb.png',W+'work-s6-6/poses-1.png']},"jobs":[{"id":"inb-1","prompt":p,"out":W+'work-s6-6/inb-1.png'}]},open('board/work-s6-6/j4.json','w'),indent=1)
