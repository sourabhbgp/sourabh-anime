import sys; sys.path.insert(0,"voice")
from check import *
out=open("voice/heard.txt","w"); out.write("Pick (take i), what Whisper heard per line wav\n")
for f in sorted(Path("media/voice/lines").glob("*.wav")):
    y=load(f); p=f0(y); r=lambda z:20*np.log10(np.sqrt(np.mean(z**2))+1e-9)
    h=mlx_whisper.transcribe(np.concatenate([np.zeros(4000,np.float32),y,np.zeros(8000,np.float32)]),language="hi",path_or_hf_repo="mlx-community/whisper-large-v3-turbo")["text"]
    out.write(f"{f.name}: {h}\n"); I,P=lufs(f)
    print(f.name,f"{len(y)/16000:.2f}s",I,P,f"f0 {np.median(p):.0f} edges(30ms) {r(y[:480]):.0f}/{r(y[-480:]):.0f} |",rom(h))
