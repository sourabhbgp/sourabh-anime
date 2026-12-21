"""S6-4a stills into Studio by tmp + rename. No verdicts. Run from the reel folder."""
import json,os,shutil; B='board'; h=B+'/studio/hold.json'; assert not (os.path.exists(h) and json.load(open(h)).get('hold')),'HELD'
for s in ('01','02','03','04','05','06'):
    n=f'S6-4a-{s}'; assert not os.path.exists(f'{B}/frames/{n}.png'),n; json.dump({'by':'r16-face','note':'Approved faces, untouched; body Codex image_gen; joined in code (video/s6face)','source':'layers'},open(f'{B}/frames/{n}.json','w')); shutil.copyfile(f'video/s6face/work/still/{n}.png',f'{B}/frames/.{n}.tmp.png'); os.replace(f'{B}/frames/.{n}.tmp.png',f'{B}/frames/{n}.png'); print('put',n)
