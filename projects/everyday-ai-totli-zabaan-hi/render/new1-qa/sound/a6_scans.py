import json, numpy as np, soundfile as sf, pyloudnorm as pyln
from scipy.signal import butter, sosfilt, lfilter
P='/Users/sourabh/Desktop/sourabh-anime/projects/everyday-ai-totli-zabaan-hi'; Q=f'{P}/render/new1-qa/sound'; SR=48000
rd=lambda p: sf.read(p,dtype='float64',always_2d=True)[0]
W=rd(f'{P}/build/new1/film-NEW1.wav'); M=rd(f'{Q}/mp4audio.wav'); out={}
# alignment mp4 vs wav
n=len(W); seg=slice(int(40*SR),int(42*SR)); best=max(range(-200,200),key=lambda l: np.dot(W[seg,0],M[seg.start+l:seg.stop+l,0])); out['mp4_vs_wav_lag_samples']=best
# digital zeros in master: runs of exact 0 (both channels) > 5 ms
z=(W[:,0]==0)&(W[:,1]==0); runs=[]; i=0
d=np.diff(np.concatenate([[0],z.astype(int),[0]])); st=np.where(d==1)[0]; en=np.where(d==-1)[0]
out['zero_runs_over_5ms']=[(round(a/SR,3),round((b-a)/SR,3)) for a,b in zip(st,en) if b-a>0.005*SR]
# very low runs in decoded mp4: 50 ms RMS under -80 dBFS
h=int(0.05*SR); e=10*np.log10((M[:len(M)//h*h].mean(1).reshape(-1,h)**2).mean(1)+1e-20)
low=np.where(e<-80)[0]; out['mp4_50ms_under_-80']=[round(i*0.05,2) for i in low][:50]
out['mp4_50ms_under_-65']=[round(i*0.05,2) for i in np.where(e<-65)[0]][:80]
# per scene loudness (decoded mp4)
meter=pyln.Meter(SR); sc=[('S1',0,28.4),('S4',28.4,66.8),('S5',66.8,78.0),('S6',78.0,99.47),('S7-8+narr',99.47,149.6)]
b1,a1=[1.53512485958697,-2.69169618940638,1.19839281085285],[1.0,-1.69065929318241,0.73248077421585]
b2,a2=[1.0,-2.0,1.0],[1.0,-1.99004745483398,0.99007225036621]
K=lfilter(b2,a2,lfilter(b1,a1,M,axis=0),axis=0); ce=np.cumsum(np.concatenate([[0],(K**2).sum(1)]))
def st_curve(win):
    w=int(win*SR); hop=int(0.1*SR); idx=np.arange(0,len(M)-w,hop); return idx/SR+win, -0.691+10*np.log10((ce[idx+w]-ce[idx])/w+1e-20)
ts,S3=st_curve(3.0); tm,M4=st_curve(0.4)
rows=[]
for nm,a,b in sc:
    x=M[int(a*SR):int(b*SR)]; k=(ts>=a+3)&(ts<=b); km=(tm>=a+0.4)&(tm<=b)
    rows.append(dict(scene=nm,I=round(meter.integrated_loudness(x),1),S_max=round(float(S3[k].max()),1),S_max_at=round(float(ts[k][np.argmax(S3[k])]),1),M_max=round(float(M4[km].max()),1),
                     S_p10=round(float(np.percentile(S3[k],10)),1),peak_dBFS=round(float(20*np.log10(np.abs(x).max())),2)))
out['scenes']=rows; out['S_over_-10']=[round(float(t),1) for t in ts[S3>-10]]
# true peak 4x on mp4
from scipy.signal import resample_poly
tp=max(np.abs(resample_poly(M[:,c],4,1)).max() for c in range(2)); out['true_peak_4x_dBTP']=round(20*np.log10(tp),2)
# mono fold-down: L+R/2 loudness vs stereo per scene; L-R correlation
for r,(nm,a,b) in zip(rows,sc):
    x=M[int(a*SR):int(b*SR)]; mo=np.repeat(x.mean(1,keepdims=True),2,1)
    r['mono_minus_stereo_LU']=round(meter.integrated_loudness(mo)-meter.integrated_loudness(x),2)
    r['LR_corr']=round(float(np.corrcoef(x[:,0],x[:,1])[0,1]),3)
# phone band (300 Hz to 8 kHz with 12 dB/oct HP at 300): loudness of the band vs full per scene
sos=butter(2,[300,8000],'bandpass',fs=SR,output='sos'); B=sosfilt(sos,M,axis=0)
for r,(nm,a,b) in zip(rows,sc):
    r['phone_band_I']=round(meter.integrated_loudness(B[int(a*SR):int(b*SR)]),1)
# click scan: 2nd difference vs local 99.9 pct in 1 s, plus HF (>6 kHz) 5 ms energy vs local median
x=W.mean(1); d2=np.abs(np.diff(x,2)); hs=butter(4,6000,'highpass',fs=SR,output='sos'); hf=sosfilt(hs,x)
h5=int(0.005*SR); he=10*np.log10((hf[:len(hf)//h5*h5].reshape(-1,h5)**2).mean(1)+1e-20)
sus=[]
for j in range(100,len(he)-100):
    loc=np.median(he[j-100:j+100])
    if he[j]>loc+15 and he[j]>-70: sus.append((round(j*0.005,3),round(he[j],1),round(he[j]-loc,1)))
# merge close suspects
merged=[]
for s in sus:
    if merged and s[0]-merged[-1][0]<0.05:
        if s[2]>merged[-1][2]: merged[-1]=s
    else: merged.append(s)
out['hf_suspects']=merged
seams=[27.6,28.4,31.6,66.4,66.8,69.6,69.9,77.22,77.98,132.767,137.067]
out['seams']=[]
for t in seams:
    j=int(t*SR); w=d2[j-480:j+480].max(); loc=np.percentile(d2[j-SR//2:j+SR//2],99.9); jj=int(t/0.005)
    out['seams'].append(dict(t=t,d2_ratio=round(float(w/loc),2),hf_dB=round(float(he[jj-2:jj+3].max()),1),hf_local_median=round(float(np.median(he[jj-100:jj+100])),1)))
json.dump(out,open(f'{Q}/a6-scans.json','w'),indent=1)
print(json.dumps(out,indent=0)[:6000])
