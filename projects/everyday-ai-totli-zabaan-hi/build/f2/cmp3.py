import sys, subprocess, numpy as np, cv2
sys.path.insert(0,'build/f2'); from rt import roundtrip_bgr_to_rgb
for i in (776, 1150):
    b=subprocess.run(['ffmpeg','-v','error','-i','render/s78n-F.mp4','-vf',f'select=eq(n\\,{i}),scale=in_color_matrix=bt709:in_range=tv:out_range=full,format=rgb24','-frames:v','1','-f','rawvideo','-'],capture_output=True).stdout
    o=np.frombuffer(b,np.uint8).reshape(1920,1080,3).astype(np.float32)
    n=roundtrip_bgr_to_rgb([cv2.imread('build/s78n2/f%04d.png'%i)])[0].astype(np.float32)
    d=n-o; print(i, d.reshape(-1,3).mean(0).round(2), round(10*np.log10(255**2/(d**2).mean()),2))
