"""Check the TRIAL master against HOOK1: frames, picture mapping, dissolve, A/V sync (cross-correlation), clicks, black/freeze."""
import subprocess, numpy as np, soundfile as sf, json, sys
R = '../../anim/JOIN/'; H1 = R + 'thoda-waqt-HOOK1-30fps.mp4'; TR = R + 'thoda-waqt-TRIAL-30fps.mp4'
TMP = sys.argv[1]; SR = 48000; out = {}
def probe(p):
    s = subprocess.run(['ffprobe', '-v', 'error', '-count_frames', '-select_streams', 'v', '-show_entries',
                        'stream=nb_read_frames,codec_name,profile,pix_fmt,r_frame_rate,width,height', '-of', 'json', p], capture_output=True, text=True).stdout
    a = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'a', '-show_entries', 'stream=codec_name,sample_rate,duration', '-of', 'json', p], capture_output=True, text=True).stdout
    return json.loads(s)['streams'][0], json.loads(a)['streams'][0]
out['probe'] = probe(TR)
def old_of(n):  # new frame -> old frame (None in the dissolve)
    if n < 597: return n
    if n < 606: return None
    if n < 886: return n + 81
    return n + 126
# picture: small greyscale frames of both
def frames(p):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-vf', 'scale=135:240,format=gray', '-f', 'rawvideo', '-'], capture_output=True).stdout
    return np.frombuffer(r, np.uint8).reshape(-1, 240, 135).astype(np.float32)
h = frames(H1); t = frames(TR)
out['frames'] = [len(h), len(t)]
d = [abs(t[n] - h[old_of(n)]).mean() for n in range(len(t)) if old_of(n) is not None]
out['picture_vs_hook1_mapped'] = {'mean': float(np.mean(d)), 'max': float(np.max(d))}
dis = [float(abs(t[597 + k] - ((1 - (k + 1) / 10) * h[597 + k] + (k + 1) / 10 * h[678 + k])).mean()) for k in range(9)]
out['dissolve_vs_expected_blend'] = dis
step = np.array([abs(t[i + 1] - t[i]).mean() for i in range(len(t) - 1)])
out['steps_around_A'] = {str(i + 1): round(float(step[i]), 2) for i in range(592, 610)}
out['steps_around_C'] = {str(i + 1): round(float(step[i]), 2) for i in range(880, 892)}
mean = t.mean((1, 2)); out['black_frames'] = [int(i) for i in np.where(mean < 8)[0]]
hm = h.mean((1, 2)); out['hook1_black_frames'] = [int(i) for i in np.where(hm < 8)[0]]
frz = np.where(step < 0.05)[0]; hst = np.array([abs(h[i + 1] - h[i]).mean() for i in range(len(h) - 1)])
out['freeze_pairs_trial'] = int(len(frz)); out['freeze_pairs_hook1'] = int((hst < 0.05).sum())
# flash: a step way above both neighbours
fl = [i + 1 for i in range(1, len(step) - 1) if step[i] > 20 and step[i - 1] < 5 and step[i + 1] < 5]
out['hard_cuts_trial'] = fl
flh = [i + 1 for i in range(1, len(hst) - 1) if hst[i] > 20 and hst[i - 1] < 5 and hst[i + 1] < 5]
out['hard_cuts_hook1_mapped'] = [c - (81 if c >= 687 else 0) - (45 if c >= 1012 else 0) for c in flh if not (597 < c < 687 or 967 <= c < 1012)]
# audio
for p, nm in [(H1, 'h'), (TR, 't')]:
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', p, '-vn', '-ac', '1', '-ar', str(SR), f'{TMP}/{nm}.wav'], check=True)
ha, _ = sf.read(f'{TMP}/h.wav'); ta, _ = sf.read(f'{TMP}/t.wav')
def lag(new_t, old_t, win=1.0):
    a = ta[int(new_t * SR):int((new_t + win) * SR)]; b = ha[int((old_t - .05) * SR):int((old_t + win + .05) * SR)]
    c = np.correlate(b, a, 'valid'); k = int(np.argmax(c))
    return round((k - int(.05 * SR)) / SR * 1000, 3), round(float(c[k] / np.sqrt((a**2).sum() * (b[k:k + len(a)]**2).sum())), 4)
out['sync'] = {
    'before A new 10.0 = old 10.0': lag(10.0, 10.0),
    'after A new 20.2 = old 22.9': lag(20.2, 22.9),
    'after A new 24.0 = old 26.7 (cry)': lag(24.0, 26.7),
    'after A new 28.0 = old 30.7': lag(28.0, 30.7),
    'after C new 29.6 = old 33.8': lag(29.6, 33.8),
    'after C new 31.9 = old 36.1 (first S2 sound)': lag(31.9, 36.1),
    'after C new 60.0 = old 64.2': lag(60.0, 64.2),
    'after C new 130.0 = old 134.2': lag(130.0, 134.2),
}
out['audio_len'] = [len(ha) / SR, len(ta) / SR]
# clicks: max sample-to-sample jump (2nd difference) near the joins vs the 1 s around
def click(tc):
    seg = ta[int((tc - .5) * SR):int((tc + .5) * SR)]; d2 = np.abs(np.diff(seg, 2))
    near = d2[int(.5 * SR) - 480:int(.5 * SR) + 480].max(); far = np.percentile(d2, 99.9)
    return round(float(near), 5), round(float(far), 5), round(float(near / max(far, 1e-9)), 2)
out['click_A_20.05'] = click(20.05); out['click_C_29.533'] = click(886 / 30)
db = lambda x: round(float(20 * np.log10(np.sqrt(np.mean(x**2)) + 1e-12)), 1)
out['level_100ms_A'] = [db(ta[int(s * SR):int((s + .1) * SR)]) for s in np.arange(19.6, 20.6, .1)]
out['level_100ms_C'] = [db(ta[int(s * SR):int((s + .1) * SR)]) for s in np.arange(29.2, 30.0, .1)]
json.dump(out, open('check-trial-master.json', 'w'), indent=1); print(json.dumps(out, indent=1))
