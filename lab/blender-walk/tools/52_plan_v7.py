"""side_v7 step 3 (= 45_plan_v6.py on parts7, sleeves follow the arm at 0.85 with about 1 frame of lag so the cuff tilts with the arm). side_v6 step 3 (from 35_plan_v5.py): v5 plus (1) shorts tubes follow their thighs closely (0.88 of the thigh's
angle from vertical, about 1 frame of lag, hem square to the thigh), (2) arms: shoulder +18 forward / -14 back on
the near arm; the far arm swings forward only +3 so it stays hidden behind the body (8 left a fingertip sliver at the hip);
elbow 12 at the back to 26 at the front; the hand drags 2 frames at the wrist.
v5 notes (from 26_plan_v4.py): v4 legs plus (a) the stance knee holds straight to the spec frame (hip
kept within 1 px of the leg limit, smoothing may not pull it lower), (b) heel-off to toe-tip blended over 3 frames
(no sole jump), (c) arms: extreme at contact, +-22 deg, elbow bends more on the forward swing, hand drags 2 frames.
v4 notes: (from 03_plan.py): the side walk, planned in 2D (pure numpy, no Blender): every frame's hip, foot pivots, analytic 2-bone
leg IK (knee always forward), arms, torso, head and baked hair springs.

Run: python3 tools/52_plan_v7.py   (from lab/blender-walk/)   ->  parts7/plan.json  + prints the self-check numbers

Frame: source pixels, Y UP (Y = 1536 - y_src), x = walking direction (picture right). World is fixed: the floor
does not move; the hip walks at constant speed v and the camera follows the hip x exactly. A planted foot
therefore has a constant world position = zero slide against the background.
Angles: CCW in the picture, degrees. Each bone gets dA = (world angle now) - (world angle in the drawing).
"""
import json, math
import numpy as np

M = json.load(open("parts7/parts.json"))
CL = M["cloth_limits"]
PV = {k: np.array([v[0], 1536.0 - v[1]]) for k, v in M["pivots"].items()}
HPX = M["height_px"]
FLOOR = {"near": 1536.0 - M["floor"]["near"], "far": 1536.0 - M["floor"]["far"]}

# ---------------- tunables ----------------
T = dict(
    fps=24, step=12, frames=96, preroll=48,
    L=float(__import__("os").environ.get("STRIDE", "0.34")) * HPX,          # step length (heel to heel): v2 0.34 h (= 0.79 x hip height). 0.38 h tested: 72 px bob, too much for his short legs
    front=0.38,            # v4 (LEG_SPEC R3): strike heel 0.38 of a step ahead of the hip (v2 0.47)
    stance_flex=((0.0, 3.0), (0.12, 20.0), (0.30, 6.0), (0.42, 3.0), (0.60, 40.0)),  # stance knee flex targets (Perry)
    heel_strike=17.0,      # toes up at contact (deg)
    p_flat=0.13, p_heeloff=0.30, p_toeoff=0.60,  # gait phases (fraction of 24-frame cycle)
    toe_off=-45.0,         # foot angle at toe-off (heel up): v2 bigger push-off
    dorsi=0.0,             # v4: unused (swing foot from the LEG_SPEC clearance table)
    surge=0.06,            # hip speed +-6 %: fastest at double support, slowest at midstance
    bob_flex=3.0,          # stance knee flex (deg) used for the bob limit: near-straight stance legs
    lift=0.0,              # v4: unused
    arm_mean=2.0, arm_amp=22.0, elbow_mean=12.0, elbow_amp=16.0, elbow_lag=2.0,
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


# ======================= v4 legs: LEG_SPEC (blender-experiments/learning/side-walk-legs) =======================
# Cycle frame i = 0..23 per leg (0 = its heel strike; leg B = leg A shifted 12). Phases:
#   heel i 0-1 (heel pivot, sole 18, 7), flat i 2-7, ball i 8-12 (heel peels about the ball, toes flat),
#   toe i 13-15 (pivot on the toe tip, toes bent, toe-off on i 15), swing i 16-23 (world ankle path).
# Hip from the legs (R15): each frame as high as the loaded legs allow with their target knees, lowered before
# each strike so the straight swing leg reaches, light 3-tap smoothing, never above full reach.
SOLE_ST = [18.0, 7.0, 0, 0, 0, 0, 0, 0, -3.0, -7.0, -11.0, -15.0, -19.0, -30.0, -45.0, -60.0]  # 12..15 solved below
KT = [2, 14, 18, 20, 12, 7, 5, 4, 4, 4, 6, 8, 10]          # knee targets of a loaded leg, i 0..12
KNEE_PRE = {12: 26.0, 13: 31.0, 14: 38.0, 15: 45.0}         # trailing knee from the other contact to toe-off
# swing (i: sole, reference point, height in % of leg length above the floor)
SWING = {16: (-45, "heel", 27.0), 17: (-32, "heel", 22.0), 18: (-18, "heel", 14.0), 19: (-6, "toe", 2.0),
         20: (5, "heel", 3.0), 21: (12, "heel", 2.2), 22: (17, "heel", 1.2), 23: (18, "heel", 0.4)}
SOLE = {sd: list(SOLE_ST) for sd in ("near", "far")}
TOEBEND = float(__import__("os").environ.get("TOEBEND", "0.3"))  # 0.3: the solved heel peel lands near the spec (-22..-50)
LEGLEN = {sd: float(PV["hip" if sd == "near" else "far_hip"][1] - LEG[sd]["floor"]) for sd in ("near", "far")}  # 634 px both


def cyc(s, f):
    s0 = S_NEAR + (0 if s == "near" else T["step"])
    k, i = divmod(int(round(f - s0)), 24)
    Sk = PV["hip"][0] + T["front"] * L + (s0 - S_NEAR) * v + k * 2 * L
    return i, Sk


def stance(s, i, Sk):
    """Heel point, sole angle, toe world angle, phase for stance frame i (0..15)."""
    g = LEG[s]; fl = g["floor"]; sole = SOLE[s][i]
    if i <= 1:
        return np.array([Sk, fl]), sole, sole, "heel"
    if i <= 7:
        return np.array([Sk, fl]), 0.0, 0.0, "flat"
    if i <= 11:
        ball = np.array([Sk + g["ball_h"][0], fl])
        return ball - rot(g["ball_h"], sole), sole, 0.0, "ball"
    # v5: the pivot moves from the ball to the toe tip over frames 12..14 (no jump): toe segment angle blends in
    ta = (1 - TOEBEND) * sole * {12: 0.3, 13: 0.65}.get(i, 1.0)
    tip = np.array([Sk + g["toe_h"][0], fl])
    ball = tip - rot(g["toe_h"] - g["ball_h"], ta)
    return ball - rot(g["ball_h"], sole), sole, ta, "toe"


def swing(s, i, Sk):
    g = LEG[s]; fl = g["floor"]
    h15, s15, t15, _ = stance(s, 15, Sk)
    a0 = h15 + rot(g["ank_h"], s15)
    a1 = np.array([Sk + 2 * L, fl]) + rot(g["ank_h"], SOLE[s][0])
    t = (i - 15) / 9.0
    pr = 0.6 * (0.5 - 0.5 * math.cos(math.pi * t ** 0.7)) + 0.4 * t ** 1.1
    sole, ref, pct = SWING[i]
    h = pct * LEGLEN[s] / 100.0
    if ref == "heel":
        hy = fl + h
    else:
        hy = fl + h - rot(g["toe_h"], sole)[1]
    ax = a0[0] + (a1[0] - a0[0]) * pr
    heel = np.array([ax, hy + rot(g["ank_h"], sole)[1]]) - rot(g["ank_h"], sole)
    heel[1] = hy
    heel[0] = ax - rot(g["ank_h"], sole)[0]
    rel0 = t15 - s15                                            # toes still bent at toe-off: they straighten
    toe = sole + rel0 * {16: 0.45, 17: 0.15}.get(i, 0.0)
    return heel, float(sole), float(toe), "swing"


def foot_state(s, f):
    i, Sk = cyc(s, f)
    return (stance(s, i, Sk) if i <= 15 else swing(s, i, Sk)) + (i,)


def foot_pose(s, f):
    heel, sole, toe, ph, i = foot_state(s, f)
    return heel, sole, ph


def toe_world(s, f, th, phase):
    return foot_state(s, f)[2]


def cam_x(f):
    return PV["hip"][0] + v * (f - S_NEAR)


def hip_x(f):
    """Speed surges: fastest at double support (contact), slowest at midstance. Mean speed v."""
    return cam_x(f) + v * T["surge"] * T["step"] / (2 * math.pi) * math.sin(2 * math.pi * (f - S_NEAR) / T["step"])


def reach_height(s, f, knee_deg):
    """Hip height (world, root pivot) at which leg s reaches its ankle at frame f with this knee flex."""
    g = LEG[s]
    heel, sole, ph = foot_pose(s, f)
    a = heel + rot(g["ank_h"], sole)
    R = math.sqrt(g["T"] ** 2 + g["S"] ** 2 + 2 * g["T"] * g["S"] * math.cos(math.radians(knee_deg)))
    dx = hip_x(f) - a[0]
    return a[1] + math.sqrt(max(R * R - dx * dx, 0)) - g["hip_off"][1]


CYC = [S_NEAR + 24 + c for c in range(24)]                      # one cycle of frames, c = 0..23


def solve_hip():
    lim, full = [], []
    for f in CYC:
        best, top = 1e9, 1e9
        for s in ("near", "far"):
            i = cyc(s, f)[0]
            if i <= 12:
                best = min(best, reach_height(s, f, KT[i]))
            if i >= 21:                                         # landing: the swing leg reaches nearly straight
                best = min(best, reach_height(s, f, 3.0))
            if i <= 15 or i >= 21:
                top = min(top, reach_height(s, f, 2.0))         # never above near-full reach (no knee pop)
        lim.append(best); full.append(top)
    lim = np.array(lim)
    sm_ = 0.25 * np.roll(lim, 1) + 0.5 * lim + 0.25 * np.roll(lim, -1)
    sm_ = np.maximum(sm_, lim - 1.0)                            # v5: smoothing may not sink the stance leg early
    return np.minimum(sm_, np.array(full)), lim


def solve_pre_swing(HIPT):
    """Heel lift on i 12..15 so the trailing knee is 26, 31, 38, 45 (searched on the frame's real hip)."""
    for s in ("near", "far"):
        g = LEG[s]
        for i, target in KNEE_PRE.items():
            f = next(f for f in CYC if cyc(s, f)[0] == i)
            hip = np.array([hip_x(f), HIPT[CYC.index(f)]]) + g["hip_off"]
            best = None
            for s10 in range(-50, -700, -2):
                SOLE[s][i] = s10 / 10.0
                heel, sole, ph = foot_pose(s, f)
                knee, ank, r = ik(hip, heel + rot(g["ank_h"], sole), s)
                kf = ang(knee - hip) - ang(ank - knee)
                if best is None or abs(kf - target) < best[0]:
                    best = (abs(kf - target), s10 / 10.0)
            SOLE[s][i] = best[1]
        # keep the heel peel monotonic
        for i in range(13, 16):
            SOLE[s][i] = min(SOLE[s][i], SOLE[s][i - 1] - 3.0)


ARM_SWING = {"near": (18.0, 14.0), "far": (3.0, 14.0)}   # forward, back; the far arm stays behind the body forward


def arm(side, f):
    """v6: asymmetric swing (ARM_SWING), extreme at the opposite contact; elbow 12 back to 26 front, lagged 2 frames.
    Returns (upper arm, forearm, hand) forward angles from straight down.
    v5: the shoulder's extreme is AT the opposite leg's contact (near arm forward when the far leg strikes).
    Elbow: 12 deg at the back, 28 at the front, and the forearm/hand drags 2 frames behind the upper arm."""
    peak = S_NEAR + (T["step"] if side == "near" else 0)
    af, ab = ARM_SWING[side]

    def sh(ff):
        c = math.cos(2 * math.pi * (ff - peak) / 24)
        return T["arm_mean"] + (af * c if c > 0 else ab * c)
    up = sh(f)
    fwd = 0.5 + 0.5 * math.cos(2 * math.pi * (f - peak - 2) / 24)      # 1 = forward, 2 frames late
    fo = sh(f - 1) + 12.0 + 14.0 * fwd                                # forearm follows 1 frame late, elbow 12..26
    fo_lag = sh(f - 3) + 12.0 + 14.0 * (0.5 + 0.5 * math.cos(2 * math.pi * (f - peak - 4) / 24))
    hand = fo + 0.6 * (fo_lag - fo)                                   # the hand drags 2 frames at the wrist
    return up, fo, hand


def rest_fwd(a, b):  # forward angle from straight down of the drawn segment a->b
    d = PV[b] - PV[a]
    return math.degrees(math.atan2(d[0], -d[1]))


ARM_REST = {s: (rest_fwd(s + "_shoulder", s + "_elbow"), rest_fwd(s + "_elbow", s + "_wrist")) for s in ("near", "far")}

for _it in range(3):                                            # hip <-> heel peel <-> swing landing
    HIPT, HIP_LIM = solve_hip()
    solve_pre_swing(HIPT)
HIPT, HIP_LIM = solve_hip()
Y_MEAN = float(HIPT.mean())


def hip_y(f):
    return float(HIPT[int(round(f - S_NEAR)) % 24])


def bob(f):
    return hip_y(f) - Y_MEAN


def frame(f):
    out = {"f": f}
    hip = np.array([hip_x(f), Y_MEAN + bob(f)])
    out["root"] = (hip - PV["hip"]).tolist()
    out["cam"] = cam_x(f)
    out["hip"] = hip.tolist()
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
        up, fo, hd = arm(s, f)
        W[s + "_upperarm"] = W["chest"] + (up - ARM_REST[s][0])  # forward = CCW for a hanging bone
        W[s + "_forearm"] = W["chest"] + (fo - ARM_REST[s][1])
        W[s + "_hand"] = W["chest"] + (hd - ARM_REST[s][1])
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

# ---------------- cloth: rigid pieces on damped springs (v2) ----------------
SUB = 16


def spring_track(target, hz, zeta, lo=None, hi=None, x0=None):
    """Second-order spring following target[i] (per frame, linearly interpolated inside the frame), clamped to
    [lo[i], hi[i]] (a limb pushing the cloth: position pinned to the bound, velocity = the bound's velocity)."""
    w = 2 * math.pi * hz
    x = target[0] if x0 is None else x0
    vel = 0.0
    out = []
    for i in range(len(target)):
        t0, t1 = target[i - 1] if i else target[0], target[i]
        for k in range(1, SUB + 1):
            u = k / SUB
            tg = t0 + (t1 - t0) * u
            h = dt / SUB
            vel += (-w * w * (x - tg) - 2 * zeta * w * vel) * h
            x += vel * h
            if lo is not None:
                l = lo[i - 1] + (lo[i] - lo[i - 1]) * u if i else lo[0]
                hh = hi[i - 1] + (hi[i] - hi[i - 1]) * u if i else hi[0]
                if x < l:
                    vel = max(vel, (l - x) / h * 0 + ((lo[i] - lo[i - 1]) / dt if i else 0)); x = l
                elif x > hh:
                    vel = min(vel, ((hi[i] - hi[i - 1]) / dt if i else 0)); x = hh
        out.append(x)
    return np.array(out)


CLOTH = dict(tube_ratio=0.88, tube_hz=4.5, tube_zeta=0.7,
             sleeve_ratio=0.85, sleeve_hz=5.0, sleeve_zeta=0.7,
             hem_hz=2.4, hem_zeta=0.30, hem_gain=0.4,
             sole_hang=14.0, sole_hz=4.5, sole_zeta=0.35)
G_PX = 9.81 * HPX / 1.75  # gravity in source px/s^2 (he is 1.75 m)
for s, tube, lim in (("near", "near_tube", CL["near_tube"]), ("far", "far_tube", CL["far_tube"])):
    rel = np.array([fr["world"][s + "_thigh"] - fr["world"]["pelvis"] for fr in frames])
    lo, hi = rel - lim[1], rel - lim[0]  # limb - cloth in [lim0, lim1]  ->  cloth in [rel - lim1, rel - lim0]
    # v6: the tube hangs at 0.88 of the thigh's own angle from vertical (drawn thigh -14.2 / +12.0 deg); the drawn
    # tubes hang at -8 (near) and +10 (far), read from their hems; so the tube's turn from the drawing is:
    th_d = LEG[s]["a_thigh"] + 90.0
    tube_d = {"near": -8.0, "far": 10.0}[s]
    c = spring_track(CLOTH["tube_ratio"] * (rel + th_d) - tube_d, CLOTH["tube_hz"], CLOTH["tube_zeta"], lo, hi)
    for fr, x, r in zip(frames, c, rel):
        fr["world"][tube] = fr["world"]["pelvis"] + float(x)
        fr.setdefault("cloth", {})[tube] = [float(r), float(x)]
for s in ("near", "far"):
    lim = CL[s + "_sleeve"]
    rel = np.array([fr["world"][s + "_upperarm"] - fr["world"]["chest"] for fr in frames])
    lo, hi = rel - lim[1], rel - lim[0]
    c = spring_track(CLOTH["sleeve_ratio"] * rel, CLOTH["sleeve_hz"], CLOTH["sleeve_zeta"], lo, hi)
    for fr, x, r in zip(frames, c, rel):
        fr["world"][s + "_sleeve"] = fr["world"]["chest"] + float(x)
        fr["cloth"][s + "_sleeve"] = [float(r), float(x)]
# shirt hem: a pendulum hanging from the waist, driven by the hip's horizontal acceleration (it lags the surge)
HX = np.array([fr["hip"][0] for fr in frames])
ax = np.zeros_like(HX); ax[1:-1] = (HX[2:] - 2 * HX[1:-1] + HX[:-2]) / dt ** 2
hem_t = -np.degrees(np.arctan(ax / G_PX)) * CLOTH["hem_gain"]
hem = spring_track(hem_t, CLOTH["hem_hz"], CLOTH["hem_zeta"])
for fr, x in zip(frames, hem):
    fr["world"]["hem"] = fr["world"]["pelvis"] + float(x)
    fr["cloth"]["hem"] = float(x)

# flip-flop soles: pivot at the ball (toe post). Flat stance: sole = foot. Heel-off: the sole stays flat on the
# floor (heel lifts off it). Swing: it hangs off the heel, springing toward sole_hang deg below the foot, never
# through the floor.
for s in ("near", "far"):
    g = LEG[s]
    fl = g["floor"]
    hb, tb = -g["ball_h"], g["toe_h"] - g["ball_h"]  # heel end / toe end from the ball, at rest (on the floor)
    w = 2 * math.pi * CLOTH["sole_hz"]; z = CLOTH["sole_zeta"]
    gap, vel = 0.0, 0.0
    prev_ph = None
    for fr in frames:
        ph = fr[s]["phase"]; th = fr["world"][s + "_foot"]
        ball = np.array(fr[s]["ball"])
        if ph in ("heel", "flat"):
            gap, vel = 0.0, 0.0
        elif ph == "ball":
            gap, vel = -th, 0.0
        elif ph == "toe":  # on the toe tip: the sole's front end stays on the floor, its back lifts with the ball
            hball = max(ball[1] - fl, 0.0)
            phi = -math.degrees(math.asin(min(hball / np.linalg.norm(tb), 1.0)))
            gap, vel = phi - th, 0.0
        else:
            for _ in range(SUB):
                h = dt / SUB
                vel += (-w * w * (gap - CLOTH["sole_hang"]) - 2 * z * w * vel) * h
                gap += vel * h
            # floor: heel end and toe end of the sole stay at or above the floor
            for _ in range(40):
                phi = th + gap
                he = ball + rot(hb, phi); te = ball + rot(tb, phi)
                if he[1] < fl - 0.01:
                    gap -= 0.25; vel = min(vel, 0)
                elif te[1] < fl - 0.01:
                    gap += 0.25; vel = max(vel, 0)
                else:
                    break
        fr["world"][s + "_sole"] = th + gap
        fr["cloth"][s + "_sole"] = float(gap)
        prev_ph = ph

frames = [fr for fr in frames if fr["f"] >= S_NEAR]
json.dump({"T": {k: v for k, v in T.items()}, "CLOTH": CLOTH, "HIP": HIPT.tolist(), "SOLE": SOLE, "v": v, "S_NEAR": S_NEAR, "Y_MEAN": Y_MEAN, "frames": frames,
           "leg": {s: {k: (x.tolist() if isinstance(x, np.ndarray) else x) for k, x in g.items()} for s, g in LEG.items()}},
          open("parts7/plan.json", "w"), indent=0)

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

# ---------------- v2 numbers ----------------
F = frames[:24]
print("hip above floor per cycle frame:", " ".join("%.0f" % (h - 52) for h in HIPT), " bob %.1f px" % (HIPT.max() - HIPT.min()))
print("solved heel peel (i 12..15): near", SOLE["near"][12:], "far", SOLE["far"][12:])
for s in ("near", "far"):
    rows = [fr for fr in frames[:48] if fr[s]["phase"]]
    def at(i):
        return next(fr for fr in frames if foot_state(s, fr["f"])[4] == i)
    kn = [round(at(i)[s]["knee_flex"], 1) for i in range(24)]
    print(s, "knee by cycle frame:", kn)
    g = LEG[s]
    th = [round(ang(np.array(at(i)[s]["knee"]) - (np.array(at(i)["hip"]) + g["hip_off"])) + 90, 1) for i in range(24)]
    print(s, "thigh (deg fwd):  ", th)
    toe = [round(100 * (at(i)[s]["toe"][1] - g["floor"]) / LEGLEN[s], 1) for i in range(24)]
    heel = [round(100 * (at(i)[s]["heel"][1] - g["floor"]) / LEGLEN[s], 1) for i in range(24)]
    print(s, "toe %:", toe); print(s, "heel %:", heel)
    print(s, "front knee at contact %.1f (<= 5), back knee at contact %.1f (<= 26), swing toe max last 4 %.1f %% (<= 11)" % (
        kn[0], kn[12], max(toe[20:24])))
print("hip y per frame:", " ".join("%.0f" % fr["root"][1] for fr in F))
mid = [fr[s]["knee_flex"] for fr in frames for s in ("near", "far")
       if fr[s]["phase"] == "flat" and 0.20 <= (((fr["f"] - S_NEAR - (0 if s == "near" else 12)) / 24) % 1) <= 0.30]
print("stance knee at midstance: %.1f .. %.1f deg" % (min(mid), max(mid)))
st_k = [fr[s]["knee_flex"] for fr in frames for s in ("near", "far") if fr[s]["phase"] in ("heel", "flat", "ball")]
print("stance knee all: %.1f .. %.1f; swing knee max %.1f" % (min(st_k), max(st_k),
      max(fr[s]["knee_flex"] for fr in frames for s in ("near", "far") if fr[s]["phase"] == "swing")))
print("reach max %.4f (must be < 1)" % max(fr[s]["reach"] for fr in frames for s in ("near", "far")))


def lag_ratio(key):
    r = np.array([fr["cloth"][key][0] for fr in frames]); c = np.array([fr["cloth"][key][1] for fr in frames])
    best = max(range(0, 6), key=lambda k: np.corrcoef(r[:len(r) - k], c[k:])[0, 1])
    ratio = (c.max() - c.min()) / max(r.max() - r.min(), 1e-6)
    rel = r - c
    return best, ratio, (r.min(), r.max()), (rel.min(), rel.max())


for key in ("near_tube", "far_tube", "near_sleeve", "far_sleeve"):
    lg, ra, rr, rel = lag_ratio(key)
    print("%-11s lag %d fr, ratio %.2f, limb %.1f..%.1f, limb-cloth %.1f..%.1f (limit %s)" % (key, lg, ra, rr[0], rr[1], rel[0], rel[1], CL[key]))
hm = [fr["cloth"]["hem"] for fr in frames]
print("shirt hem sway %.1f .. %.1f deg" % (min(hm), max(hm)))
for s in ("near", "far"):
    print(s, "sole gap per frame:", " ".join("%.0f" % fr["cloth"][s + "_sole"] for fr in F))
