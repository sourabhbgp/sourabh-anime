"""Step 3 (runs INSIDE Blender, after 02_build.py): key a back-view casual walk on the WalkCutout rig.

Run live:  python3 ~/Desktop/blender-experiments/tools/bl.py tools/cutout/03_animate.py
Numbers: ~/Desktop/blender-experiments/learning/walk-motion/SUMMARY.md (table in section 2).
Timing: 24 fps, 12 frames per step (24 per cycle), 72 frames = 3 cycles.
The drawing (frame 1) is the table's DOWN A pose (his right foot planted, left pushing off), so the
table frame is tau = f + 3. On twos: keys on odd frames only, CONSTANT interpolation (tau 4, 6, 8, 10 ...
hits Down and Up exactly). The hair springs are simulated at 24 fps and sampled on the same frames.
Every value is an offset from its value at frame 1, so frame 1 is the drawing.
Units: screen px (x right, y UP) and degrees. h = body height in px (sole to crown).
"""
import bpy, math
import numpy as np

SC = bpy.data.scenes["WalkCutout"]
RIG = bpy.data.objects["WC_rig"]
N = 72
TAU0 = 3  # tau = f + TAU0
HB = 928.0  # body height px (crown y 30 to sole y 958)
T = dict(
    BOB=1.5,        # % h, lowest at Down (tau 4), highest at Up (tau 10): 3 % peak to peak
    SWAY=0.5,       # % h toward the stance leg, peak at passing
    HIP=4.0,        # deg, swing-side hip drops (peak at Down)
    SHOULDER=3.0,   # deg, shoulders tilt the opposite way
    HEAD_LAG=1, HEAD_AMP=0.8, HEAD_ROLL=-0.5,  # head follows bob 1 frame late at 80 %, roll -50 % of shoulders
    ELBOW_LAG=2,    # frames the elbows trail the shoulders (hands stay in the pockets)
    THIGH_UP=6.0,   # px, shorts hem lifts on the swing side at passing
    STRIDE=6.0,     # px, stance foot slides from +S (front, higher) to -S (behind): kept small (no skating)
    HEEL=0.0,       # px, stance heel rise; 0: a flat drawing has no heel to lift, it only hovered (the sole swap carries heel-off)
    LIFT=30.0,      # px, swing foot lift at passing (table: 0.07 h = 65 px, too much with the full-sole drawing)
    INWARD=3.0,     # px, swing foot passes close behind the stance leg
    SOLE=(12, 20),  # leg-time window (frames after its heel strike) drawn with the push-off (sole) drawing
    DRIFT_SCALE=0.035, DRIFT_UP=12.0,  # walks away: shrink 3.5 %, rise 12 px over the shot
    # hair clumps: (natural Hz, damping ratio, gain); lower Hz = more lag. Crown barely moves.
    HAIR={"hair_n": (2.4, 0.38, 0.55), "hair_L": (2.8, 0.38, 0.45), "hair_R": (3.1, 0.38, 0.45),
          "hair_c": (3.8, 0.40, 0.2)},
    HAIR_ROT=0.35,  # deg of clump rotation per px of sideways lag
)
T.update(globals().get("WALK_TUNE", {}))
U = 0.01


def table(tau, vals):
    """Step A values at tau 1, 4, 7, 10, 13 (periodic; step B = -A). Catmull-Rom through the keys."""
    t = (tau - 1) % 24
    sign = 1.0
    if t >= 12:
        t -= 12
        sign = -1.0
    i = min(int(t // 3), 3)
    u = (t - 3 * i) / 3.0
    p = [vals[i - 1] if i > 0 else -vals[3], vals[i], vals[i + 1], vals[i + 2] if i + 2 <= 4 else -vals[1]]
    v = 0.5 * ((2 * p[1]) + (-p[0] + p[2]) * u + (2 * p[0] - 5 * p[1] + 4 * p[2] - p[3]) * u * u
               + (-p[0] + 3 * p[1] - 3 * p[2] + p[3]) * u ** 3)
    return sign * v


def bob(tau):  # two bobs per cycle: 0 at contact, lowest at Down (4), highest at Up (10)
    t = (tau - 1) % 12
    return -T["BOB"] / 100 * HB * math.cos(2 * math.pi * (t - 3) / 12)


def body(f):
    tau = f + TAU0
    hip = table(tau, [0, T["HIP"], 3, 1, 0])
    return dict(
        up=bob(tau),
        x=table(tau, [0, 0.3, T["SWAY"], 0.3, 0]) / 100 * HB,  # step A: right foot stance -> sway right
        hip=hip,                                   # + = CCW on screen = his left hip down (step A: left leg swings)
        sh=-hip * T["SHOULDER"] / T["HIP"],
    )


def leg(f, side):
    """(dx, up, sole, swing) of the ankle; leg time u = frames since this foot's heel strike."""
    tau = f + TAU0
    u = (tau - (1 if side == "R" else 13)) % 24
    S = T["STRIDE"]
    if u < 12:
        up = S - 2 * S * (u / 12)
        h = min(max((u - 7) / 5, 0), 1)
        up += T["HEEL"] * h * h * (3 - 2 * h)
        dx = 0.0
    else:
        w = (u - 12) / 12
        e = w * w * (3 - 2 * w)
        # toe stays on the floor until leg time 15 (that is how the push-off drawing is drawn), then lifts
        lw = min(max((w - 0.25) / 0.75, 0), 1)
        up = (-S + T["HEEL"]) * (1 - e) + S * e + T["LIFT"] * math.sin(math.pi * lw)
        dx = T["INWARD"] * math.sin(math.pi * w) * (1 if side == "L" else -1)
    sole = T["SOLE"][0] <= u < T["SOLE"][1]
    sw = math.sin(math.pi * (u - 12) / 12) if u >= 12 else 0.0
    return dx, up, sole, sw


def rel(fn, f, *a):
    x, y = fn(f, *a), fn(1, *a)
    return {k: x[k] - y[k] for k in x}


# ---------- hair springs on the head's screen path (24 fps, warm-up cycles) ----------
def head_world(f):
    return np.array([body(f)["x"], body(f - T["HEAD_LAG"])["up"] * T["HEAD_AMP"]])


hair = {}
for name, (hz, zeta, gain) in T["HAIR"].items():
    w = 2 * math.pi * hz
    o = np.zeros(2); v = np.zeros(2); dt = 1 / 24.0
    out = {}
    for f in range(-96, N + 2):
        acc = (head_world(f + 1) - 2 * head_world(f) + head_world(f - 1)) / dt ** 2
        for _ in range(4):
            a = -w * w * o - 2 * zeta * w * v - acc
            v = v + a * dt / 4
            o = o + v * dt / 4
        out[f] = o * gain
    hair[name] = out

pb = RIG.pose.bones
for b in pb:
    b.location = (0, 0, 0); b.rotation_euler = (0, 0, 0); b.scale = (1, 1, 1)
RIG.animation_data_create()
RIG.animation_data.action = None
LIMBS = {"R": (["WC_legR", "WC_footR"], ["WC_legR_push", "WC_footR_sole"]),
         "L": (["WC_legL_plant", "WC_footL_flat"], ["WC_legL", "WC_footL"])}
for sd in LIMBS.values():
    for nm in sd[0] + sd[1]:
        ob = bpy.data.objects[nm]
        if ob.animation_data:
            ob.animation_data.action = None

# the limb drawings were drawn at frame 1: planted = his right leg's pose, push-off = his left leg's pose
REF = {False: leg(1, "R"), True: leg(1, "L")}

for f in range(1, N + 1, 2):
    SC.frame_set(f)
    b = rel(body, f)
    prog = (f - 1) / (N - 1)
    s = 1 - T["DRIFT_SCALE"] * prog
    pb["root"].scale = (s, s, s)
    pb["root"].location = (0, T["DRIFT_UP"] * prog * U, 0)
    pb["body"].location = (b["x"] * U, b["up"] * U, 0)
    pb["hips"].rotation_euler = (0, 0, math.radians(b["hip"]))
    pb["spine"].rotation_euler = (0, 0, math.radians(b["sh"] * 0.5))
    pb["chest"].rotation_euler = (0, 0, math.radians(b["sh"] * 0.5))
    # head: bob 1 frame late at 80 % (an offset from the body, which already carries this frame's bob)
    hl = rel(body, f - T["HEAD_LAG"]); hl1 = rel(body, 1 - T["HEAD_LAG"])
    hy = (T["HEAD_AMP"] * hl["up"] - b["up"]) - T["HEAD_AMP"] * hl1["up"]
    pb["head"].location = (0, hy * U, 0)
    pb["head"].rotation_euler = (0, 0, math.radians(b["sh"] * (T["HEAD_ROLL"] - 1)))  # absolute = -50 % of shoulders
    for name in T["HAIR"]:
        o = hair[name][f] - hair[name][1]
        pb[name].location = (o[0] * U, o[1] * U, 0)
        pb[name].rotation_euler = (0, 0, math.radians(-o[0] * T["HAIR_ROT"]))
    # elbows trail the shoulders: the upper arm keeps the shoulder roll of ELBOW_LAG frames ago
    bl = rel(body, f - T["ELBOW_LAG"]); bl1 = rel(body, 1 - T["ELBOW_LAG"])
    for sd in "LR":
        pb["armup." + sd].rotation_euler = (0, 0, math.radians((bl["sh"] - b["sh"]) - bl1["sh"]))
    for sd in "LR":
        dx, up, sole, sw = leg(f, sd)
        rdx, rup, _, _ = REF[sole]
        if (sd == "L" and not sole) or (sd == "R" and sole):
            rdx = -rdx  # this side shows the mirrored drawing
        pb["foot." + sd].location = ((dx - rdx) * U, (up - rup) * U, 0)
        pb["thigh." + sd].location = (0, T["THIGH_UP"] * (sw - leg(1, sd)[3]) * U, 0)
        plant, push = LIMBS[sd]
        for names, vis in ((plant, not sole), (push, sole)):
            for nm in names:
                ob = bpy.data.objects[nm]
                ob.hide_render = not vis
                ob.hide_viewport = not vis
                ob.keyframe_insert("hide_render", frame=f)
                ob.keyframe_insert("hide_viewport", frame=f)
    for bone in pb:
        bone.keyframe_insert("location", frame=f)
        bone.keyframe_insert("rotation_euler", frame=f)
        bone.keyframe_insert("scale", frame=f)

# on twos: every key CONSTANT (set on the curves; the user preference is not honoured from the MCP timer)
from bpy_extras import anim_utils
for ob in [RIG] + [bpy.data.objects[n] for sd in LIMBS.values() for n in sd[0] + sd[1]]:
    ad_ = ob.animation_data
    if not ad_ or not ad_.action:
        continue
    cb = anim_utils.action_get_channelbag_for_slot(ad_.action, ad_.action_slot)
    for fc in cb.fcurves:
        for k in fc.keyframe_points:
            k.interpolation = "CONSTANT"
        fc.update()
SC.frame_set(1)
rng = {k: [round(float(x), 1) for x in np.ptp(np.array([v[f] for f in range(1, N + 1)]), axis=0)] for k, v in hair.items()}
print("keyed", len(range(1, N + 1, 2)), "drawings; hair clump travel px:", rng,
      "| bob p-p px:", round(2 * T["BOB"] / 100 * HB, 1))
