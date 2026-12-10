import subprocess,numpy as np,sys
def load(f):
    b=subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","2","-ar","48000","-f","f32le","-"],capture_output=True).stdout
    return np.frombuffer(b,np.float32).reshape(-1,2)
r=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
for f in ["mix-A.wav","mix-B.wav","stem-no-music.wav"]:
    x=load(f); e=lambda a,b:round(float(r(x[int(a*48000):int(b*48000)])),1)
    print(f,"len",len(x)/48000,"| 6.30-6.38",e(6.3,6.38),"6.41-6.52",e(6.41,6.52),"rustle",e(6.54,7.0),"| 20.63-20.89",e(20.63,20.89),"| 20.9-21.2",e(20.9,21.2),"end",e(24.9,25),e(24.98,25))
    o=subprocess.run(["ffmpeg","-hide_banner","-nostats","-i",f,"-af","ebur128=peak=true","-f","null","-"],capture_output=True,text=True).stderr
    import re
    st=[(float(a),float(b)) for a,b in re.findall(r"t:\s*([\d.]+).*?S:\s*(-?[\d.]+)",o)]
    print("  I/TP",re.findall(r"I:\s+(-[\d.]+) LUFS\n",o)[-1:],re.findall(r"Peak:\s+(-?[\d.]+)",o),"max short-term",max(b for a,b in st if a>3))
w=lambda n,a,b:round(float(r(load("/tmp/st_"+n+".wav")[int(a*48000):int(b*48000)])),1)
for l,a,b in [("hero1",2.9,3.65),("hero2",4.2,5.4),("Ohero",7.1,8.2),("jaldi",8.5,9.4),("kachre",9.5,11.3),("thank",12.9,15.1),("aise",15.6,17.8),("thankyou?",18.2,19.2),("phenk",19.8,20.5)]:
    print(l,"voice",w("voice",a,b),"fx",w("fx",a,b),"pad",w("pad",a,b),"A",w("A",a,b),"B",w("B",a,b))
print("music open",w("A",.5,2.8),w("B",.5,2.8),"peak",w("A",5.7,6.38),w("B",5.7,6.38),"slam",w("A",20.9,24.6),w("B",20.9,24.6),"pad solo",w("pad",15.2,15.5))
m=load("/tmp/st_A.wav"); 
