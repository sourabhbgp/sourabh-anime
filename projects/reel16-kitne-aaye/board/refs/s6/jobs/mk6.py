import json
from PIL import Image,ImageFilter
r='board/refs/s6/'
a=Image.open(r+'door-day-t2.png').convert('RGB'); 
p=a.crop((130,1000,200,1120)); m=Image.new('L',p.size,0); m.paste(255,(8,8,62,112)); m=m.filter(ImageFilter.GaussianBlur(4))
a.paste(p,(38,1000),m); a.save(r+'door-day-F.png')
src=open(r+'jobs/mk1.py').read(); exec(src[:src.index("j('photo-t1'")])
j('door-night-t1','9:16',[s6+'door-day-F.png',s6+'src-passage-night.png'],"Edit image 1. It is the same place, the same camera, the same drawing, at NIGHT. Keep every line, the door, its four panels, the frame, the cupboard, the wall, the skirting, the tiles, all shapes and edges EXACTLY where they are, to the pixel; same size, same crop. CHANGE ONLY THE LIGHT AND COLOUR: late night in the passage, the warm dim colours of image 2 (image 2 only for the colour of the night light on this wall, cupboard and tiles). One weak warm light comes from behind us only: the near wall, door and floor at the right are dimly warm, everything falls off softly into brownish darkness to the far left; the cupboard is dim dark olive. The white patch of window light on the door is GONE, the door is evenly dim. The gap under the shut door is BLACK, no light comes from it. The door stays completely plain wood: no handle, no knob, no latch, no bolt, no lock, no keyhole, no hinges, no metal. The top of the cupboard stays bare. No lamp, no person, nothing hangs, no text."+ST)
json.dump({'jobs':J},open(r+'jobs/j6.json','w'),indent=1)
