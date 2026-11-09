#!/usr/bin/env python3
"""Writes timing-L4.json (picture cut sheet) from cues-L4.json + the mixer's events-S1-L4.json.
Word onsets = take-relative marks (2 to 5 ms RMS envelope, checked against whisper word stamps) + each take's mix offset
(the mixer's own rule: onset - speech_onset of the processed take, read back from the events phrases)."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
c = json.load(open(os.path.join(HERE, 'cues-L4.json'))); ev = json.load(open(os.path.join(HERE, 'events-S1-L4.json')))['events']
T = c['_timing']; DUR = c['dur']
ph = {e['file'].split('/')[-1]: e['phrases'] for e in ev if e['layer'] == 'voices' and 'phrases' in e}
WORDS = {   # take-relative (s); first entry = the take's first phrase onset, used to get the take's mix offset
 'b1': ('beta-1-khana-D1.wav', [('Khana', 0.03), ('kyun', 0.36), ('nahi', 0.58), ('kha rahi ho', 0.66), ('aap?', 1.04), ('Dawai', 1.42), ('bhi', 1.74), ('khaani hai!', 1.86)], 2.31),
 'm1': ('mummy-W62c-be-P2d-bai.wav', [('Be..', 0.03), ('be..', 0.48), ('bai..', 1.21), ('bai.. (second, he cuts in on its tail)', 2.52)], None),
 'b2': ('beta-2-ab-kya-D1.wav', [('Ab', 0.04), ('kya', 0.27), ('chahiye', 0.53), ('aapko?', 0.80), ('Kya', 1.51), ('be-be,', 1.68), ('kya', 2.16), ('bol', 2.39), ('rahi ho?', 2.54), ('Kuch', 3.06), ('samajh', 3.19), ('nahi', 3.50), ('aa', 3.68), ('raha!', 3.78)], 4.00),
 'b4': ('beta-4-button-D1.wav', [('Kuch', 0.03), ('chahiye', 0.18), ('toh', 0.50), ('ye', 0.70), ('button', 0.86), ('dabao.', 1.08), ('Nurse', 1.60), ('didi', 1.84), ('aa jayengi.', 2.10)], 2.52)}
out = dict(version='S1-L4', file='audio-s1-light/mix-S1-L4.wav', sr=48000, dur=DUR, frame0='audio sample 0 = picture frame 0',
           note='seconds from the first sample; word onsets +-0.02 s', events=[], words={})
def add(t, what, **kw): out['events'].append(dict(t=round(t, 3), what=what, **kw))
for vid, (f, words, end) in WORDS.items():
    off = ph[f][0][0] - words[0][1]
    out['words'][vid] = [dict(word=w, t=round(off + t, 3)) for w, t in words]
    if vid == 'm1':
        add(off + words[0][1], 'm1 start: MUMMY "Be.. be.. bai.. bai.."')
        add(off + 2.52, 'm1 second "bai" starts')
        add(T['b2_on'], 'm1 voice starts fading under him (b2 first word)'); add(T['b2_on'] + 0.15, 'm1 end: her voice gone (he cut in after her second bai)')
    else:
        add(off + words[0][1], f'{vid} start: {next(v["what"] for v in c["voices"] if v["id"] == vid)}')
        if vid == 'b2': add(off + 3.06, 'b2 "Kuch samajh nahi aa raha!" starts (Kuch)'); add(off + 3.19, 'b2 "samajh"'); add(off + 3.78, 'b2 "raha!"')
        if vid == 'b4': add(off + 0.70, 'b4 "ye button"')
        add(off + end, f'{vid} end')
add(0.0, 'crane: street outside (birds, far traffic)'); add(1.2, 'glass sweep starts (street dulls, his voice opens up): dive 1.2 to 1.8')
add(1.8, 'dive lands: full room, b1 fully close; street fades out by 3.3')
for i in range(1, 5): add(T[f'pat{i}'], f'pat {i} of 4 (her hand on the sheet at his hip)')
add(T['flinch'], 'flinch: her sharp intake of breath (0.3 s)'); add(T['flinch'] + 0.03, 'flinch: sheet rustle (to ~%.2f)' % (T['flinch'] + 0.33))
add(T['flinch'] + 0.09, 'flinch: tiny bed-frame creak')
add(T['button'], 'button click (his finger presses the button into her palm)')
add(T['latch'], 'door: soft handle latch'); add(T['door'], 'door: soft creak as he pulls it wider and goes (to ~%.2f)' % (T['door'] + 0.46))
add(T['gone'], 'he is gone (empty doorway)')
add(T['music'], 'music in very soft: "In This Moment" (to -12 dB by %.2f, rises from the latch %.2f, full %.2f)' % (T['music'] + 1.5, T['latch'], T['gone'] + 3.0))
add(T['lone1'], 'lone pat 1 (two-shot, fist with the button)'); add(T['lone2'], 'lone pat 2 (top view)'); add(T['lone3'], 'lone pat 3 (top view, weaker)')
add(DUR - 0.8, 'end fade starts (standalone only; music carries into Scene 4)'); add(DUR, 'end')
out['events'].sort(key=lambda e: e['t'])
json.dump(out, open(os.path.join(HERE, 'timing-L4.json'), 'w'), indent=1)
for e in out['events']: print(f"{e['t']:6.2f}  {e['what'][:90]}")
print('b2 words:', ' '.join(f"{w['word']}@{w['t']}" for w in out['words']['b2']))
