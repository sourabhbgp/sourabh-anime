"""put_frames.py [--dry]: film2x/<slot>.png -> frames/ (tmp + rename, never over an approved one) and the cuts S5-1a, 1b, 2, 3 in konte.json (read fresh, written once, only scene 5)."""
import json, os, shutil, sys; from film import STILLS
B = os.path.abspath('..'); K = B+'/konte.json'; dry = '--dry' in sys.argv; SEC = {'S5-1a': 3.2, 'S5-1b': 3.5, 'S5-2': 2.9, 'S5-3': 7.3}
cut = lambda s: s.rsplit('-', 1)[0]; st = json.load(open(B+'/studio/status.json'))['frames']; miss = [s for s, *_ in STILLS if not os.path.exists(f'film2x/{s}.png')]; assert not miss, miss
for s, *_ in STILLS: assert st.get(s, {}).get('status') != 'approved', 'approved already: '+s
raw = open(K).read(); d = json.loads(raw); assert json.dumps(d, ensure_ascii=False, indent=1).strip() == raw.strip(), 'format'
def lists(x):
    if isinstance(x, list):
        if any(isinstance(v, dict) and v.get('id') == 'S5-1a' for v in x): yield x
        for v in x: yield from lists(v)
    elif isinstance(x, dict):
        for v in x.values(): yield from lists(v)
L = list(lists(d)); assert len(L) == 1; L = L[0]; at = next(i for i, c in enumerate(L) if c.get('id') == 'S5-1a'); old = [c['id'] for c in L if str(c.get('id', '')).startswith('S5-')]; print('replaces', old)
new = [{'id': c, 'secs': SEC[c], 'panels': [{'img': f'frames/{s}.png', 'name': n, 'note': (f'{t:.2f}. '+w).strip()+' Spec: director/PLAN-S5-R4.md, times from sound/s5/cues-s5-r3.json.'} for s, t, n, w in STILLS if cut(s) == c]} for c in SEC]
keep = [c for c in L if not str(c.get('id', '')).startswith('S5-')]; at = sum(1 for c in L[:at] if not str(c.get('id', '')).startswith('S5-')); L[:] = keep[:at]+new+keep[at:]
print({c['id']: len(c['panels']) for c in new}, 'of', len(L), 'cuts')
if not dry:
    assert open(K).read() == raw, 'konte.json changed meanwhile: run again'; t = B+'/.konte.s5.tmp'; open(t, 'w').write(json.dumps(d, ensure_ascii=False, indent=1)+('\n' if raw.endswith('\n') else '')); os.replace(t, K)
    for s, *_ in STILLS: t = f'{B}/frames/.{s}.tmp.png'; shutil.copyfile(f'film2x/{s}.png', t); os.replace(t, f'{B}/frames/{s}.png')
    print('written', len(STILLS))
