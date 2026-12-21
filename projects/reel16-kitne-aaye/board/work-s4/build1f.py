# shot S4-1 faces: eyes stay B1's; mouths of cells 3,4,5; first look away (cell 1 eyes); eased brows (cell 6)
from lib4 import *
B=L('B1'); C=(240,130,320); M=[(178,245,234,278)]; E=[(133,192,250,236)]; Br=[(130,172,252,203)]
f,_=faces(B,'f1-grid',C,{'S4-1-aa':[(2,M)],'S4-1-away':[(0,E)],'S4-1-o':[(3,M)],'S4-1-ee':[(4,M)],'S4-1-eased':[(5,Br)]},(120,165,262,300),[(133,192,250,236),(178,245,234,278)],fe=2)
f['S4-1-away']=bags(f['S4-1-away'],[(408,344,18,14,0),(471,344,14,13,0)])
if __name__=='__main__':
    for k in f: save(f[k],D+'out/'+k+'.png')
    sheet([a[270:470,370:560] for a in [B]+list(f.values())],'f1.png',420)
