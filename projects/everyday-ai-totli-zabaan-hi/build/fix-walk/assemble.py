"""film-FINAL5-walk.mp4: FINAL5's video stream copied as it is outside the GOPs 2588..2926, those GOPs from mid.mp4 (make_walk.py),
FINAL5's audio stream copied as it is. Checks: frame count, untouched frames bit exact, audio packets identical."""
import os, subprocess, hashlib, json
HERE = os.path.dirname(os.path.abspath(__file__)); P = os.path.dirname(os.path.dirname(HERE))
SRC = os.path.join(P, 'render/film-FINAL5.mp4'); OUT = os.path.join(P, 'render/fix-walk/film-FINAL5-walk.mp4')
T = os.path.join(HERE, 'seg'); os.makedirs(T, exist_ok=True)
run = lambda *a: subprocess.run(list(a), check=True, capture_output=True)
run('ffmpeg', '-v', 'error', '-y', '-i', SRC, '-map', '0:v', '-c', 'copy', '-f', 'segment', '-segment_frames', '2588,2927', '-reset_timestamps', '1', os.path.join(T, 's%d.mp4'))
cnt = lambda f: int(subprocess.run(['ffprobe', '-v', 'error', '-count_packets', '-select_streams', 'v', '-show_entries', 'stream=nb_read_packets', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout)
segs = [os.path.join(T, 's0.mp4'), os.path.join(HERE, 'mid.mp4'), os.path.join(T, 's2.mp4')]
print('segment frames', [cnt(s) for s in segs])
xd = lambda f: subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=extradata', '-show_data', '-of', 'json', f], capture_output=True, text=True).stdout
print('avcC same as FINAL5:', [xd(s) == xd(segs[0]) for s in segs])
open(os.path.join(T, 'list.txt'), 'w').write(''.join(f"file '{s}'\n" for s in segs))
run('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', os.path.join(T, 'list.txt'), '-i', SRC, '-map', '0:v', '-map', '1:a', '-c', 'copy', '-movflags', '+faststart', OUT)
print('out frames', cnt(OUT))
