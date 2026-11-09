#!/usr/bin/env python3
"""Scene 1 LIGHT, version L6 = L5 with two sound-QA fixes (film-NEW1 SOUND-QA #1, #7, 2026-11-09): "In This Moment" lifted about
+8 dB from the hurt hold (12.82) to the latch so it sits 2 to 4 dB over the room bed (the b4 duck kept, a 5 to 6 dB dip), rising from the
latch (21.26) to full by the first lone pat (23.3); the door creak 5 dB lower and cut to its first 0.2 s (the door barely moves).
Was: version L5 = L4 with the flinch sounds removed (Sourabh on v3.2: no flinch; after "...aa raha!" she
simply lowers her eyes): her sharp intake, the sheet rustle and the bed creak are gone; the time T['flinch'] stays as the
start of her hurt hold (the music still enters there). Was: version L4 = L3 with only the music entry changed (Sourabh on v3.1): "In This Moment" enters very
softly at the start of her hurt hold right after the flinch (12.82), stays low (ducked by the mixer under "Kuch chahiye
toh..."), rises gently as he leaves and into the ending pats. Ending (v3.2): one pat on the two-shot (gone + 1.3), two slow pats on the
top view (+2.1, +1.1), 1.9 s to the end (scene 28.40 s).
Was: version L3 = L2 with longer pauses only (Sourabh on v2: "give time to show the feelings"):
  eyes-down hold 2.2 s + lift 0.9 s + 0.4 s hope before "Be.." (QUIET 1.5 -> 3.25); hurt held 2.0 s after the flinch
  (b4 = flinch + 2.4, was + 1.2); ending pat close: lone pats at gone + 1.3 and + 1.1, 2.0 s hold to the end.
Same takes, same sounds, same mixer. Was: version L2 (reel eight, short Scene 1, board/s1-light/DIRECTOR-S1-LIGHT.md).
Loads the C17 cues (audio-s1-test/cues-S1S2C17M8.json) and changes them: Scene 1 only, b1 m1 b2 b4 (b3, plate, pill box, reach,
all of Scenes 2 and 3 dropped), the crane back (dive 1.2 to 1.8: street + b1 through the glass, the cues-A chain), b2 cutting in
0.10 s into her second "bai" (her voice faded under him in 0.15 s by a ride), the flinch (sheet, rail creak, her intake),
the button, the door (handle latch + the C17 creak), two lone pats, "In This Moment" (C17 file and calibration) from his exit.
Every time is derived from the measured takes (same onset code as the mixer).
Run (from the repo root):
  .venv-voice/bin/python projects/everyday-ai-totli-zabaan-hi/audio-s1-light/build_cues_L6.py
  .venv-voice/bin/python projects/everyday-ai-totli-zabaan-hi/audio-s1-light/mix_s1test.py cues-L6.json
  .venv-voice/bin/python projects/everyday-ai-totli-zabaan-hi/audio-s1-light/timing_L5.py (picture timing unchanged)
mix_s1test.py here is an unchanged copy of audio-s1-test/mix_s1test.py (it writes next to itself)."""
import json, os, subprocess, tempfile
import numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); PROJ = os.path.dirname(HERE); SR = 48000
c = json.load(open(os.path.join(PROJ, 'audio-s1-test', 'cues-S1S2C17M8.json')))
cA = json.load(open(os.path.join(PROJ, 'audio-s1-s3', 'cues-A.json')))       # the crane version of Scene 1 (glass dive)

def take(v):   # the take exactly as the mixer sees it (eq, comp), to get its t0 = onset - speech_onset
    x, sr = sf.read(os.path.join(PROJ, v['file']), dtype='float64', always_2d=True); x = x[:, 0]; assert sr == SR
    for k in ('eq', 'comp'):
        if v.get(k):
            with tempfile.TemporaryDirectory() as d:
                sf.write(f'{d}/i.wav', x, SR, subtype='FLOAT')
                subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f'{d}/i.wav', '-af', v[k], '-c:a', 'pcm_f32le', f'{d}/o.wav'], check=True)
                y, _ = sf.read(f'{d}/o.wav', dtype='float64'); x = y[:len(x)] if len(y) >= len(x) else np.pad(y, (0, len(x) - len(y)))
    return x
def speech_onset(m, rel=-30):   # = mixer
    w = int(0.01 * SR); nb = len(m) // w
    e = 20 * np.log10(np.sqrt((m[:nb * w].reshape(nb, w) ** 2).mean(1)) + 1e-12)
    return int(np.nonzero(e > e.max() + rel)[0][0]) * 0.01
def t0(v): return v['onset'] - speech_onset(take(v))   # mix time of the take's sample 0

# take-relative word marks (s), measured: 5 ms RMS envelope + whisper large-v3-turbo word stamps (see timing-L2.json)
M1 = dict(be1=0.03, be2=0.48, bai1=1.21, bai1_end=1.79, bai2=2.52)
B2 = dict(ab=0.04, kya2=1.51, bol=2.17, kuch=3.06, samajh=3.20, raha=3.78, end=4.00)
B4 = dict(ye=0.70, button=0.86, nurse=1.60, end=2.52)
B1_END = 2.31

V = {v['id']: v for v in c['voices']}
b1, m1, b2, b4 = (dict(V[k]) for k in ('b1', 'm1', 'b2', 'b4'))
vA = cA['voices'][0]
b1.update(onset=0.18, out=vA['out'], **{'in': vA['in']}, xfade=[1.2, 1.8])   # through the glass, opens to the room as the dive lands
for k in ('hp', 'lp', 'room', 'wet_under'): b1.pop(k, None)
T = {}
T['b1_on'] = b1['onset']; T['b1_end'] = t0(b1) + B1_END
QUIET = 3.25                                        # fan only on her lowered eyes, then the first pat
T['pat1'] = round(T['b1_end'] + QUIET, 3)
m1['onset'] = round(T['pat1'] + 0.25, 3)              # her first "be" a breath after the first pat
o_m1 = t0(m1)
T['bai2'] = o_m1 + M1['bai2']
b2['onset'] = round(T['bai2'] + 0.36, 3)              # L2 (Sourabh): both bai complete, he cuts in on the tail of the second
o_b2 = t0(b2); T['b2_on'] = b2['onset']
cut = b2['onset']                                      # her voice dips under him and stops in 0.15 s
m1['ride'] = [[cut, 0], [cut + 0.06, -6], [cut + 0.12, -30], [cut + 0.14, -90]]
m1['what'] = 'MUMMY: Be.. be.. bai.. bai.. (both bai said, he cuts in on the tail of the second)'
T['b2_end'] = o_b2 + B2['end']
T['flinch'] = round(T['b2_end'] + 0.05, 3)            # right after "...aa raha!"
b4['onset'] = round(T['flinch'] + 2.4, 3)            # L3: flinch ~0.4 s + her hurt held 2.0 s
o_b4 = t0(b4); T['b4_end'] = o_b4 + B4['end']
T['button'] = round(o_b4 + B4['button'], 3)
T['latch'] = round(T['b4_end'] + 3.55, 3)             # insert hold + his walk (the director's 1.2 s + 3.2 s, the door near its end)
T['door'] = round(T['latch'] + 0.14, 3)
T['gone'] = round(T['door'] + 0.6, 3)
T['music'] = T['flinch']                           # L4: in at the flinch (L3: as he goes)
T['lone1'] = round(T['gone'] + 1.3, 3)                 # one pat on the two-shot after he has gone
T['lone2'] = round(T['lone1'] + 2.1, 3); T['lone3'] = round(T['lone2'] + 1.1, 3)   # L4: two slow pats on the top view
DUR = round(T['lone3'] + 1.9, 2)
c['voices'] = [b1, m1, b2, b4]

c['version'] = 'S1-L6'; c['dur'] = DUR
c['_note'] = 'Scene 1 LIGHT L6. Built by audio-s1-light/build_cues_L6.py from audio-s1-test/cues-S1S2C17M8.json; never edit by hand.'
c['camera'] = {'crane': [0.0, 1.8], 'dive': [1.2, 1.8], 'note': 'exterior crane into the window, the dive lands full frame on the master at 1.8'}
c['end_fade'] = [DUR - 1.0, DUR]
c['end_knots'] = [[DUR - 0.8, 0], [DUR - 0.4, -7], [DUR - 0.15, -18], [DUR, -70]]
c['dip'] = [DUR + 1, DUR + 1.1, DUR + 1.2, DUR + 1.3]   # no pre-hit dip (no hit in this version)
c.pop('hold_after_hit', None); c.pop('gaps', None)
c['qa_windows'] = [['S1 light', 0.0, DUR], ['argument', 0.0, T['b4_end']], ['alone', T['gone'], DUR - 1.0]]
c['whisper_segments'] = [['beta 1', 0.0, T['b1_end'] + 0.25], ['mummy', T['pat1'] - 0.1, T['b2_on']],
                         ['beta 2', T['b2_on'] - 0.05, T['b2_end'] + 0.25], ['beta 4', b4['onset'] - 0.2, T['b4_end'] + 0.3]]

# outside: the crane street (C17 street file), swept at the dive, then gone (no window wash after the glass)
O = c['outside']; O['sweep'] = dict(O['sweep'], t0=1.2, t1=1.8); O['gone_by'] = 2.5; O['duck_under_beta'] = 0   # street fades out after the glass anyway; avoids a gain step at t1
road = next(L for L in cA['outside']['layers'] if L['id'] == 'road')
O['layers'] = [l for l in O['layers'] if l['id'] == 'street'] + [road]
O['wash'] = dict(O['wash'], late_from=[DUR + 1, DUR + 2], level_late=O['wash']['level'], ride=[[1.9, 0.0], [3.3, -70.0]])

# inside: the C17 fan bed throughout; the faint rattle from the quiet on; the small lift once he has gone
for L in c['inside']:
    if L['id'] == 'fan': L['hold_lift'] = [[T['gone'], 0], [T['gone'] + 1.0, 2]]
    if L['id'] == 'tick': L['t'] = 2.6; L['fade'] = [[2.6, -60], [3.4, 0]]

# foley: rebuilt (C17 pats, button, door creak reused; plate, pill box, reach, Scenes 2 and 3 dropped)
H = {h['id']: h for h in c['foley']['hits']}
P1, P2 = 'media/sfx/hook-v3/fx-pat-1.wav', 'media/sfx/hook-v3/fx-pat-2.wav'
hits = []
pats = [(P1, -24.0, 1.00), (P2, -26.5, 1.00), (P1, -25.5, 1.04), (P2, -27.5, 0.97)]   # never the same file/level twice running
gaps = [0.0, 0.60, 0.67, 0.73]
t = T['pat1']
for i, ((f, lv, pi), g) in enumerate(zip(pats, gaps)):
    t = round(t + g, 3); T[f'pat{i + 1}'] = t
    hits.append(dict(id=f'pat{i + 1}', file=f, t=t, level=lv, align='onset', pitch=pi, what=f'she pats the bed beside his hip ({i + 1} of 4)'))
assert T['pat4'] + 0.3 < T['b2_on'], 'pats must stop before his first word'
fl = T['flinch']
hits += [
    # L5: no flinch sounds (intake, rustle, creak removed)
    dict(H['button'], t=T['button'], what='his finger presses the call button into her palm, on "ye button"'),
    dict(id='latch', file='media/sfx/s4-s5/fx5-latch.wav', t=T['latch'], level=-34, align='onset', pan=0.35, room_under=9,
         what='his hand on the door handle: a soft latch click (no footsteps)'),
    dict(H['door'], t=T['door'], level=H['door']['level'] - 5, tail_out=[T['door'] + 0.04 + 0.15, T['door'] + 0.04 + 0.25],
         what='he eases the door: the first 0.2 s of the C17 soft creak, 5 dB under L5 (no footsteps, no close)'),
    dict(id='lone1', file='media/sfx/hook-v3/fx-pat-3.wav', t=T['lone1'], level=-28, align='onset', pitch=0.94, lp=1400,
         what='alone: her fist (button in it) pats the empty bed, slower, duller'),
    dict(id='lone2', file=P1, t=T['lone2'], level=-30, align='onset', pitch=0.93, lp=1200,
         what='top view: her fist with the button pats the empty bed, slow'),
    dict(id='lone3', file=P2, t=T['lone3'], level=-32, align='onset', pitch=0.91, lp=1000,
         what='top view: second slow pat, weaker; then room and music only'),
]
c['foley']['hits'] = sorted(hits, key=lambda h: h['t'])

# music: C17 file and calibration, none under the argument; enters very soft as he goes, 3 s fade in, still playing at the end
m = c['music']; E = T['music']
m.update(t=E, env=[[0, -100], [E - 0.01, -100], [E, -60], [E + 1.5, -4], [T['latch'], -2], [T['lone1'], 0], [DUR + 2, 1]],
         marks=[[E, 'music enters soft on her hurt hold (1.5 s fade in to -4 dB, 2 to 4 dB over the room bed, ducked about 5 dB under b4)'], [T['latch'], 'music rises from the latch, full by the first lone pat %.2f' % T['lone1']]],
         what='"In This Moment" (Scott Buckley, CC BY 4.0), C17 file from 0:00, cal as C17; none under the argument before the flinch')
c['_timing'] = {k: round(v, 3) for k, v in T.items()}
json.dump(c, open(os.path.join(HERE, 'cues-L6.json'), 'w'), indent=1)
print('dur', DUR); print(json.dumps(c['_timing']))
