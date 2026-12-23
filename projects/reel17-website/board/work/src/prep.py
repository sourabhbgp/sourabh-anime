from PIL import Image,ImageDraw,ImageFilter
import json
B='projects/reel17-website/board/'; W=B+'work/src/'; c='brand/characters/lead/'
sh=Image.open(B+'frames/S0-lead-desk.png').convert('RGB'); room=Image.open(B+'frames/S0-room.png').convert('RGB')
G=(0,190,60)
def cut(x0,x1):
    q=sh.crop((x0,60,x1,730)); w,h=q.size; m=q.copy()
    for p in [(0,0),(w-1,0),(0,h//3),(w-1,h//3),(0,h//2),(w-1,h//2)]: ImageDraw.floodfill(m,p,(255,0,255),thresh=26)
    a=Image.new('L',q.size); a.putdata([0 if v==(255,0,255) else 255 for v in m.getdata()])
    return q,a.filter(ImageFilter.MinFilter(3))
# native 941x1672 placement of the settle numbers (1080 scale: face 350, centre x 757, eyes y 730)
k=941/1080; S=350/144*k
def place(x0,x1,hx,bg):
    q,a=cut(x0,x1); z=(round(q.width*S),round(q.height*S)); r=bg.copy()
    r.paste(q.resize(z,3),(round(757*k-(hx-x0)*S),round(730*k-165*S)),a.resize(z,3)); return r
flat=Image.new('RGB',(941,1672),G)
place(826,1250,1040,flat).save(W+'g-front.png'); place(5,407,210,flat).save(W+'g-back.png'); place(5,407,210,room).save(W+'g-back-room.png')
# monitor crop: plate (1080) x 0..500, y 334..1223  ->  native
x0,y0,w=0,334,500; h=w*16/9
room.crop((round(x0*k),round(y0*k),round((x0+w)*k),round((y0+h)*k))).resize((941,1672),3).save(W+'g-monitor.png')
STY="Clean dark ink outlines, flat cel colour with one or two shade tones. No text, no logos, no labels. "
GRN="The background is ONE perfectly flat solid green, exactly like the green of image 1, with no shadow, no gradient and no green light on him. No room. "
ID="Image 2 is HIS FACE, copy it exactly, never restyle it: messy spiky jet black hair with one strand between the eyes, warm brown skin, his right eye GOLD (on the left side of the picture), his left eye dark BROWN (on the right side of the picture). Image 3 is the approved character sheet: same man, same clothes, same black swivel chair, same light. "
J=[
{"id":"plate","aspect":"9:16","refs":[B+"frames/S0-room.png"],"out":W+"plate-raw.png","prompt":
"Edit image 1 in place. ONE change only: REMOVE the black swivel chair completely, its back, seat, armrest, lever and post. Where it was, show what is behind it: the front edge of the same wooden desk running on unbroken across the whole picture width, the desk top with the pen tablet, its pen and the storyboard sheets lying complete, and under the desk the same dark blue wall in shadow, the wooden desk legs at the left and right, two thin black cables hanging, and at the very bottom a dark skirting. Everything else stays exactly where and as it is: camera, framing, monitors, lamp, window, rain, curtain, plant, shelf, keyboard, mug, light, colours, line weight. No chair, no people. "+STY},
{"id":"mon","aspect":"9:16","refs":[W+"g-monitor.png",B+"frames/S0-room.png"],"out":W+"mon-raw.png","prompt":
"Image 1 is a blurred enlarged crop of an anime film background; image 2 is the whole picture it comes from. Redraw image 1 SHARP, in exactly the same framing: every object at exactly the same place and size, same colours, same light, only with crisp clean ink lines and fine detail as if drawn at this size. The big black desktop monitor stays straight on, its edges truly horizontal and vertical, its corners exactly where they are now; its screen is one flat blank very dark blue-black, no picture, no reflection. Sticky notes blank, book spines and keys without letters. No people. "+STY},
{"id":"front","aspect":"9:16","refs":[W+"g-front.png",c+"master-face.png",B+"frames/S0-lead-desk.png"],"out":W+"front-raw.png","prompt":
"Image 1 is a blurred enlarged picture of a young man of about 20 sitting in his chair, facing us, on flat green. Redraw it SHARP in exactly the same framing: his head, eyes, shoulders and chair at exactly the same place and size, crisp clean ink lines. "+ID+
"Both his hands now rest side by side high on his thighs, fully inside the picture, clear of the bottom edge: each hand four fingers and a thumb, a gap between the hands. Both thighs in the loose black shorts are seen at the bottom edge, one at the left, one at the right. Upright easy sitting, soft closed-mouth smile, eyes on us. Warm lamp light from the left on hair edge, cheek and shoulder, soft blue edge light on the right. "+GRN+STY},
{"id":"back","aspect":"9:16","refs":[W+"g-back.png",W+"g-back-room.png",B+"frames/S0-lead-desk.png"],"out":W+"back-raw.png","prompt":
"Image 1 is a blurred enlarged picture of a young man of about 20 seen straight from behind, sitting in his black swivel chair, on flat green. Image 2 shows the same placement in his room, only to show where the desk and keyboard are. Image 3 is the approved character sheet, first figure. Redraw image 1 SHARP: his head, neck, shoulders and the chair back at exactly the same place and size, crisp clean ink lines, no face seen. ONE change, the arms: he is working at the keyboard that lies at the left in image 2. His LEFT arm, which is on the LEFT side of the picture, comes from his left shoulder, the elbow bent near the armrest, the bare forearm reaching forward and up in the picture, away from us, to the desk; his left hand, seen from behind and above, palm down, relaxed, back of the hand to us, the thumb on its RIGHT side, hovers with the fingertips at 31 percent of the picture width and 57 percent of the picture height. The hand is a little smaller than it would be close to us. His RIGHT arm, on the right side of the picture, rests on the right armrest, the elbow and forearm seen. Nothing of him is further left than 24 percent of the width; nothing of his arm or hand is higher than 54 percent of the height. Warm lamp light from the left on hair edge, neck, arm and shoulder, soft blue edge light on the right. "+GRN+"No desk, no keyboard. "+STY}]
json.dump({"jobs":J},open(W+'jobs-1.json','w'),indent=1)
