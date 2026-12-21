import sys,subprocess,os
os.chdir('/Users/sourabh/Desktop/sourabh-anime'); sys.exit(subprocess.call(['python3','projects/reel16-kitne-aaye/video/s1/workA/img.py','--jobs',f'projects/reel16-kitne-aaye/board/work-s4/jobs/{sys.argv[1]}.json','--max-parallel','6']))
