"""Step 3: the side walk, planned in 2D (pure numpy, no Blender): every frame's hip, foot pivots, analytic 2-bone
leg IK (knee always forward), arms, torso, head and baked hair springs.

Run: python3 tools/03_plan.py   (from lab/blender-walk/)   ->  parts/plan.json  + prints the self-check numbers

Frame: source pixels, Y UP (Y = 1536 - y_src), x = walking direction (picture right). World is fixed: the floor
does not move; the hip walks at constant speed v and the camera follows the hip x exactly. A planted foot
therefore has a constant world position = zero slide against the background.
Angles: CCW in the picture, degrees. Each bone gets dA = (world angle now) - (world angle in the drawing).
"""
import json, math
import numpy as np

M = json.load(open("parts/parts.json"))
PV = {k: np.array([v[0], 1536.0 - v[1]]) for k, v in M["pivots"].items()}
HPX = M["height_px"]
FLOOR = {"near": 1536.0 - M["floor"]["near"], "far": 1536.0 - M["floor"]["far"]}

# ---------------- tunables ----------------
T = dict(
    fps=24, step=12, frames=96, preroll=48,
    L=0.31 * HPX,          # step length (heel to heel): 0.72 x hip height (short anime legs, hip at 0.43 h)
    front=0.47,            # at heel strike the hip is this fraction of L behind the striking heel
    stance_flex=((0.0, 3.0), (0.12, 20.0), (0.30, 6.0), (0.42, 3.0), (0.60, 40.0)),  # stance knee flex targets (Perry)
    heel_strike=17.0,      # toes up at contact (deg)
    p_flat=0.13, p_heeloff=0.36, p_toeoff=0.60,  # gait phases (fraction of 24-frame cycle)
    toe_off=-34.0,         # foot angle at toe-off (heel up)
    lift=0.036 * HPX,      # swing ankle lift above the straight line
    arm_mean=2.0, arm_amp=17.0, elbow_mean=13.0, elbow_amp=10.0, elbow_lag=2.0,
    lean=-2.5,             # chest lean forward (negative = CW = top moves forward)
    hair=dict(back=(3.0, 0.32, 1.0), top=(3.6, 0.38, 0.8), front=(3.3, 0.40, 0.7)),  # Hz, damping ratio, gain
)
S_NEAR = 1  # near (his left) heel strike frame; far strikes 12 later

d2r = math.radians


def rot(v, deg):
    c, s = math.cos(d2r(deg)), math.sin(d2r(deg))
    return np.array([c * v[0] - s * v[1], s * v[0] + c * v[1]])


def ang(v):
    return math.degrees(math.atan2(v[1], v[0]))


def smooth(t):
    t = min(max(t, 0.0), 1.0)
    return t * t * (3 - 2 * t)


# ---------------- leg geometry from the drawing ----------------
LEG = {}
for s in ("near", "far"):
    # the far foot stands 28 px higher (depth seen from slightly above), so its hip joint does too
    hip, knee, ank = PV["hip" if s == "near" else "far_hip"], PV[s + "_knee"], PV[s + "_ankle"]
    heel, ball, toe = PV[s + "_heel"], PV[s + "_ball"], PV[s + "_toe"]
    LEG[s] = dict(T=np.linalg.norm(knee - hip), S=np.linalg.norm(ank - knee),
                  a_thigh=ang(knee - hip), a_shin=ang(ank - knee), a_foot=ang(ball - heel), a_toe=ang(toe - ball),
                  hip_off=hip - PV["hip"], ank_h=ank - heel, ball_h=ball - heel, toe_h=toe - heel, floor=FLOOR[s])
L = T["L"]; v = L / T["step"]


def foot_pose(s, f):
    """World heel point and foot angle (deg, + = toes up) of leg s at frame f (float)."""
    g = LEG[s]
    s0 = S_NEAR + (0 if s == "near" else T["step"])
    u = (f - s0) / 24.0
    k = math.floor(u); p = u - k
    X0 = PV["hip"][0] + T["front"] * L  # near strike heel x at frame S_NEAR (hip x = rest x then)
    Sk = X0 + (s0 - S_NEAR) * v + k * 2 * L
    fl = g["floor"]

    def heel_from_ball(bx, th):
        return np.array([bx, fl]) - rot(g["ball_h"], th) + np.array([0, 0])

    if p < T["p_flat"]:
        th = T["heel_strike"] * (1 - smooth(p / T["p_flat"])) ** 1.0
        return np.array([Sk, fl]), th, "heel"
    if p < T["p_heeloff"]:
        return np.array([Sk, fl]), 0.0, "flat"
    bx = Sk + g["ball_h"][0]
    if p < T["p_toeoff"]:
        t = (p - T["p_heeloff"]) / (T["p_toeoff"] - T["p_heeloff"])
        th = T["toe_off"] * t ** 1.5
        return heel_from_ball(bx, th), th, "ball"
    # swing: from the toe-off ankle to the next strike's ankle
    t = (p - T["p_toeoff"]) / (1 - T["p_toeoff"])
    h0 = heel_from_ball(bx, T["toe_off"]); a0 = h0 + rot(g["ank_h"], T["toe_off"])
    h1 = np.array([Sk + 2 * L, fl]); a1 = h1 + rot(g["ank_h"], T["heel_strike"])
    sx = 0.5 - 0.5 * math.cos(math.pi * t)
    sx = 0.65 * sx + 0.35 * t  # not too slow at the ends
    ax = a0[0] + (a1[0] - a0[0]) * sx
    ay = a0[1] + (a1[1] - a0[1]) * t + T["lift"] * math.sin(math.pi * t ** 0.75)
    th = T["toe_off"] + (T["heel_strike"] - T["toe_off"]) * smooth(t) ** 1.3  # toe stays down through passing
    heel = np.array([ax, ay]) - rot(g["ank_h"], th)
    return heel, th, "swing"


def toe_world(s, f, th, phase):
    """Toe segment world delta (deg): flat on the floor while the foot rolls over the ball."""
    if phase == "ball":
        return 0.0
    if phase == "swing":
        s0 = S_NEAR + (0 if s == "near" else T["step"])
        p = ((f - s0) / 24.0) % 1
        t = (p - T["p_toeoff"]) / (1 - T["p_toeoff"])
        return th * smooth(t / 0.35)
    return th


def flex_target(p):
    pts = T["stance_flex"]
    for (p0, a0), (p1, a1) in zip(pts, pts[1:]):
        if p0 <= p <= p1:
            return a0 + (a1 - a0) * smooth((p - p0) / (p1 - p0))
    return pts[-1][1]


def hip_x(f):
    return PV["hip"][0] + v * (f - S_NEAR)


def hip_y_raw(f):
    """Highest hip that every grounded leg (and the landing swing leg) reaches with its target knee flex."""
    best = 1e9
    for s in ("near", "far"):
        heel, th, ph = foot_pose(s, f)
        g = LEG[s]
        s0 = S_NEAR + (0 if s == "near" else T["step"])
        p = ((f - s0) / 24.0) % 1
        if ph == "swing":
            if p < 0.93:
                continue
            fl = math.radians(3.0)
        else:
            fl = math.radians(flex_target(p))
        R = math.sqrt(g["T"] ** 2 + g["S"] ** 2 + 2 * g["T"] * g["S"] * math.cos(fl))
        a = heel + rot(g["ank_h"], th)
        dx = hip_x(f) - a[0]
        best = min(best, a[1] + math.sqrt(max(R * R - dx * dx, 0)) - g["hip_off"][1])
    return best


# smooth periodic hip height: least-squares fit of harmonics 1..4 of the 24-frame cycle to the leg limit,
# then lowered until it is under the limit everywhere (so the legs always reach, and the bob has no kinks)
_FS = np.arange(0, 24, 0.1)
_RAW = np.array([hip_y_raw(S_NEAR + 24 + t) for t in _FS])
_B = np.stack([np.ones_like(_FS)] + [fn(2 * np.pi * k * _FS / 24) for k in (2, 4, 6, 8, 10) for fn in (np.cos, np.sin)], 1)
_C = np.linalg.lstsq(_B, _RAW, rcond=None)[0]
_C[0] -= (_B @ _C - _RAW).max() + 0.5


def hip_y(f):
    t = (f - S_NEAR) % 24
    bvec = [1.0] + [fn(2 * np.pi * k * t / 24) for k in (2, 4, 6, 8, 10) for fn in (np.cos, np.sin)]
    return float(np.dot(bvec, _C))


Y_MEAN = float(np.mean([hip_y(f) for f in range(S_NEAR, S_NEAR + 24)]))


def bob(f):
    return hip_y(f) - Y_MEAN


def ik(hip, a, s):
    g = LEG[s]
    d = np.linalg.norm(a - hip)
    dd = min(d, g["T"] + g["S"] - 1e-3)
    cosa = (g["T"] ** 2 + dd * dd - g["S"] ** 2) / (2 * g["T"] * dd)
    al = math.degrees(math.acos(max(-1, min(1, cosa))))
    u = (a - hip) / d
    knee = hip + g["T"] * rot(u, al)  # CCW from the hip-ankle line = knee forward (+x)
    ankle = knee + g["S"] * (a - knee) / np.linalg.norm(a - knee)
    return knee, ankle, d / (g["T"] + g["S"])


def arm(side, f):
    peak = S_NEAR + 3 + (T["step"] if side == "near" else 0)  # near arm forward when the far leg strikes (+3 = down)
    up = T["arm_mean"] + T["arm_amp"] * math.cos(2 * math.pi * (f - peak) / 24)
    fl = T["elbow_mean"] + T["elbow_amp"] * math.cos(2 * math.pi * (f - peak - T["elbow_lag"]) / 24)
    return up, up + max(fl, 1.0)


def rest_fwd(a, b):  # forward angle from straight down of the drawn segment a->b
    d = PV[b] - PV[a]
    return math.degrees(math.atan2(d[0], -d[1]))


ARM_REST = {s: (rest_fwd(s + "_shoulder", s + "_elbow"), rest_fwd(s + "_elbow", s + "_wrist")) for s in ("near", "far")}


def frame(f):
    out = {"f": f}
    hip = np.array([hip_x(f), Y_MEAN + bob(f)])
    out["root"] = (hip - PV["hip"]).tolist()
    ph_step = 2 * math.pi * (f - S_NEAR) / T["step"]
    pel = 0.8 * math.cos(ph_step)  # pelvis tilts a hair forward at contact
    chest = T["lean"] - 1.0 * math.cos(ph_step - 0.8)
    head = -0.85 * chest - 0.6 * math.cos(2 * math.pi * (f - S_NEAR - 4) / T["step"])  # level, nods 1 frame late
    W = {"pelvis": pel, "spine": pel * 0.5 + chest * 0.4, "chest": chest, "neck": chest + head * 0.4, "head": chest + head}
    for s in ("near", "far"):
        heel, th, phase = foot_pose(s, f)
        g = LEG[s]
        a = heel + rot(g["ank_h"], th)
        hj = hip + g["hip_off"]
        knee, ankle, r = ik(hj, a, s)
        W[s + "_thigh"] = ang(knee - hj) - g["a_thigh"]
        W[s + "_shin"] = ang(ankle - knee) - g["a_shin"]
        W[s + "_foot"] = th
        W[s + "_toe"] = toe_world(s, f, th, phase)
        out[s] = dict(phase=phase, heel=heel.tolist(), ankle=a.tolist(), knee=knee.tolist(), reach=r,
                      knee_flex=(ang(knee - hj) - ang(ankle - knee)),
                      ball=(heel + rot(g["ball_h"], th)).tolist(),
                      toe=(heel + rot(g["ball_h"], th) + rot(g["toe_h"] - g["ball_h"], W[s + "_toe"])).tolist())
        up, fo = arm(s, f)
        W[s + "_upperarm"] = W["chest"] + (up - ARM_REST[s][0])  # forward = CCW for a hanging bone
        W[s + "_forearm"] = W["chest"] + (fo - ARM_REST[s][1])
        out[s]["arm"] = (up, fo)
    out["world"] = W
    out["head_pos"] = (hip + rot(PV["head_centre"] - PV["hip"], W["head"])).tolist()
    return out


frames = [frame(f) for f in range(S_NEAR - T["preroll"], S_NEAR + T["frames"])]

# ---------------- hair: damped rotational springs driven by the head's acceleration ----------------
dt = 1.0 / T["fps"]
P = np.array([fr["head_pos"] for fr in frames])
acc = np.zeros_like(P)
acc[1:-1] = (P[2:] - 2 * P[1:-1] + P[:-2]) / dt ** 2
for name, (hz, zeta, gain) in T["hair"].items():
    r = PV["hair_" + name] - PV["head_centre"]
    r = r / np.linalg.norm(r) * 90.0  # lever ~ clump length
    w = 2 * math.pi * hz
    phi, om = 0.0, 0.0
    sub = 8
    for i, fr in enumerate(frames):
        a = acc[i]
        torque = (r[0] * (-a[1]) - r[1] * (-a[0])) / (r @ r)  # inertial force -a on the tip
        for _ in range(sub):
            h = dt / sub
            om += (-w * w * phi - 2 * zeta * w * om + gain * torque) * h
            phi += om * h
        fr["world"]["hair_" + name] = fr["world"]["head"] + math.degrees(phi)
        fr.setdefault("hair_dbg", {})[name] = math.degrees(phi)

frames = [fr for fr in frames if fr["f"] >= S_NEAR]
json.dump({"T": {k: v for k, v in T.items()}, "v": v, "S_NEAR": S_NEAR, "Y_MEAN": Y_MEAN, "frames": frames,
           "leg": {s: {k: (x.tolist() if isinstance(x, np.ndarray) else x) for k, x in g.items()} for s, g in LEG.items()}},
          open("parts/plan.json", "w"), indent=0)

# ---------------- self-check (plan level) ----------------
print("step L %.0f px (%.3f h), speed v %.2f px/frame, hip mean height %.0f (rest %.0f)" % (L, L / HPX, v, Y_MEAN, PV["hip"][1]))
print("frame  near(ph knee reach)   far(ph knee reach)   arms near/far   hair back")
for fr in frames[:25]:
    n, fa = fr["near"], fr["far"]
    print("%3d  %-5s %5.1f %.3f   %-5s %5.1f %.3f   %5.1f/%5.1f   %5.1f  bob %5.1f" % (
        fr["f"], n["phase"], n["knee_flex"], n["reach"], fa["phase"], fa["knee_flex"], fa["reach"],
        n["arm"][0], fa["arm"][0], fr["hair_dbg"]["back"], fr["root"][1]))
kf = [fr[s]["knee_flex"] for fr in frames for s in ("near", "far")]
print("knee flex range %.1f .. %.1f deg (must be >= 0: forward only)" % (min(kf), max(kf)))
ys = [fr["root"][1] for fr in frames]
print("bob %.1f px peak to peak = %.2f%% h" % (max(ys) - min(ys), 100 * (max(ys) - min(ys)) / HPX))
toe_clear = min(min(fr[s]["toe"][1], fr[s]["heel"][1]) - LEG[s]["floor"] for fr in frames for s in ("near", "far") if fr[s]["phase"] == "swing")
print("swing clearance (lowest toe/heel above floor) %.1f px" % toe_clear)
slide = 0
for s in ("near", "far"):
    for key, ph in (("heel", ("heel", "flat")), ("ball", ("flat", "ball"))):
        run = []
        for fr in frames:
            if fr[s]["phase"] in ph:
                run.append(fr[s][key][0])
            elif run:
                slide = max(slide, max(run) - min(run)); run = []
print("planned stance pivot slide %.3f px" % slide)
