import json, sys
sys.path.insert(0, ".")
from common import *
from make_b2 import MOUTH
O = P + "art/r14/s10a/raw/"; OUT = P + "art/r14/s10a/out/"
jobs = [MOUTH(OUT + "S10-09b.png", "the door, the lamp, the lane", k, O + "S10-09b-%s.png" % k) for k in "ao"] + \
       [MOUTH(OUT + "S10-12b-n.png", "the door, the lamp, the lane", k, O + "S10-12b-%s.png" % k, "Her lowered hand on the pallu stays exactly. ") for k in "ao"]
json.dump({"defaults": {"aspect": "9:16"}, "jobs": jobs}, open("jobs-b5.json", "w"), indent=1)
