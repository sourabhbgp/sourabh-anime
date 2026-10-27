"""Build the v3 vs v1 rows for the live page: one jpg per shot (v1 | v3-2500 | v3-2000 | v3-1500) and the TEST step in data.js."""
import os, re, pathlib, json
from PIL import Image, ImageDraw
HERE = pathlib.Path(__file__).parent
V1 = pathlib.Path(os.path.expanduser('~/Desktop/sourabh-anime/lab/open-image/train/lead/klein-v2-test/out'))
COLS = [('v1', V1, 'v1'), ('v3-2500', HERE / 'out', 'v3-2500'), ('v3-2000', HERE / 'out', 'v3-2000'), ('v3-1500', HERE / 'out', 'v3-1500')]
SHOTS = ['chai', 'sad', 'laugh', 'angry', 'fullbody']
items, files = [], {}
for s in SHOTS:
    tiles = []
    for label, d, tag in COLS:
        f = d / f'{s}-{tag}.png'
        tiles.append((label, Image.open(f).convert('RGB') if f.exists() else None))
    if sum(1 for _, t in tiles if t) < 2:
        continue
    h = 560; w = int(h * (768 / (1344 if s == 'fullbody' else 1024)))
    row = Image.new('RGB', (w * len(tiles), h + 34), (243, 239, 230)); dr = ImageDraw.Draw(row)
    for i, (label, t) in enumerate(tiles):
        if t: row.paste(t.resize((w, h)), (i * w, 34))
        dr.text((i * w + 10, 10), label + ('' if t else ' (rendering)'), fill=(29, 34, 51))
    out = HERE.parent / 'live/img' / f'T-{s}.jpg'; row.save(out, quality=85)
    files[f'img/T-{s}.jpg'] = str(out)
    items.append('        { img: "img/T-%s.jpg", big: true, label: "%s: v1 (current lead) then v3 at steps 2500, 2000, 1500", verdict: "pending" }' % (s, s))
p = HERE.parent / 'live/data.js'; src = p.read_text()
src = re.sub(r'    \{\n      id: "TEST".*?\n    \},\n', '', src, flags=re.S)
block = ('    {\n      id: "TEST",\n      title: "klein-v3 vs klein-v1 (same prompt and seed)",\n      note: "Left: klein-v1, the lead LoRA today. Then klein-v3 checkpoints. Same prompt, seed 42, 4 steps, local Mac.",\n      items: [\n'
         + ',\n'.join(items) + '\n      ]\n    },\n')
src = src.replace('  steps: [\n', '  steps: [\n' + block, 1)
p.write_text(src)
print(json.dumps(files))
