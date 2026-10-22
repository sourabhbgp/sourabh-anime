"""flicker_scan.py <video> : list 1-2 frame brightness flashes (a panel failed to draw: a blank or black frame). From whystorio."""
import sys, subprocess
out = subprocess.run(["ffmpeg","-v","error","-i",sys.argv[1],"-vf","scale=64:36,signalstats,metadata=print:key=lavfi.signalstats.YAVG:file=-","-f","null","-"],capture_output=True,text=True).stdout.split("\n")
v=[]; t=None
for l in out:
    if "pts_time:" in l: t=float(l.split("pts_time:")[1].split()[0])
    elif "YAVG=" in l and t is not None: v.append((t,float(l.split("=")[1])))
hits=[]
for i in range(1,len(v)-2):
    y0,y1,y2,y3=v[i-1][1],v[i][1],v[i+1][1],v[i+2][1]
    if abs(y1-y0)>25 and (abs(y2-y0)<8 or abs(y3-y0)<8): hits.append((round(v[i][0],3),round(y0),round(y1)))
print(f"{len(v)} frames, {len(hits)} flash frames"); [print(f"  t={h[0]}s  {h[1]}->{h[2]}") for h in hits]
