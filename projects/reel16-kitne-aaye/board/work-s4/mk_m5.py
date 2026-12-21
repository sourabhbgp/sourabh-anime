from jl import *
import re
K=re.search(r'^K="(.*)"$',open(__file__.replace('mk_m5','mk_m2')).read(),re.M).group(1)
job('e2-seated3','9:16',['work-s4/out/S4-2-tip2.png','work-s4/e2-seated2.png'],f"{K} The sofa with its seams, the window, the curtains, the mother's body, arms, hands, needles, knitting and the ball stay exactly where they are in image 1. Change only two things. First the boy: he sits upright as in image 2, at the height he has in image 2: his eyes level with his mother's eyes, 32 percent across and 38 percent down, his hair 33 percent of the picture width, face bent a little, eyes lowered to his hands, both irises visible, mouth closed; between his arm and her sleeve a hand's width of mustard sofa back; his hands and jeans stay as in image 1. Second his mother's head, at the same place and size: turned to him as in image 2, looking at him, a warm small smile. {G}")
write('m5')
