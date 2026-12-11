import sys,numpy as np,soundfile as sf,mlx_whisper
from scipy.signal import resample_poly
for p in sys.argv[1:]:
    x=sf.read(f"voice/beats/{p}.wav")[0]
    for pre,post in ((.2,.2),(.5,.5),(1,1)):
        z=resample_poly(np.pad(x,(int(pre*48000),int(post*48000))),1,3).astype(np.float32)
        print(p,pre,mlx_whisper.transcribe(z,language="te",path_or_hf_repo="mlx-community/whisper-large-v3-turbo",temperature=0.0,condition_on_previous_text=False)["text"][:80],flush=True)
