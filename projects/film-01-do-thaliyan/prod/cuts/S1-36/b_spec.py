import json
D = 'prod/cuts/S1-36/'; B = json.load(open(D + 'src/boxes.json'))
# card crop (300,45) w 1286 h 723 master -> plate x 600..3172, y 90..1536 ; push 1.06 toward the doorway (1393, 443 master)
z0 = 3344 / 2572; cx0, cy0 = (600 + 3172) / 2 / 3344, (90 + 1536) / 2 / 1882
dx, dy = 2786 / 3344, 886 / 1882
cx1, cy1 = dx + (cx0 - dx) / 1.06, dy + (cy0 - dy) / 1.06
AS = 1.04; AO = [2806, 1355]          # Amma to S1-29's size in the opening (0.875 -> 0.91), about her feet
S = {"cut": "S1-36", "frames": 60, "iw": 3344, "ih": 1882,
 "cam": [{"f": 0, "z": z0, "cx": cx0, "cy": cy0}, {"f": 60, "z": z0 * 1.06, "cx": cx1, "cy": cy1, "ease": "lin"}],
 "layers": [
  {"id": "plate", "src": "plate.png"},
  {"id": "amma", "figure": True, "box": B['a-s1'], "states": {"s1": "amma-s1.png", "s2": "amma-s2.png"},
   "sched": [[0, "s1"], [32, "s2"]], "scale": [[0, AS]], "origin": AO, "breath": {"from": 1.5, "period": 4.2, "amp": 1.2}},
  {"id": "milk", "figure": True, "box": B['m-back'], "par": 1.5,
   "states": {"back": "milk-back.png", "ib1": "milk-ib1.png", "ib2": "milk-ib2.png", "ib3": "milk-ib3.png", "prof": "milk-prof.png"},
   "sched": [[0, "back"], [24, "ib1"], [27, "ib2"], [30, "ib3"], [33, "prof"]]}],
 "kit": {"dust": [1300, 300, 2900, 1300, 6, 0.4]}}
import os; os.makedirs('video/s1-prod/s1-36', exist_ok=True)
json.dump(S, open('video/s1-prod/s1-36/spec.json', 'w'), indent=1); print(cx0, cy0, cx1, cy1)
