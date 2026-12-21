from common import *
from PIL import Image
import os; D=os.path.dirname(os.path.abspath(__file__))+"/"
def g(cells,out,s=512):
    w=Image.new('RGB',(3*s,2*s))
    for i,(f,b) in enumerate(cells): w.paste(Image.open(D+f).convert('RGB').crop(b).resize((s,s),3),((i%3)*s,(i//3)*s))
    w.save(D+out)
SHC=(130,200,540,610); LC=(90,120,500,530); KC=(90,60,500,470); AC=(370,350,830,810)
g([('st/shut.png',SHC)]*4+[('st/lift.png',LC),('st/shawl.png',KC)],'2-pf2-guide.png'); g([('st/cover.png',AC)]*6,'2-af-guide.png')
G="Edit image 1, a sheet of SIX equal square cells, three across and two down, no gaps. Every cell keeps exactly its place, size, head, hair, line, colours and background; heads do not move, turn or change size. In each cell change ONLY the facial features named here, everything else pixel for pixel the same. "
if __name__=='__main__': jobs("j9",[
("2-pf2-t1","3:2",[W+"2-pf2-guide.png"],G+"The same loving father six times; in every cell his eyes stay looking DOWN behind the thin glasses exactly as they are. Top left: a warm, pleased, fond closed-mouth smile: both mouth corners clearly lifted under the moustache, cheeks raised. Top middle: mouth a little open under the moustache, speaking softly, still smiling. Top right: mouth more open under the moustache as saying a soft AA, warm. Bottom left: mouth small and rounded as saying OO, warm. Bottom middle: warm, pleased, fond closed-mouth smile, both mouth corners clearly lifted, cheeks raised. Bottom right: the same warm, pleased, fond closed-mouth smile."),
("2-af-t1","3:2",[W+"2-af-guide.png"],G+"The same teenage boy six times, tired, dry eyes, mouth closed exactly as it is. Top left: both irises slide to the LEFT corner of the eyes (picture left), lids lowered as they are, a hidden worried side glance, face still down. Top middle: the same glance a little less far. Top right: both eyelids shut in a blink. Bottom left: both irises look down at the book, exactly as given. Bottom middle: irises slide to picture left and the lids lift a little. Bottom right: exactly as given. In all cells his right eye is golden (picture left), his left eye dark brown (picture right), soft shadow under the eyes."),
])
