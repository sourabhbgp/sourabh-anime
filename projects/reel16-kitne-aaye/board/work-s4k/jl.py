# job file helper: job(id, aspect, refs relative to board/, prompt)
import json,os
B='projects/reel16-kitne-aaye/board/'; ROOT='/Users/sourabh/Desktop/sourabh-anime/'; J=[]
def job(i,asp,refs,p):
    for r in refs: assert os.path.exists(ROOT+B+r),r
    J.append(dict(id='r16s4k-'+i,out=B+f'work-s4k/{i}.png',aspect=asp,prompt=' '.join(p.split()),refs=[B+r for r in refs]))
def write(n): json.dump({'jobs':J},open(ROOT+B+f'work-s4k/jobs/{n}.json','w'),indent=1); print(n,len(J),'jobs')
STYLE="2D anime film drawing, clean dark ink outlines, flat cel colour with one shade tone, the same line and colour as the reference images."
BOY="The boy is 18: spiky black hair, navy t-shirt with mustard yellow collar and mustard cuffs, dark jeans, grey socks, his picture-left iris golden yellow and his picture-right iris dark brown, tired: heavy lids, soft brown shadow under each eye."
MUM="His mother is about 45: loose dark hair with a few grey strands, long braid lying forward over her right shoulder (picture left), small red bindi, black bead chain, teal green saree with mustard border, plain mustard blouse with short sleeves, one thin gold bangle on each wrist."
KNIT="She knits: two straight steel needles, white knobs up and outward, tips pointing down and inward into her lap; the wide deep maroon front of a sweater hangs from them over her knees and ends at mid shin at most; one small maroon wool ball."
G="Every hand has one thumb and four fingers. Eyes dry, no tears, no red, no blush. Nothing round his neck, no shawl. No text, clock, calendar, paper, pen, plate, cup, phone or table in the picture."
