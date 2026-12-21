from jl import *
import re
K=re.search(r'^K="(.*)"$',open(__file__.replace('mk_m6','mk_m2')).read(),re.M).group(1)
job('e2-tip1b','9:16',['work-s4/e2-seated3.png','work-s4/out/S4-2-tip2.png','work-s4/e2-tip1.png'],f"{K} The sofa, window, curtains, the mother with her head, arms, hands, needles, knitting and ball stay exactly as in image 1. Change only the boy: the drawing exactly halfway between image 1 and image 2, in the pose of the boy in image 3: he begins to tip toward his mother and to slide down, head halfway in place, height and tilt, eyes lowered with both irises visible, mouth closed. His hands stay loose between his thighs, his jeans stay as in image 1. {G}")
write('m6')
