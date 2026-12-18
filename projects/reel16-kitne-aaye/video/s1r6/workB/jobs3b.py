from base import *
I,O=Q+'in/',Q+'out/'; J=[]; G5=(140,600,900,1360)
LOCK=" Everything else in image 1 stays exactly as it is, same place, size, lines and colours: the bat, the father and his fist, the faces, the clothes, the room, the framing. Clean dark ink outline, flat cel colours with one shadow tone, exactly like image 1. Each hand has exactly four fingers and one thumb."+END
E="Image 1 is a finished 2D anime film frame: a father stands behind his kneeling son and has the upright cricket bat by the top of its handle; the son's near hand (his LEFT) still holds the lowest part of the blue handle, right above the blade. Image 2 is a small sketch of the finger pose. "
K="Change ONLY the fingers of the son's near hand. The forearm, the wrist, the back of the hand and the place of the hand stay exactly as in image 1. "
for n,c,t in (('op1',8,"His INDEX finger (the top one, next to his thumb) has let go of the handle and stands a little off it, almost straight, pointing up and to the left; the middle, ring and little finger are still closed round the handle."),
              ('op2',9,"His INDEX and MIDDLE finger have let go and stand a little off the handle, almost straight, slightly spread; the ring and little finger are still closed round the handle."),
              ('op3',10,"All four fingers are open and almost straight, slightly spread, pointing to the left, in front of the handle; only the palm still touches the handle. He no longer holds it.")):
    J.append((n,'1:1',[O+'pull131b.png',I+f'c05-{c}.png'],E+K+t+LOCK))
S(N+'in/05-g-slip.png',crop(F('slip'),G5)); S(N+'in/05-g-slip3.png',crop(F('slip3'),G5)); S(N+'in/05-g-p558.png',crop(rd('in/p558.png'),G5))
M="Change ONLY the son's near arm, his LEFT arm, with its mustard sleeve hem: the open hand, back of the hand to us, fingers together pointing left, lies flat on the front of the bat and slides down. Draw the arm and the hand as in image 2. Where the arm was before, paint what is behind it: the blue handle down to the blade (one clean handle), the father's checked shirt and dark trousers. "
for n,r,t in (('sl1','05-g-slip',"The hand lies on the very TOP of the blade, on its sloping shoulders, its upper edge at the line where the blue handle ends."),('sl2','05-g-slip3',"The hand lies on the blade about one hand's width below its top; the round knot in the wood is just covered by it. The elbow is lower and more bent.")):
    J.append((n,'1:1',[O+'pull131b.png',I+r+'.png'],E.replace('Image 2 is a small sketch of the finger pose. ','Image 2 is a drawing of the same place in which the bat stood a little lower. ')+M+t+LOCK))
S(N+'in/04-d68.png',rd(N+'out/d68.png'))
jobs('3',J)
