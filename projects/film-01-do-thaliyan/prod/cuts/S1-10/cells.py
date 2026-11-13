"""Cut the four 2x2 patch sheets into named cells, upscale the clean base 2x, register every cell on the stable
landmarks (forehead lines + bindi, nose, ear, cheek spots) with the pilot's register.py (whole-cell scale + shift)."""
import os, subprocess, sys, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import g3tools as T
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__)))
NAMES = {'sheetA': ['snap_ib', 'snap', 'hope_ib', 'hope'], 'sheetB': ['listen', 'close_ib', 'closed', 'lid_half'],
         'sheetC': ['down', 'heavy_ib', 'heavy', 'blink_shut'], 'sheetD': ['blink_half', 'hope_ib0', 'heavy_ib2', 'snap_ib2']}
os.makedirs('cells', exist_ok=True); os.makedirs('reg', exist_ok=True); os.makedirs('chk', exist_ok=True)
T.esr('FN-base-clean.png', 'FN-base-x2.png', 2)
X0, Y0, S = json.load(open('crop.json'))['crop']
INC = '160 112 206 156  160 255 285 365  500 195 600 345  320 265 410 370  400 380 480 480'      # bindi, nose, ear, cheek spots, jaw by the ear (crop px). The forehead lines are NOT landmarks: they move when the brows rise
only = sys.argv[1:]
for sh, names in NAMES.items():
    if not os.path.exists(sh + '.png'): continue
    if not all(os.path.exists('cells/%s.png' % n) for n in names):
        subprocess.run(['python', os.path.join(T.PROJ, '../../scripts/crop_grid.py'), sh + '.png', 'cells'] + names, check=True)
    for n in names:
        if only and n not in only: continue
        if os.path.exists('reg/%s.png' % n) and not only and not os.environ.get('REDO'): continue
        r = subprocess.run(['python', 'register.py', 'cells/%s.png' % n, 'reg/%s.png' % n, str(X0), str(Y0), str(S)] + INC.split(),
                           env=dict(os.environ, INC='1', S0='1.00', S1='1.10'), capture_output=True, text=True)
        print(r.stdout.strip() or r.stderr[-400:])
        subprocess.run(['python', 'chkreg.py', 'reg/%s.png' % n, str(X0), str(Y0), str(S), 'chk/reg-%s.png' % n])
