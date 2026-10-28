"""Step 7 (walk_v2B, venv python): plan every rig step of the drawing-swap walk in screen space.

Run: ~/Desktop/blender-experiments/.venv/bin/python tools/cutout/07_plan.py [threes|twos16]
Out: art/wip/cutout/plan_<mode>.json, read by 08_animate_v2.py inside Blender.

Rules
- 8 leg poses (contact R, down, passing, up, contact L, down, passing, up), each held HOLD frames.
- The stance foot is PINNED in screen space for its whole stance. At a contact pose the BACK foot (the old
  stance foot) stays pinned and the front foot lands where the drawing puts it: that becomes the next pin.
- The legs never rotate. Per rig step the leg drawing is scaled x by the walk-away scale s, and y so that
  its shorts hem meets OUR shorts hem (minus TUCK): the legs stretch or shorten a little per drawing.
- Walk away: the root rises DRIFT px per frame and scales by s = 1 - rise / (955 - HORIZON) about the floor
  point (950, 955): perspective with the horizon at hip height (camera at hip height).
- Body bob (3 % h p-p: lowest at contact, highest at passing, learning/walk-physics/PHYSICS.md), hip 4 deg / shoulder 3 deg counter-tilt as in step 3.
  Sideways: the body follows the legs (its shorts centre sits on the drawing's hem centre).
"""
import json, math, os, sys
import numpy as np

FINAL = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CUT = FINAL + "/art/wip/cutout"
MODE = sys.argv[1] if len(sys.argv) > 1 else "threes"
CFG = {"threes": dict(STEP=12, RIG=3), "twos16": dict(STEP=16, RIG=2)}[MODE]
STEP, RIG = CFG["STEP"], CFG["RIG"]
HOLD = STEP // 4               # frames per leg drawing (3 on threes, 4 for 16-frame steps)
N = 72
HB = 928.0
BOB = 1.5 / 100 * HB           # px amplitude (3 % h p-p)
HORIZON = 500.0
PIV = (950.0, 955.0)
SY_MIN, SY_MAX = 0.92, 1.12      # allowed leg y-stretch per drawing (relative to the walk-away scale)
EXPOSE = 24.0                     # px of the extended (repeated) thigh top allowed to show under our hem
TUCK = 6.0                      # px: the drawing's hem sits this far above ours (hidden under our shorts)
FIRST_PIN = (912.0, 959.0)      # his left (back) sole at frame 1, where S1-02i has it
J = json.load(open(CUT + "/legs_v2.json"))
OUR_HEM, OUR_CX = J["our_hem"], 948.0
# Panel order. PHYSICS.md: at contact the back shoe is flat, at down its heel rises and the sole tips toward us,
# at passing the full sole shows. The panels have that backwards for 1/2 and 5/6 (sole, then flat, then sole:
# a flicker), so panel 2 plays as contact and panel 1 as down (same for 6 and 5).
ORDER = [2, 1, 3, 4, 6, 5, 7, 8]
STANCE_AT = ["R", "R", "R", "R", "L", "L", "L", "L"]     # by position in the cycle
CONTACT_BACK = {0: "L", 4: "R"}                          # contact positions: the back foot stays pinned


def table(t, vals):
    """Step A values at in-step times 0, 1/4, 2/4, 3/4, 1 (of STEP); step B = -A; Catmull-Rom."""
    c = (t / STEP) % 2.0
    sign = 1.0
    if c >= 1:
        c -= 1; sign = -1.0
    x = c * 4
    i = min(int(x), 3); u = x - i
    p = [vals[i - 1] if i > 0 else -vals[3], vals[i], vals[i + 1], vals[i + 2] if i + 2 <= 4 else -vals[1]]
    return sign * 0.5 * (2 * p[1] + (-p[0] + p[2]) * u + (2 * p[0] - 5 * p[1] + 4 * p[2] - p[3]) * u * u
                         + (-p[0] + 3 * p[1] - 3 * p[2] + p[3]) * u ** 3)


def body(t):
    ts = t % STEP
    hip = table(t, [0, 4.0, 3.0, 1.0, 0])
    # PHYSICS.md: lowest at contact (double support), highest at passing
    return dict(up=-BOB * math.cos(2 * math.pi * ts / STEP), hip=hip, sh=-hip * 0.75)


def plan(drift, cap=True):
    steps, pin, err = [], None, []
    for f in range(1, N + 1, RIG):
        t = f - 1
        pos = int(t // HOLD) % 8
        pose = ORDER[pos]
        P = J["poses"][str(pose)]
        rise = drift * t
        s = 1 - rise / (PIV[1] - HORIZON)
        b = body(t)
        b0 = body(0)
        bob = b["up"] - b0["up"]
        hem_y = PIV[1] - rise - (PIV[1] - (OUR_HEM - bob)) * s
        target = hem_y - TUCK
        sxo = s
        first_in_pose = t % HOLD == 0 and (t // HOLD) % 4 == 0
        if pos in CONTACT_BACK:
            side = CONTACT_BACK[pos]
            if pin is None:
                pin = FIRST_PIN
            anchor = pin
        else:
            side = STANCE_AT[pos]
            anchor = pin
        fx, fy = P["feet"][side]
        syo = (anchor[1] - target) / (fy - P["hem"])
        # cap the leg stretch; beyond it the body follows the drawing (its hem moves to meet the legs)
        k = min(max(syo / s, SY_MIN), SY_MAX) if cap else syo / s
        if k != syo / s:
            syo = k * s
            drawn_hem = anchor[1] - syo * (fy - P["hem"])
            gap = drawn_hem - target  # > 0: the drawing's hem is below ours, its extended thigh top shows
            if gap > EXPOSE:          # only beyond EXPOSE px does the body dip to meet the legs
                bob -= (gap - EXPOSE) / s
                target = drawn_hem - EXPOSE
        left = anchor[0] - fx * sxo
        top = anchor[1] - fy * syo
        if pos in CONTACT_BACK:
            # contact: x centres the drawing on our shorts (no sway at contact, no sideways creep step to step);
            # y keeps the back foot on its floor line
            our_cx_s = PIV[0] + (OUR_CX - PIV[0]) * s
            left = our_cx_s - P["centre"] * sxo
            anchor = (left + fx * sxo, anchor[1])
            if t == 0:
                pin = anchor
        # the front foot at a contact pose becomes the next pin (set once, at the pose's last rig step)
        if pos in CONTACT_BACK:
            other = "R" if side == "L" else "L"
            ox, oy = P["feet"][other]
            new_pin = (left + ox * sxo, top + oy * syo)
            if (t + RIG) // HOLD != t // HOLD:  # last rig step of the contact pose
                pin = new_pin
        cx = left + P["centre"] * sxo
        our_cx = PIV[0] + (OUR_CX - PIV[0]) * s
        steps.append(dict(f=f, pose=pose, s=s, rise=rise, bob=bob, hip=b["hip"] - b0["hip"], sh=b["sh"] - b0["sh"],
                          sway=(cx - our_cx) / s, leg_left=left, leg_top=top, leg_sx=sxo, leg_sy=syo,
                          pin=list(anchor), pin_side=side))
        err.append(syo / s)
    return steps, np.array(err)


best = None
for d in np.arange(0.0, 4.01, 0.05):
    st, e = plan(d, cap=False)  # pick the drift on the raw drawings, then apply the stretch cap
    score = e.std()
    if best is None or score < best[0]:
        best = (score, d)
drift = best[1]
steps, e = plan(drift)
json.dump(dict(mode=MODE, STEP=STEP, RIG=RIG, HOLD=HOLD, drift=drift, steps=steps), open(CUT + "/plan_%s.json" % MODE, "w"), indent=1)
print("mode", MODE, "drift px/frame", round(drift, 2), "| leg y-scale / s: mean %.3f min %.3f max %.3f" % (e.mean(), e.min(), e.max()))
print("bob px range", round(min(x["bob"] for x in steps), 1), round(max(x["bob"] for x in steps), 1))
print("final scale", round(steps[-1]["s"], 3), "rise px", round(steps[-1]["rise"], 1))
print("sway px range", round(min(x["sway"] for x in steps), 1), round(max(x["sway"] for x in steps), 1))
for x in steps[:10]:
    print(x["f"], x["pose"], x["pin_side"], [round(v, 1) for v in x["pin"]], "sy/s %.3f" % (x["leg_sy"] / x["s"]), "sway %.1f" % x["sway"])
