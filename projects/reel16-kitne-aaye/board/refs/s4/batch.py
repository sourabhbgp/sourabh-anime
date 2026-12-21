# usage: batch.py <name> : runs refs/s4/jobs/<name>.json (max 6 in parallel)
import sys,subprocess,os
os.chdir('/Users/sourabh/Desktop/sourabh-anime'); sys.exit(subprocess.call(['python3','projects/reel16-kitne-aaye/video/s1/workA/img.py','--jobs',f'projects/reel16-kitne-aaye/board/refs/s4/jobs/{sys.argv[1]}.json','--max-parallel','6']))
