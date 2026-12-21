# usage: run.py <id> <aspect> <ref,ref,...> < prompt.   One image at a time; output refs/s4/<id>.png (refs: relative to board/)
import sys,json,subprocess
B='projects/reel16-kitne-aaye/board/'; i,a,r=sys.argv[1:4]
j={"jobs":[{"id":"r16s4-"+i,"out":B+f"refs/s4/{i}.png","aspect":a,"prompt":" ".join(sys.stdin.read().split()),"refs":[B+x for x in r.split(',') if x]}]}
p=B+f'refs/s4/jobs/{i}.json'; json.dump(j,open(p,'w'),indent=1)
sys.exit(subprocess.call(['python3','projects/reel16-kitne-aaye/video/s1/workA/img.py','--jobs',p,'--max-parallel','1']))
