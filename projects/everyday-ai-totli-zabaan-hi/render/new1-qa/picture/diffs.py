import subprocess, numpy as np, json
F="/Users/sourabh/Desktop/sourabh-anime/projects/everyday-ai-totli-zabaan-hi/render/film-NEW1.mp4"
w,h=108,192
raw=subprocess.run(["ffmpeg","-v","error","-i",F,"-vf",f"scale={w}:{h}","-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True).stdout
a=np.frombuffer(raw,np.uint8).reshape(-1,h,w,3).astype(np.float32)
np.save("small.npy",a.astype(np.uint8))
d=np.abs(np.diff(a,axis=0)).mean(axis=(1,2,3))
luma=a.mean(axis=(1,2,3))
json.dump({"d":d.tolist(),"luma":luma.tolist()},open("diffs.json","w"))
idx=np.where(d>6)[0]
for i in idx: print(i+1, f"{(i+1)/30:.2f}", round(float(d[i]),1), round(float(luma[i+1]),1))
