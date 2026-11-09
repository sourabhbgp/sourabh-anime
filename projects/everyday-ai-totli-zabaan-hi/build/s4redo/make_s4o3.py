"""O3 (2026-11-09): O2 (make_s4old.py, unchanged) with T1's end cut only: J2 film 89.63 to 91.23 (Scene 4 u 47.53 to 49.13, the dark still
end wide) removed. S15 rises from the dip and holds about 0.45 s, then the last 0.40 s of O2 (room-to-hall cross, the dip into Scene 5).
The S15 push is re-keyed on the new clock so the cut does not jump. Join: render/s1s2-polish-P8.mp4 + O3, audio-s4-old/joined-S1S2S4-J3.wav.
Out: render/s4-old-polish-O3.mp4 (audio = the J3 wav from 42.1 s), render/s1s2s4-old-J3.mp4.
Run: /Users/sourabh/Desktop/sourabh-anime/.venv-parler/bin/python build/s4redo/make_s4o3.py"""
import os, subprocess, sys, time
import numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
_a = sys.argv; sys.argv = [sys.argv[0]]
import make_s4old as M
sys.argv = _a
P = M.P; FPS = 30; CUT = (47.53, 49.13); L = CUT[1] - CUT[0]
S15K = [(47.08, *M.anc(1.00, 0.25, 0.50)), (49.93 - L, *M.anc(1.035, 0.25, 0.50))]
M.SH[-1] = (47.08, 99, lambda u, te: M.render('W15-end', [], M.cam(S15K, u - (L if u >= CUT[1] else 0))), 'S15 end (re-keyed on the O3 clock)')
def frame(n):
    v = n / FPS; u = v + (L if v >= CUT[0] else 0)
    for u0, u1, fn, nm in M.SH:
        if u0 - 1e-6 <= u < u1 - 1e-6: img = fn(u, M.te_of(u)); break
    return img * (1 - M.E.dip_value(sorted(M.DIPS), u))
def main():
    wav = f'{P}/audio-s4-old/joined-S1S2S4-J3.wav'; p8 = f'{P}/render/s1s2-polish-P8.mp4'
    for _ in range(180):
        if os.path.exists(wav) and os.path.exists(p8) and subprocess.run(['ffprobe', '-v', 'error', p8], capture_output=True).returncode == 0: break
        time.sleep(5)
    N = round(sf.info(wav).duration * FPS) - 1263
    vid = f'{HERE}/O3-video.mp4'
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-pix_fmt', 'yuv420p', vid], stdin=subprocess.PIPE)
    for n in range(N):
        ff.stdin.write(np.clip(frame(n) + .5, 0, 255).astype(np.uint8).tobytes())
        if n % 150 == 0: print(n, flush=True)
    ff.stdin.close(); ff.wait()
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', vid, '-ss', '42.1', '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k',
                    '-movflags', '+faststart', f'{P}/render/s4-old-polish-O3.mp4'], check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', p8, '-i', vid, '-i', wav, '-filter_complex', '[0:v][1:v]concat=n=2:v=1:a=0[v]', '-map', '[v]', '-map', '2:a',
                    '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart',
                    f'{P}/render/s1s2s4-old-J3.mp4'], check=True)
    print('O3 frames', N)
if __name__ == '__main__':
    main()
