"""check_sound_r5.py FILE : loudness, quiet windows, clicks, sound against the scenes' own files. From the reel folder with sound/s6/run.sh"""
import sys,subprocess,numpy as np,soundfile as sf,pyloudnorm as pl
SR=48000; f=sys.argv[1]; z=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-vn","-ac","2","-ar","48000","-f","f64le","-"],capture_output=True).stdout,"<f8").reshape(-1,2)
lv=lambda x:20*np.log10(np.sqrt(np.mean(x**2))+1e-9); print(f,"%.3f s, %.2f LUFS"%(len(z)/SR,pl.Meter(SR).integrated_loudness(z)))
M=pl.Meter(SR); s=[(M.integrated_loudness(z[k*SR//2:k*SR//2+3*SR]),k/2) for k in range(0,int(len(z)/SR*2)-6)]; print("loudest 3 s windows",[(round(a,1),b) for a,b in sorted(s)[::-1][:6]])
w=4800; q=np.array([lv(z[k:k+w]) for k in range(0,len(z)-w,w)]); 
for t in (-52,-70):
    g=[]
    for i in np.where(q<t)[0]:
        if g and i-g[-1][1]<=2: g[-1][1]=i
        else: g.append([i,i])
    print("under",t,"dB:",[(round(a/10,1),round(b/10+.1,1),round(q[a:b+1].min())) for a,b in g])
print("offset and match against each scene's own file")
for n,a,t0,o,d in (("hook","sound/hook-push/hook-push-r7.wav",0,0,5.1),("s1","video/film/film-r2.wav",10.4,9.3,6),("s1-s2","video/film/film-r2.wav",31.7,30.6,6),("s2 end","video/film/film-r2.wav",44.4,43.3,5),("s3","sound/s3-r3/s3-r3.wav",1499/30,0,6),("s3 end","sound/s3-r3/s3-r3.wav",1499/30+8,8,6),("s4","sound/s4-r8/s4-r8.wav",1925/30,0,6),("s4 end","sound/s4-r8/s4-r8.wav",1925/30+14,14,9),("s5","sound/s5-r4/s5-r4.wav",2621/30,0,6),("s5 end","sound/s5-r4/s5-r4.wav",2621/30+13,13,7),("s6 bed","sound/s6-r7/s6-r7.wav",3233/30,0,9),("s6 door","sound/s6-r7/s6-r7.wav",3233/30+11,11,5),("s6 ball","sound/s6-r7/s6-r7.wav",3233/30+19.9,19.9,2),("s6 knees","sound/s6-r7/s6-r7.wav",3233/30+28,28,5.5)):
    b=sf.read(a,always_2d=True)[0][round(o*SR):round((o+d)*SR)].mean(1); i=round(t0*SR); m=2400; x=z[max(0,i-m):i+len(b)+m].mean(1); lead=i-max(0,i-m)
    n2=1<<int(np.ceil(np.log2(len(x)+len(b)))); c=np.fft.irfft(np.fft.rfft(x,n2)*np.conj(np.fft.rfft(b,n2)),n2)[:lead+m+1]; k=int(np.argmax(c)); y=x[k:k+len(b)]; y=np.pad(y,(0,len(b)-len(y))); print("  %-9s offset %+d samples, match %.5f"%(n,k-lead,y@b/np.sqrt((y@y)*(b@b))))
