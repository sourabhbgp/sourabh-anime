"""walk3 audio checks: before/after spectrogram 95.5..98 s, high band envelope (step transient), click scan, level continuity,
and the walk3 MP4's AAC vs FINAL5's AAC outside the window. Writes render/fix-walk/walk3-audio-*.png and audio/check_audio.json"""
import os, sys, json, subprocess, numpy as np, soundfile as sf
from scipy import signal
from PIL import Image, ImageDraw
H = os.path.dirname(os.path.abspath(__file__)); P = os.path.dirname(os.path.dirname(os.path.dirname(H))); SR = 48000; RD = f'{P}/render/fix-walk'
A, _ = sf.read(f'{P}/render/film-FINAL5.wav', dtype='float64', always_2d=True); B, _ = sf.read(f'{H}/film-FINAL5-walk3.wav', dtype='float64', always_2d=True)
t0, t1 = 95.5, 98.0; a, b = int(t0 * SR), int(t1 * SR)
def spec(x):
    f, t, Z = signal.stft(x[a:b].mean(1), SR, nperseg=2048, noverlap=2048 - 240)
    return f, t, 20 * np.log10(np.abs(Z) + 1e-9)
def img(Z, f, title):
    m = f <= 12000; Z = Z[m][::-1]; v = np.clip((Z + 100) / 70, 0, 1)
    im = (np.stack([v ** 0.7 * 255, v ** 1.5 * 200, (1 - v) * 90 + v * 40], -1)).astype(np.uint8)
    im = Image.fromarray(im).resize((1000, 300)); d = ImageDraw.Draw(im); d.text((6, 4), title, fill=(255, 255, 255))
    for s in (96.0, 96.5, 97.0, 97.5):
        x = int((s - t0) / (t1 - t0) * 1000); d.line([(x, 290), (x, 300)], fill=(255, 255, 255)); d.text((x + 2, 286), f'{s}', fill=(255, 255, 255))
    for s, c in ((96.173, (0, 255, 0)), (96.817, (255, 0, 0))):
        x = int((s - t0) / (t1 - t0) * 1000); d.line([(x, 14), (x, 24)], fill=c)
    return im
f, t, ZA = spec(A); _, _, ZB = spec(B)
ims = [img(ZA, f, 'FINAL5 95.5-98 s (0-12 kHz). green tick = kept step 96.173, red = removed step 96.817'), img(ZB, f, 'walk3 (step 96.817 removed)'), img(ZB - ZA + 0 * ZA - 60, f, 'difference walk3 - FINAL5 (dB, offset)')]
c = Image.new('RGB', (1000, 900)); [c.paste(im, (0, 300 * i)) for i, im in enumerate(ims)]; c.save(f'{RD}/walk3-audio-spectrogram-95.5-98.png')
rep = {}
# high band (2-12 kHz) envelope in 10 ms: the step's transient
sos = signal.butter(4, [2000, 12000], 'bandpass', fs=SR, output='sos')
env = lambda x: [float(20 * np.log10(np.sqrt((y ** 2).mean()) + 1e-12)) for y in np.array_split(signal.sosfiltfilt(sos, x[a:b].mean(1)), int((t1 - t0) * 100))]
eA, eB = env(A), env(B)
k = lambda s: int((s - t0) * 100)
rep['hiband_dB_10ms'] = {f'{t0 + i / 100:.2f}': [round(eA[i], 1), round(eB[i], 1)] for i in range(k(96.6), k(97.1))}
rep['hiband_peak_96.80_96.95'] = [round(max(eA[k(96.8):k(96.95)]), 1), round(max(eB[k(96.8):k(96.95)]), 1)]
rep['hiband_median_95.5_98_walk3'] = round(float(np.median(eB)), 1)
rep['kept_step_96.17_peak'] = [round(max(eA[k(96.15):k(96.3)]), 1), round(max(eB[k(96.15):k(96.3)]), 1)]
# clicks: second difference peak inside the edit vs its local 99.9th percentile
d2 = np.abs(np.diff(B[a:b].mean(1), 2)); w0, w1 = int((96.7155 - t0) * SR), int((96.7155 + 0.76 - t0) * SR)
rep['click_ratio_in_edit'] = round(float(d2[w0:w1].max() / np.percentile(d2, 99.9)), 2); rep['click_ratio_FINAL5_same_span'] = round(float(np.abs(np.diff(A[a:b].mean(1), 2))[w0:w1].max() / np.percentile(np.abs(np.diff(A[a:b].mean(1), 2)), 99.9)), 2)
# level in 100 ms windows
lv = lambda x: [round(float(10 * np.log10((y ** 2).mean() + 1e-20)), 1) for y in np.array_split(x[a:b].mean(1), 25)]
rep['level_100ms_FINAL5'] = lv(A); rep['level_100ms_walk3'] = lv(B)
rep['wav_identical_outside_96.7155_97.4755'] = bool(np.array_equal(np.delete(A, np.s_[int(96.7155 * SR):int(97.4755 * SR) + 1], 0), np.delete(B, np.s_[int(96.7155 * SR):int(97.4755 * SR) + 1], 0)))
# the MP4s: decode AAC of FINAL5 and walk3, compare outside the window
dec = lambda p: np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-map', '0:a', '-f', 'f32le', '-ac', '2', '-ar', '48000', '-'], capture_output=True).stdout, np.float32).reshape(-1, 2).astype(np.float64)
mp = f'{RD}/film-FINAL5-walk3.mp4'
if os.path.exists(mp):
    X, Y = dec(f'{P}/render/film-FINAL5.mp4'), dec(mp); rep['aac_samples'] = [len(X), len(Y)]
    D = np.abs(X - Y).max(1); idx = np.nonzero(D > 10 ** (-90 / 20))[0]
    rep['aac_differs_from_to_s'] = [round(idx[0] / SR, 3), round(idx[-1] / SR, 3)] if len(idx) else None
    out = np.ones(len(X), bool); out[int(96.6 * SR):int(97.6 * SR)] = False
    rep['aac_max_diff_outside_96.6_97.6_dBFS'] = round(float(20 * np.log10(D[out].max() + 1e-12)), 1)
    r = np.abs(Y[a:b] - B[a:b, :][:len(Y[a:b])]); rep['aac_walk3_vs_wav_window_maxdiff_dBFS'] = round(float(20 * np.log10(r.max() + 1e-12)), 1)
json.dump(rep, open(f'{H}/check_audio.json', 'w'), indent=1)
for k_, v in rep.items():
    if k_ not in ('hiband_dB_10ms', 'level_100ms_FINAL5', 'level_100ms_walk3'): print(k_, v)
print('level FINAL5', rep['level_100ms_FINAL5']); print('level walk3 ', rep['level_100ms_walk3'])
