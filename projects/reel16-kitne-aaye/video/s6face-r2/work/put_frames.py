"""S6-4a stills, round 2, into the same Studio slots by tmp + rename (Studio keeps the old version). No verdicts. An approved slot is never touched. Run from the reel folder: put_frames.py STILLS"""
import json,os,shutil,sys; B='board'; h=B+'/studio/hold.json'; assert not (os.path.exists(h) and json.load(open(h)).get('hold')),'HELD'
for s in ('01','02','03','04','05','06'):
    n=f'S6-4a-{s}'; src=f'{sys.argv[1]}/{n}.png'; json.dump({'by':'r16-face','note':'Round 2: close-up. Approved faces; joined in code (video/s6face-r2)','source':'layers-r2'},open(f'{B}/frames/{n}.json','w')); shutil.copyfile(src,f'{B}/frames/.{n}.tmp.png'); os.replace(f'{B}/frames/.{n}.tmp.png',f'{B}/frames/{n}.png'); print('put',n)
