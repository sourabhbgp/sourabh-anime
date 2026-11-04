"""Technical QA of render/s1-test-<A|B>.mp4 (reel-qa section 1 plus cut strips and a 2 fps sheet).
Run from the repo root: lab/draw-test/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/qa_s1test.py A|B
Writes build/qa-s1test-<V>/: qa.json, sheet-*.jpg (2 fps), cut-<t>.jpg (6 frames before to 12 after every cut)."""
import json, os, re, subprocess, sys
V = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__)); PRJ = os.path.dirname(HERE); ROOT = os.path.dirname(os.path.dirname(PRJ))
MP4 = os.path.join(PRJ, 'render', f's1-test-{V}.mp4'); OUT = os.path.join(HERE, f'qa-s1test-{V}'); import shutil
SHOTS = [os.path.join(HERE, f's1-test-{V}-shots.json')]; T_OFF = 0.0
if V == 's1-s3-C':       # the joined Scenes 1 to 3: Scene 1 C2 shots + Scenes 2 and 3 C shots (both in joined seconds)
    MP4 = os.path.join(PRJ, 'render', 's1-s3-C.mp4'); OUT = os.path.join(HERE, 'qa-s1-s3-C')
    SHOTS = [os.path.join(HERE, 's1-test-C2-shots.json'), os.path.join(HERE, 's2-s3-C-shots.json')]
J_SHIFT = {'s1-s3-C3': 0.45, 's1-s3-C4': 2.85}   # Scenes 2 and 3 start this much later than with C2
if V in J_SHIFT:         # the joined Scenes 1 to 3 with Scene 1 C3 / C4
    MP4 = os.path.join(PRJ, 'render', f'{V}.mp4'); OUT = os.path.join(HERE, f'qa-{V}')
    SHOTS = [os.path.join(HERE, f's1-test-{V[-2:]}-shots.json'), os.path.join(HERE, 's2-s3-C-shots.json')]; T_OFF = 0.0
if V.startswith('s1-s2-C'):   # Scenes 1 and 2 (Scene 3 parked): s1-s2-C5, s1-s2-C6, s1-s2-C6-M1 ...
    MP4 = os.path.join(PRJ, 'render', f'{V}.mp4'); OUT = os.path.join(HERE, f'qa-{V}')
    SHOTS = [os.path.join(HERE, f's1-test-{V[6:8]}-shots.json'), os.path.join(HERE, f's2-{V[6:8]}-shots.json' if V[6:8] == 'C6' else 's2-C5-shots.json')]; T_OFF = 0.0
if V == 's2-s3-C':       # Scenes 2 and 3 alone: its file starts at 34.85 of the joined mix
    MP4 = os.path.join(PRJ, 'render', 's2-s3-C.mp4'); OUT = os.path.join(HERE, 'qa-s2-s3-C')
    SHOTS = [os.path.join(HERE, 's2-s3-C-shots.json')]; T_OFF = 34.85
shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT)
shots = [s for f in SHOTS for s in json.load(open(f))]
if V in J_SHIFT:
    for s in shots[len(json.load(open(SHOTS[0]))):]:
        s['a'] += J_SHIFT[V]; s['b'] += J_SHIFT[V]
        for i in s['imgs']:
            if i.get('land'):
                i['land'] += J_SHIFT[V]
for s in shots:
    s['a'] = round(s['a'] - T_OFF, 3); s['b'] = round(s['b'] - T_OFF, 3)
    for i in s['imgs']:
        if i.get('land'):
            i['land'] = round(i['land'] - T_OFF, 3)
def run(c): return subprocess.run(c, capture_output=True, text=True)
q = {}
q['probe'] = run(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_name,width,height,r_frame_rate,sample_rate,channels,start_time,duration', '-of', 'compact', MP4]).stdout.strip().split('\n')
e = run(['ffmpeg', '-hide_banner', '-nostats', '-i', MP4, '-vf', 'blackdetect=d=0.2:pix_th=0.10,freezedetect=n=0.003:d=1.5',
         '-af', 'silencedetect=n=-45dB:d=1.0,ebur128=peak=true', '-f', 'null', '-']).stderr
q['black'] = re.findall(r'black_start:\S+ black_end:\S+', e)
fs = re.findall(r'freeze_start: (\S+)', e); fe = re.findall(r'freeze_end: (\S+)', e) + ['end']
q['freeze'] = [f'{a}-{b}' for a, b in zip(fs, fe)]
q['silence'] = re.findall(r'silence_start: (\S+)', e)
q['I'] = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', e)[-1]); q['TP'] = float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', e)[-1])
q['flicker'] = run(['python3', os.path.join(ROOT, 'scripts/flicker_scan.py'), MP4]).stdout.strip().split('\n')[-3:]
q['dropout'] = run(['python3', os.path.join(ROOT, 'scripts/dropout_scan.py'), MP4]).stdout.strip().split('\n')[-3:]
q['lengths'] = [(s['name'], s['a'], s['length']) for s in shots]
q['under_1.2s'] = [(n, l) for n, a, l in q['lengths'] if l < 1.2]
run(['ffmpeg', '-y', '-v', 'error', '-i', MP4, '-vf', 'fps=2,scale=180:-1,tile=8x3', os.path.join(OUT, 'sheet-%02d.jpg')])
cuts = [s['a'] for s in shots[1:]] + [i['land'] for s in shots for i in s['imgs'][1:]]
for t in sorted(cuts):
    f0 = round(t * 30) - 6
    run(['ffmpeg', '-y', '-v', 'error', '-ss', f'{f0 / 30:.3f}', '-i', MP4, '-frames:v', '18', '-vf', 'scale=120:-1,tile=18x1',
         os.path.join(OUT, f'cut-{t:05.2f}.jpg')])
json.dump(q, open(os.path.join(OUT, 'qa.json'), 'w'), indent=1)
print(json.dumps({k: v for k, v in q.items() if k != 'lengths'}, indent=1))
