"""check_picture_r5.py : film-r5.mp4 against film-r4.mp4 (12 frames later from the rest on) and against the three new clips. Four parts at once. From the reel folder."""
import subprocess,re
from concurrent.futures import ThreadPoolExecutor as T
N="video/film/film-r5.mp4"; O="video/film/film-r4.mp4"; P=[(O,0,0,182),("video/s1r8/S1-00-rest.mp4",0,182,34),(O,204,216,1709),("video/s4r6/S4-r6.mp4",0,1925,696),("video/s5r5/S5-r5.mp4",0,2621,612),(O,3221,3233,1020)]
def go(p):
    f,a,t,n=p; c=lambda i,s:f"[{i}:v]trim=start_frame={s}:end_frame={s+n},setpts=N/30/TB,setsar=1,format=yuv420p"
    r=subprocess.run(["ffmpeg","-nostdin","-threads","2","-i",f,"-threads","2","-i",N,"-filter_complex",c(0,a)+"[a];"+c(1,t)+"[b];[a][b]psnr=stats_file=-","-an","-f","null","-"],capture_output=True,text=True)
    v=[99. if x=="inf" else float(x) for x in re.findall(r"psnr_avg:(\S+)",r.stdout)]; return f"{f} from {a} at {t}: {len(v)} of {n} frames, worst {min(v):.1f} dB at {t+v.index(min(v))}"
with T(3) as e: print("\n".join(e.map(go,P))); print("frames in all",sum(p[3] for p in P))
