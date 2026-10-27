"""Add one ChatGPT grid's panels to the live page: python add_grid.py G1 "title" "status" id:verdict:note ..."""
import re, sys
from PIL import Image
g, title, status = sys.argv[1:4]
items = []
for spec in sys.argv[4:]:
    pid, verdict, note = spec.split(':', 2)
    Image.open(f'crops/{pid}.png').convert('RGB').save(f'live/img/{pid}.jpg', quality=85)
    items.append('        { img: "img/%s.jpg", label: "%s", verdict: "%s", notes: [%s] }' % (pid, pid, verdict, '"%s"' % note.replace('"', "'") if note else ''))
p = 'live/data.js'; s = open(p).read()
s = re.sub(r'status: ".*?",\n  updated: ".*?"', 'status: "%s",\n  updated: "%s"' % (status, __import__('datetime').datetime.now().strftime('%Y-%m-%d %H:%M')), s, count=1)
block = '    {\n      id: "%s",\n      title: "%s",\n      items: [\n%s\n      ]\n    },\n' % (g, title, ',\n'.join(items))
s = s.replace('  steps: [\n', '  steps: [\n' + block, 1)
open(p, 'w').write(s)
print('ok', g, len(items))
