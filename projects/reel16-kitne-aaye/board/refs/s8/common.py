import json
B='projects/reel16-kitne-aaye/board/refs/s8/'
ST="Same 2D TV-anime drawing as the references: clean dark ink outline of even weight, flat cel colour, one or two shade tones, simplified detail. Not painterly, not 3D, not photo-real. No text, no logo, no border. "
G="Plain flat light warm-grey studio background. "
HANDS="Every hand has exactly one thumb and four fingers, joined to its own arm. "
SAME="Edit image 1. This is the next drawing of the same locked shot: same camera, same size, same place of everything, same line weight and flat cel colours. Do not move, turn, zoom or redraw anything that is not named. "
HEAD=SAME+"Image 1: an Indian father of about 50 with glasses, thick dark moustache and grey stubble. UNCHANGED at exactly the same place: hair, ear, forehead outline, skull, head angle, glasses frame, neck, clothes, background. CHANGE ONLY his brows, eyes, cheeks, mouth, chin and jaw. "
CLEAN=" Tears are clear and colourless, thin lines and a wet edge. NO red skin, no red nose, no red or pink eye rims, no blush, no saliva, no tongue seen, no sweat drops, no comic marks. No hand in the picture. Not smiling, not laughing, not shouting, not angry."
def dump(f,J): json.dump({'jobs':J},open(f,'w'),indent=1); print(len(J),[j['id'] for j in J])
def head(id,out,txt,refs=('k1-t1.png',)): return dict(id=id,out=B+out,aspect='1:1',refs=[B+r for r in refs],prompt=HEAD+txt+CLEAN)
