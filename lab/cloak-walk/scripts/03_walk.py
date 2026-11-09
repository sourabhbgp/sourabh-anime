# Stage 0 walk, with personality dials. In place: each foot is planted and slides back at a constant speed
# (STRIDE / STEP per frame) during stance, then lifts and swings forward. On top: hip drop and bounce, side sway,
# shoulder counter-twist, lean, arm swing with a trailing forearm, head that settles a beat after the body.
# Set W_STYLE before exec: "lead" (his own relaxed walk), "sad", "happy", or "neutral" (the first test).
import bpy, math

STYLES = {
    #            stride step lift  bob   bounce sway  swing fore_lag elbow twist lean  head_dn head_lag toe_out
    "neutral": (0.56, 12, 0.07, 0.025, 0.000, 0.000, 16, 0.00, 12, 5, 3, 0, 0.00, 0),
    "lead":    (0.60, 12, 0.08, 0.030, 0.012, 0.016, 26, 0.07, 18, 9, 5, 2, 0.06, 6),
    "sad":     (0.40, 16, 0.04, 0.012, 0.000, 0.006, 8, 0.03, 10, 3, 12, 22, 0.04, 3),
    "happy":   (0.62, 10, 0.11, 0.040, 0.028, 0.018, 32, 0.08, 28, 11, 2, -4, 0.07, 8),
}
STYLE = globals().get("W_STYLE", "lead")
(STRIDE, STEP, LIFT, BOB, BOUNCE, SWAY, SWING_D, FORE_LAG, ELBOW_D, TWIST_D, LEAN_D, HEAD_D, HEAD_LAG,
 TOE_D) = STYLES[STYLE]
CYCLES = 3
R = math.radians

sc = bpy.data.scenes["WalkTest"]; rig = sc.objects["WalkRig"]; pb = rig.pose.bones
sc.frame_start, sc.frame_end = 1, 1 + 2 * STEP * CYCLES
for s in ("L", "R"):
    pb[f"thigh_parent.{s}"]["IK_FK"] = 0.0
    pb[f"upper_arm_parent.{s}"]["IK_FK"] = 1.0
if rig.animation_data: rig.animation_data.action = None   # NOT animation_data_clear(): that deletes Rigify's drivers (IK/FK switch)
for b in pb:
    b.location = (0, 0, 0); b.rotation_quaternion = (1, 0, 0, 0); b.rotation_euler = (0, 0, 0)

def key(b, path, f): pb[b].keyframe_insert(path, frame=f)
def eul(b, xyz): pb[b].rotation_mode = "XYZ"; pb[b].rotation_euler = xyz

def foot_pose(phase):
    """phase 0..1 over one cycle; 0 = heel contact in front. Returns (y, z, heel_roll_deg)."""
    half = STRIDE / 2
    if phase < 0.5:                      # stance: planted, slides back at constant speed
        u = phase / 0.5
        roll = 14 * max(0, 1 - u * 6) - 28 * max(0, (u - 0.75) / 0.25)
        return -half + STRIDE * u, 0.0, roll
    u = (phase - 0.5) / 0.5              # swing
    y = half - STRIDE * (0.5 - 0.5 * math.cos(math.pi * u))
    z = LIFT * math.sin(math.pi * u) ** 1.2
    return y, z, -28 * (1 - u) ** 2 + 10 * u ** 3

def body_z(ph):
    """ph 0..1 per step: 0 contact, .25 down (lowest), .5 passing, .75 up (highest, + bounce)."""
    return -BOB * 0.5 * math.cos(2 * math.pi * (ph - 0.25)) - BOB * 0.3 + BOUNCE * max(0, math.sin(2 * math.pi * (ph - 0.5))) ** 2

for f in range(sc.frame_start, sc.frame_end + 1):
    t = (f - 1) / (2 * STEP)             # cycle phase
    for s, off in (("L", 0.0), ("R", 0.5)):
        y, z, roll = foot_pose((t + off) % 1.0)
        pb[f"foot_ik.{s}"].location = (0, y, z); key(f"foot_ik.{s}", "location", f)
        sx = 1 if s == "L" else -1
        eul(f"foot_ik.{s}", (0, 0, R(TOE_D) * -sx)); key(f"foot_ik.{s}", "rotation_euler", f)
        eul(f"foot_heel_ik.{s}", (R(-roll), 0, 0)); key(f"foot_heel_ik.{s}", "rotation_euler", f)
    ph = (t * 2) % 1.0
    side = math.sin(2 * math.pi * t)     # weight over the left foot at +1
    pb["torso"].location = (SWAY * side, 0, body_z(ph)); key("torso", "location", f)
    eul("hips", (0, R(3) * side, R(TWIST_D) * side)); key("hips", "rotation_euler", f)
    eul("chest", (R(LEAN_D), R(-2) * side, -R(TWIST_D) * 1.1 * side)); key("chest", "rotation_euler", f)
    hz = body_z((ph - HEAD_LAG * 2) % 1.0)                       # head settles a beat late: nod against the bob
    eul("head", (R(HEAD_D) + hz * -3.0, 0, R(TWIST_D) * 0.6 * side)); key("head", "rotation_euler", f)
    eul("neck", (R(HEAD_D) * 0.4, 0, 0)); key("neck", "rotation_euler", f)
    for s, sg in (("L", -1), ("R", 1)):          # each arm swings opposite to its own leg
        a = R(SWING_D) * math.cos(2 * math.pi * t) * sg
        al = R(SWING_D) * math.cos(2 * math.pi * (t - FORE_LAG)) * sg
        eul(f"upper_arm_fk.{s}", (a, 0, 0)); key(f"upper_arm_fk.{s}", "rotation_euler", f)
        eul(f"forearm_fk.{s}", (R(ELBOW_D) + max(0, al) * 0.7, 0, 0)); key(f"forearm_fk.{s}", "rotation_euler", f)
        eul(f"shoulder.{s}", (0, 0, 0));
sc["walk_style"] = STYLE; sc["walk_speed_m_per_frame"] = STRIDE / STEP
sc.frame_set(1)
print("walk", STYLE, "frames", sc.frame_start, sc.frame_end, "ground m/frame", round(STRIDE / STEP, 4))
