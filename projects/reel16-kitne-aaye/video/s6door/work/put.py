"""put.py SLOT NOTE : work/fix/SLOT.png -> board/frames (tmp + rename), never over an approved frame, not while held."""
import json,os,shutil,sys
from PIL import Image
n,note=sys.argv[1:3]; B='board/'; assert Image.open(f'video/s6door/work/fix/{n}.png').size==(1882,3344)
h=B+'studio/hold.json'; assert not (os.path.exists(h) and json.load(open(h)).get('hold')),'HELD'
assert json.load(open(B+'studio/status.json'))['frames'][n]['status']!='approved'
json.dump({'by':'s6-door','note':note,'source':'code fix of round 1, video/s6door/work'},open(f'{B}frames/{n}.json','w')); t=f'{B}frames/.{n}.tmp.png'; shutil.copyfile(f'video/s6door/work/fix/{n}.png',t); os.replace(t,f'{B}frames/{n}.png'); print('put',n)
