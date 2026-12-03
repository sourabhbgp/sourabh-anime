"""Agent D batch 3 (after the hold, --max-parallel 3): the 51 flame up, the 53 mid-flip drawings, her lips (52), the
flame flicker variants. Order = priority."""
import json
import sys
sys.path.insert(0, "projects/reel13-story-copy/s456anim/work-d/tools")
import make_jobs1 as m1  # noqa: E402
import make_jobs2 as m2  # noqa: E402
from make_jobs1 import C, R, WD  # noqa: E402
J1 = {j["id"]: j for j in m1.jobs}
J2 = {j["id"]: j for j in m2.jobs}
jobs = [J1["51-h1"], J1["51-h2"], J2["53-c5"]]
jobs.append({"id": "53-c4b", "out": R("53c4b"), "aspect": "1:1", "refs": [C("53pan-b"), C("53pan-b")],
             "prompt": m2.GP.format(c=(
                 "the flip is at an earlier moment: the tongs pinch the top edge of the paratha and are lifting it: "
                 "her hand and the tongs are LOWER than in image 1 (the hand at about the height of the tawa's handle "
                 "rivets), the paratha hangs slanting at about 45 degrees, its lower edge still resting on the "
                 "middle of the tawa, its browned underside facing us. The paratha keeps the same size. "))})
jobs += [J1["52-lips"], J1["51-h3"], J1["53-f2"], J1["52-f2"], J1["53-f3"]]
json.dump({"jobs": jobs}, open(f"{WD}/jobs3.json", "w"), indent=1)
print(len(jobs), [j["id"] for j in jobs])
