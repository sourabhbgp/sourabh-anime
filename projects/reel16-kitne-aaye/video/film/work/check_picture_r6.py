"""check_picture_r6.py : film-r6.mp4 against film-r5.mp4 (all frames), and the repainted ranges against the new clips. From the reel folder."""
import subprocess,re
from concurrent.futures import ThreadPoolExecutor as T
N="video/film/film-r6.mp4"; O="video/film/film-r5.mp4"; A="video/s4r7/S4-r7.mp4"; L="video/s6fix-r6/S6-4b-r6.mp4"; K="video/s6fix-r6/S6-6-r6.mp4"
P=[(O,0,0,2120),(O,2359,2359,42),(O,2441,2441,1500),(A,195,2120,239),(A,476,2401,40),(L,36,3941,42),(K,0,3983,270),(O,2120,2120,239),(O,2401,2401,40),(O,3941,3941,312)]
def go(p):
    f,a,t,n=p; c=lambda i,s:f"[{i}:v]trim=start_frame={s}:end_frame={s+n},setpts=N/30/TB,setsar=1,format=yuv420p"
    r=subprocess.run(["ffmpeg","-nostdin","-threads","2","-i",f,"-threads","2","-i",N,"-filter_complex",c(0,a)+"[a];"+c(1,t)+"[b];[a][b]psnr=stats_file=-","-an","-f","null","-"],capture_output=True,text=True)
    v=[99. if x=="inf" else float(x) for x in re.findall(r"psnr_avg:(\S+)",r.stdout)]; return f"{f} from {a} at {t}: {len(v)} of {n} frames, worst {min(v):.1f} dB at {t+v.index(min(v))}, mean {sum(v)/len(v):.1f}"
with T(3) as e: print("\n".join(e.map(go,P))); print("frames in the seven that must match",sum(p[3] for p in P[:7]))
