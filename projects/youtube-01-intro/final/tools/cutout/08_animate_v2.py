"""Step 8 (walk_v2B, runs INSIDE Blender after 02_build.py): drawing-swap legs + upper-body rig, from plan json.

Run live:  python3 ~/Desktop/blender-experiments/tools/bl.py -c "V2_MODE='threes'; exec(open('<final>/tools/cutout/08_animate_v2.py').read())"
           (V2_MODE = threes | twos16; the plan comes from 07_plan.py)
- Hides the v1 limb parts (legs and feet were bent in the image plane: wrong from behind).
- Adds 8 leg planes (parts/legs_v2/pose_N.png), unrigged: each rig step keys their location / scale and
  which one is visible. They sit behind every hero part, so our shorts cover their tops.
- Upper body: root drift (rise + perspective scale), body bob and sway, hip / shoulder counter-tilt,
  rigid arms (hands in pockets), small hair lag. The head is locked to the neck (no own motion).
All keys CONSTANT (held until the next rig step).
"""
import bpy, json, math
import numpy as np

FINAL = "/Users/sourabh/Desktop/sourabh-anime/projects/youtube-01-intro/final"
CUT = FINAL + "/art/wip/cutout"
MODE = globals().get("V2_MODE", "threes")
PL = json.load(open(CUT + "/plan_%s.json" % MODE))
SC = bpy.data.scenes["WalkCutout"]
RIG = bpy.data.objects["WC_rig"]
U = 0.01
ELBOW_LAG = 0  # hands in pockets = arms rigid; the walk shows in the shoulder rock (PHYSICS.md)
THIGH_UP = 4.0
HAIR = {"hair_n": (2.4, 0.38, 0.3), "hair_L": (2.8, 0.38, 0.25), "hair_R": (3.1, 0.38, 0.25), "hair_c": (3.8, 0.40, 0.1)}
HAIR_ROT = 0.3

OLD = ["WC_legR", "WC_legR_push", "WC_legL", "WC_legL_plant", "WC_footR", "WC_footR_sole", "WC_footL", "WC_footL_flat"]
for n in OLD:
    o = bpy.data.objects.get(n)
    if o:
        if o.animation_data:
            o.animation_data.action = None
        o.hide_render = True
        o.hide_viewport = True


def image_material(name, path):
    img = bpy.data.images.load(path, check_existing=True)
    img.reload()
    img.colorspace_settings.name = "sRGB"
    img.alpha_mode = "STRAIGHT"
    m = bpy.data.materials.get("WC_" + name) or bpy.data.materials.new("WC_" + name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    tex = nt.nodes.new("ShaderNodeTexImage"); tex.image = img; tex.interpolation = "Linear"; tex.extension = "CLIP"
    em = nt.nodes.new("ShaderNodeEmission")
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    mix = nt.nodes.new("ShaderNodeMixShader")
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(tex.outputs["Color"], em.inputs["Color"])
    nt.links.new(tex.outputs["Alpha"], mix.inputs[0])
    nt.links.new(tr.outputs[0], mix.inputs[1])
    nt.links.new(em.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], out.inputs["Surface"])
    m.surface_render_method = "BLENDED"
    return m, img


LEGS = {}
for k in range(1, 9):
    name = "WC_legs2_%d" % k
    o = bpy.data.objects.get(name)
    if o:
        bpy.data.objects.remove(o, do_unlink=True)
    m, img = image_material("legs2_%d" % k, CUT + "/parts/legs_v2/pose_%d.png" % k)
    w, h = img.size[0] / 100.0, img.size[1] / 100.0
    me = bpy.data.meshes.new(name)
    me.from_pydata([(0, 0, -h), (w, 0, -h), (w, 0, 0), (0, 0, 0)], [], [(0, 1, 2, 3)])  # origin = image top-left
    uv = me.uv_layers.new(name="UVMap")
    for li, c in zip(range(4), [(0, 0), (1, 0), (1, 1), (0, 1)]):
        uv.data[li].uv = c
    me.materials.append(m)
    o = bpy.data.objects.new(name, me)
    SC.collection.objects.link(o)
    o.location.y = -0.005  # behind every hero part (they sit at -0.01 and nearer)
    LEGS[k] = o

# ---------- hair springs (small lag) on the body's screen path ----------
steps = PL["steps"]
byf = {s["f"]: s for s in steps}
frames = sorted(byf)


def at(f):  # value held at frame f (last rig step at or before f)
    g = max(x for x in frames if x <= max(f, 1))
    return byf[g]


def head_xy(f):
    s = at(f)
    return np.array([s["sway"] * s["s"], s["bob"] * s["s"]])


hair = {}
for name, (hz, zeta, gain) in HAIR.items():
    w = 2 * math.pi * hz; o_ = np.zeros(2); v = np.zeros(2); dt = 1 / 24.0
    out = {}
    for f in range(-48, 74):
        ff = ((f - 1) % 72) + 1 if f < 1 else f  # loop the warm-up over the shot
        acc = (head_xy(ff + 1 if ff < 72 else 72) - 2 * head_xy(ff) + head_xy(max(ff - 1, 1))) / dt ** 2
        for _ in range(4):
            a = -w * w * o_ - 2 * zeta * w * v - acc
            v = v + a * dt / 4; o_ = o_ + v * dt / 4
        out[f] = o_ * gain
    hair[name] = out

pb = RIG.pose.bones
for b in pb:
    b.location = (0, 0, 0); b.rotation_euler = (0, 0, 0); b.scale = (1, 1, 1)
RIG.animation_data_create()
RIG.animation_data.action = None
for o in LEGS.values():
    o.animation_data_create(); o.animation_data.action = None

for s in steps:
    f = s["f"]
    SC.frame_set(f)
    pb["root"].scale = (s["s"],) * 3
    pb["root"].location = (0, s["rise"] * U, 0)
    pb["body"].location = (s["sway"] * U, s["bob"] * U, 0)
    pb["hips"].rotation_euler = (0, 0, math.radians(s["hip"]))
    pb["spine"].rotation_euler = (0, 0, math.radians(s["sh"] * 0.5))
    pb["chest"].rotation_euler = (0, 0, math.radians(s["sh"] * 0.5))
    lag = at(f - ELBOW_LAG) if f - ELBOW_LAG >= 1 else byf[1]
    for sd in "LR":
        pb["armup." + sd].rotation_euler = (0, 0, math.radians(lag["sh"] - s["sh"]))
    for name in HAIR:
        o_ = hair[name][f] - hair[name][1]
        pb[name].location = (o_[0] * U, o_[1] * U, 0)
        pb[name].rotation_euler = (0, 0, math.radians(-o_[0] * HAIR_ROT))
    # shorts hem lifts a little on the swing side (step A: his left swings)
    ts = (f - 1) % (2 * PL["STEP"])
    swing = "L" if ts < PL["STEP"] else "R"
    lift = THIGH_UP * math.sin(math.pi * (ts % PL["STEP"]) / PL["STEP"])
    lift0 = THIGH_UP * math.sin(0)
    for sd in "LR":
        pb["thigh." + sd].location = (0, (lift - lift0) * U if sd == swing else 0, 0)
    for k, o in LEGS.items():
        vis = k == s["pose"]
        o.hide_render = not vis
        o.hide_viewport = not vis
        o.location.x = s["leg_left"] / 100.0
        o.location.z = (1080.0 - s["leg_top"]) / 100.0
        o.scale = (s["leg_sx"], 1.0, s["leg_sy"])
        o.keyframe_insert("hide_render", frame=f)
        o.keyframe_insert("hide_viewport", frame=f)
        o.keyframe_insert("location", frame=f)
        o.keyframe_insert("scale", frame=f)
    for b in pb:
        b.keyframe_insert("location", frame=f)
        b.keyframe_insert("rotation_euler", frame=f)
        b.keyframe_insert("scale", frame=f)

from bpy_extras import anim_utils
for ob in [RIG] + list(LEGS.values()):
    ad_ = ob.animation_data
    cb = anim_utils.action_get_channelbag_for_slot(ad_.action, ad_.action_slot)
    for fc in cb.fcurves:
        for kp in fc.keyframe_points:
            kp.interpolation = "CONSTANT"
        fc.update()
SC.frame_set(1)
print("mode", MODE, "rig steps", len(steps), "drift", PL["drift"], "final scale", round(steps[-1]["s"], 3))
