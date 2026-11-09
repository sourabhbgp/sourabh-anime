"""film-FINAL5-walk3.mp4: walk2's picture (FINAL5 stream copied outside the GOPs 2588..2926, those GOPs from mid3.mp4 = make_walk3.py:
no settle on 96.817) + audio/film-FINAL5-walk3.wav (FINAL5's wav with the 96.817 step removed) encoded exactly as make_final5.py
encoded FINAL5 (aac 256k). Also the 14 s preview 85..99 s."""
import os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); P = os.path.dirname(os.path.dirname(HERE))
SRC = os.path.join(P, 'render/film-FINAL5.mp4'); OUT = os.path.join(P, 'render/fix-walk/film-FINAL5-walk3.mp4'); WAV = os.path.join(HERE, 'audio/film-FINAL5-walk3.wav')
T = os.path.join(HERE, 'seg3'); os.makedirs(T, exist_ok=True)
run = lambda *a: subprocess.run(list(a), check=True, capture_output=True)
run('ffmpeg', '-v', 'error', '-y', '-i', SRC, '-map', '0:v', '-c', 'copy', '-f', 'segment', '-segment_frames', '2588,2927', '-reset_timestamps', '1', os.path.join(T, 's%d.mp4'))
cnt = lambda f: int(subprocess.run(['ffprobe', '-v', 'error', '-count_packets', '-select_streams', 'v', '-show_entries', 'stream=nb_read_packets', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout)
segs = [os.path.join(T, 's0.mp4'), os.path.join(HERE, 'mid3.mp4'), os.path.join(T, 's2.mp4')]
print('segment frames', [cnt(s) for s in segs])
open(os.path.join(T, 'list.txt'), 'w').write(''.join(f"file '{s}'\n" for s in segs))
run('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', os.path.join(T, 'list.txt'), '-i', WAV, '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
    '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', OUT)
dur = lambda f, s: subprocess.run(['ffprobe', '-v', 'error', '-select_streams', s, '-show_entries', 'stream=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout.strip()
print('frames', cnt(OUT), '| v', dur(OUT, 'v'), 'a', dur(OUT, 'a'), '| FINAL5 v', dur(SRC, 'v'), 'a', dur(SRC, 'a'))
PV = os.path.join(P, 'render/fix-walk/WALK3-preview-85-99s.mp4')
run('ffmpeg', '-v', 'error', '-y', '-i', OUT, '-ss', '85', '-t', '14', '-c:v', 'libx264', '-crf', '14', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', PV)
print('preview frames', cnt(PV))
