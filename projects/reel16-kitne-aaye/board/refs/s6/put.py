import sys,os,json,shutil
slot,src,note=sys.argv[1:4]
F='board/frames/'
st=json.load(open('board/studio/status.json'))['frames'].get(slot,{})
assert st.get('status')!='approved',st
json.dump({"by":"r16-arta","note":note,"source":"Codex image_gen"},open(f'{F}{slot}.json','w'))
shutil.copy(src,f'{F}.{slot}.tmp.png'); os.replace(f'{F}.{slot}.tmp.png',f'{F}{slot}.png'); print('ok',slot,st)
