"""YouTube variant (copy of video-v8/assemble.py): video-v8/yt/voice-full-yt.wav and assembly-yt.json, beat 15-subscribe in place of 15-follow.
Original doc: Rebuild media/voice/part1/voice-full.wav and assembly.json from the approved takes (no re-recording).
Gaps (silences) are the only thing to edit here. Run from the project dir with python3."""
import json, subprocess, os
P = 'video-v8/yt/'; tmp = P + '_tmp/'; os.makedirs(tmp, exist_ok=True)
def run(*a): subprocess.run(['ffmpeg', '-y', '-hide_banner', '-loglevel', 'error', *a], check=True)
def words(d, b):
    t = json.load(open('media/voice/' + d + '/media/voice/timing.json')); return next(z for z in t['beats'] if z['id'] == b)['words']
TRIM = "silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse"
def beat(d, name, extra='', lufs=-18):
    o = tmp + name + '.wav'
    run('-i', d if d.endswith('.wav') else f'media/voice/{d}/media/voice/{name}.wav', '-af', f'{TRIM},{extra}loudnorm=I={lufs}:TP=-1.5', '-ar', '44100', '-ac', '1', o); return o
def gap(s):
    o = tmp + f'gap{s}.wav'
    if not os.path.exists(o): run('-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=mono', '-t', str(s), o)
    return o
def echo(d, b, i0, i1, name, lufs=-24):
    w = words(d, b); a = max(0, w[i0]['s'] - 0.05); e = w[i1]['e'] + 0.15; o = tmp + name + '.wav'
    run('-i', f'media/voice/{d}/media/voice/{b}.wav', '-af', f'atrim={a}:{e},asetpts=N/SR/TB,lowpass=f=3000,aecho=0.8:0.7:180|360:0.35|0.2,loudnorm=I={lufs}:TP=-2', '-ar', '44100', '-ac', '1', o); return o
seq = [
 ('S1', beat('s1/n1', '01-yaad')), 1.5,                       # 2026-10-02 Sourabh: S1 felt rushed; she steps out and twirls first
 (None, beat('s1/f1', '02-kaisi')), 0.6,
 (None, beat('s1/f1', '03-theek')), 2.6,                      # smile held, odd face, purse
 (None, beat('s1/f1', '04-mandir-le')), 2.5,                  # she stops, sees the earphones, looks at her phone
 ('S2', beat('s2/mum1', '05-janamdin')), 0.4,
 (None, beat('s2/riya', '06-shubh')), 2.2,                    # S2 review: let 'her son did not look up' breathe
 ('S3', beat('s3/f1', '07-prasad')), 0.3,
 (None, beat('s3/f1', '08-baad-mein')), 1.4,                  # S3 review: her hurt face holds longer
 ('S4 silent', None), 12.0,                                    # S4 builder: 12 s for a sad pace (smile shot, table hold)
 ('S5', beat('s5/f2', '09-kheer')), 0.05,
 (None, beat('s5/f2', '10-dimaag')), 6.0,
 (None, beat('s5/f2', '11-khaana')), 1.0,
 ('S6 silent', None), 14.0,                                    # S6 builder: 14 s (photo held about 5 s at a sad pace)
 ('S7', None), 0.8,
 (None, beat('s7/tara', '12-neha', 'highpass=f=300,lowpass=f=3800,')), 0.9,
 ('echo', echo('s1/f1', '02-kaisi', 3, 6, 'e1')), 0.35,
 ('echo', echo('s3/f1', '07-prasad', 8, 12, 'e2')), 0.35,
 ('echo', echo('s5/f2', '10-dimaag', 4, 9, 'e3', -20)), 1.0,
 ('S7 silent face', None), 4.5,                                # S7 builder: guilt hold 4 to 4.5 s at a sad pace
 ('S8', beat('s8/n1', '14-ghanta')), 1.0,
 (None, beat('video-v8/yt/15-subscribe.wav', '15-subscribe')), 1.0,   # YouTube: '... subscribe karo' (take t2)
]
def dur(f): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout)
files, marks, t = [], [], 0.0
for x in seq:
    if isinstance(x, tuple):
        lab, f = x
        if f: d = dur(f); marks.append({"t": round(t, 2), "scene": lab or '', "beat": os.path.basename(f)[:-4], "dur": round(d, 2)}); files.append(f); t += d
        elif lab: marks.append({"t": round(t, 2), "scene": lab, "beat": '', "dur": 0})
    else: files.append(gap(x)); t += x
open(tmp + 'list.txt', 'w').write("".join(f"file '{os.path.abspath(f)}'\n" for f in files))
run('-f', 'concat', '-safe', '0', '-i', tmp + 'list.txt', '-c:a', 'pcm_s16le', P + 'voice-full-yt.wav')
json.dump(marks, open(P + 'assembly-yt.json', 'w'), indent=1)
subprocess.run(['rm', '-rf', tmp])
for m in marks[:6]: print(m)
print('total %.2f s' % t)
