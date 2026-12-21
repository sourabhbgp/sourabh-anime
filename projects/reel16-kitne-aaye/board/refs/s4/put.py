# usage: put.py <slot> "<note>" : refs/s4/<slot>.png -> frames/<slot>.png (note first, tmp + rename); refuses an approved frame
import sys,json,os,shutil
os.chdir('/Users/sourabh/Desktop/sourabh-anime/projects/reel16-kitne-aaye/board'); i,n=sys.argv[1:3]; assert i.startswith('S4-')
st=json.load(open('studio/status.json'))['frames'].get(i,{}); assert st.get('status')!='approved',st
json.dump({'by':'refs-s4','note':n,'source':'Codex image_gen'},open(f'frames/{i}.json','w'))
shutil.copy(f'refs/s4/{i}.png',f'frames/.{i}.tmp.png'); os.replace(f'frames/.{i}.tmp.png',f'frames/{i}.png'); print('put',i)
