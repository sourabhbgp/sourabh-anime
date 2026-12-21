"""put_play.py IMG: copy IMG to frames/S5-sister-play.png, then add its ref panel to konte.json (read fresh, only this panel, tmp + rename)."""
import json, os, shutil, sys
b = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); f = b+'/frames/S5-sister-play.png'; k = b+'/konte.json'
shutil.copyfile(sys.argv[1], f+'.tmp'); os.rename(f+'.tmp', f)
raw = open(k, encoding='utf8').read(); d = json.loads(raw)
ascii_ = '\\u' in raw; same = json.dumps(d, indent=1, ensure_ascii=ascii_) == raw.rstrip('\n'); print('round trip identical:', same)
r = next(c for c in d['cuts'] if c['id'] == 'S0-REF'); img = 'frames/S5-sister-play.png'
if any(p['img'] == img for p in r['panels']): sys.exit('panel already there, konte.json not touched')
at = next(i for i, p in enumerate(r['panels']) if p['img'] == 'frames/S5-sister-night.png')
if not same: sys.exit('format differs: not written, look first')
r['panels'].insert(at+1, {"img": img, "name": "Scene 5: Little sister playing alone, from behind", "kind": "character", "aspect": "16:9", "scenes": ["S5"], "note": "She plays cricket alone outside his door, two empty fists round a bat that is not there: ready, and after the stroke."})
if '--dry' in sys.argv: sys.exit('dry: fine')
t = k+'.s5.tmp'; open(t, 'w', encoding='utf8').write(json.dumps(d, indent=1, ensure_ascii=ascii_)+('\n' if raw.endswith('\n') else ''))
assert open(k, encoding='utf8').read() == raw, 'konte.json changed meanwhile: run again'; os.rename(t, k); print('written', len(r['panels']), 'refs')
