# Blender 3D proxy for the S1-02m -> S1-02n head turn (pose guides for the local image model).
# Run: blender -b --factory-startup -P tools/turn3d_proxy.py -- [--frames 1,8] [--out DIR]
# Stand-in: torso + collar (still), neck, head with ears/eyes/nose, hair volume + fringe.
# Head and neck yaw about a pivot at the neck base, eased (Bezier) over 8 guide frames (1 s).
# Outputs per frame: turn-NN.png (flat toon, inverted-hull outlines, plain bg) and depth-NN.png (near = white).
import bpy, math, sys, os
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
def arg(name, default):
    return argv[argv.index(name) + 1] if name in argv else default

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = arg("--out", os.path.join(ROOT, "art/wip/turn-3d/guides"))
FRAMES = [int(f) for f in arg("--frames", "1,2,3,4,5,6,7,8").split(",")]
os.makedirs(OUT, exist_ok=True)

# ---- tunables (camera match to the plates) ----
BODY_YAW = 15.0                  # body turned a little to his left (plate: his left shoulder is nearer the camera)
YAW0, YAW1 = -28.0, -158.0         # head yaw relative to body (deg, negative = toward his right)
PITCH0, PITCH_MID, PITCH1 = -4.0, -20.0, -25.0  # negative = chin down; extra mid key (frame 4.5) front-loads the dip (deg)
ROLL1 = -10.0                    # end head tilt (S1-02n eyes slope down to picture right)
CHEST0, CHEST1 = 0.0, -4.0       # upper chest/neck base twist (deg), body below stays still
CAM_LOC = (0.285, -1.05, 1.47)
CAM_ROT = (88.0, 0.0, 4.0)
FOCAL = 35.0

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.frame_start, sc.frame_end = 1, 8
sc.render.fps = 8

def lin(hexs):
    h = hexs.lstrip("#"); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c] + [1.0]

def toon(name, lit_hex, shadow_mul=0.62, flat=False):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial"); em = nt.nodes.new("ShaderNodeEmission")
    nt.links.new(em.outputs[0], out.inputs[0]); lit = lin(lit_hex)
    if flat:
        em.inputs["Color"].default_value = lit; return m
    dif = nt.nodes.new("ShaderNodeBsdfDiffuse"); s2r = nt.nodes.new("ShaderNodeShaderToRGB")
    ramp = nt.nodes.new("ShaderNodeValToRGB"); ramp.color_ramp.interpolation = "CONSTANT"
    ramp.color_ramp.elements[0].color = [lit[i] * shadow_mul for i in range(3)] + [1]
    ramp.color_ramp.elements[1].color = lit; ramp.color_ramp.elements[1].position = 0.18
    nt.links.new(dif.outputs[0], s2r.inputs[0]); nt.links.new(s2r.outputs["Color"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], em.inputs["Color"])
    return m

MAT = dict(skin=toon("Skin", "#D69467"), navy=toon("Navy", "#25356B", 0.6), gold=toon("Mustard", "#E2A72E"),
           hair=toon("Hair", "#141418", flat=True), eye=toon("Eye", "#3A2418", flat=True),
           white=toon("EyeWhite", "#F2F0EA", flat=True))
OUTLINE = toon("Outline", "#101012", flat=True); OUTLINE.use_backface_culling = True

def obj_from(op, name, mat, loc, scale, rot=(0, 0, 0), parent=None, **kw):
    op(location=loc, rotation=[math.radians(r) for r in rot], **kw)
    o = bpy.context.active_object; o.name = name; o.scale = scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    o.data.materials.append(mat)
    if parent:
        mw = o.matrix_world.copy(); o.parent = parent; o.matrix_world = mw
    bpy.ops.object.shade_smooth()
    return o

uv = lambda **k: bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, **k)
cyl = lambda **k: bpy.ops.mesh.primitive_cylinder_add(vertices=48, **k)

# pivots: chest (neck base, small twist) -> head (yaw about the neck base)
root = bpy.data.objects.new("BodyRoot", None); sc.collection.objects.link(root)
chest = bpy.data.objects.new("ChestPivot", None); sc.collection.objects.link(chest); chest.location = (0, 0, 1.45)
head = bpy.data.objects.new("HeadPivot", None); sc.collection.objects.link(head); head.parent = chest

# body (still): torso as a squashed sphere top + cylinder, he faces +Y (away from camera)
obj_from(uv, "torso_top", MAT["navy"], (0, 0, 1.36), (0.155, 0.10, 0.095))
obj_from(cyl, "torso", MAT["navy"], (0, 0, 1.00), (0.155, 0.10, 0.36))
for s in (-1, 1):  # upper arms / sleeves
    obj_from(uv, f"sleeve{s}", MAT["navy"], (s * 0.15, 0.0, 1.13), (0.055, 0.065, 0.15), rot=(0, s * 8, 0))
    obj_from(cyl, f"cuff{s}", MAT["gold"], (s * 0.163, 0.0, 1.0), (0.058, 0.068, 0.014), rot=(0, s * 8, 0))
# neck and collar ring twist slightly with the chest pivot
obj_from(cyl, "collar", MAT["gold"], (0, 0.005, 1.452), (0.072, 0.063, 0.016), parent=chest)
obj_from(cyl, "neck", MAT["skin"], (0, 0.01, 1.48), (0.052, 0.05, 0.075), parent=head)
# head: skull ellipsoid, slightly forward of the neck
obj_from(uv, "skull", MAT["skin"], (0, 0.03, 1.63), (0.085, 0.10, 0.115), parent=head)
obj_from(uv, "jaw", MAT["skin"], (0, 0.075, 1.565), (0.065, 0.06, 0.055), parent=head)
obj_from(uv, "nose", MAT["skin"], (0, 0.135, 1.60), (0.012, 0.02, 0.018), parent=head)
for s in (-1, 1):
    obj_from(uv, f"ear{s}", MAT["skin"], (s * 0.085, 0.01, 1.615), (0.012, 0.022, 0.032), parent=head)
    obj_from(uv, f"eyewhite{s}", MAT["white"], (s * 0.038, 0.115, 1.635), (0.022, 0.008, 0.016), parent=head)
    obj_from(uv, f"eye{s}", MAT["eye"], (s * 0.038, 0.121, 1.635), (0.011, 0.005, 0.014), parent=head)
    obj_from(uv, f"brow{s}", MAT["hair"], (s * 0.038, 0.118, 1.665), (0.024, 0.006, 0.005), parent=head)
# hair: big volume up and back, covering the back of the skull down to the nape, plus a front fringe
obj_from(uv, "hair_back", MAT["hair"], (0, -0.005, 1.65), (0.102, 0.115, 0.135), rot=(-12, 0, 0), parent=head)
obj_from(uv, "fringe", MAT["hair"], (0, 0.085, 1.705), (0.085, 0.055, 0.045), rot=(20, 0, 0), parent=head)
for s in (-1, 1):
    obj_from(uv, f"side{s}", MAT["hair"], (s * 0.08, 0.035, 1.665), (0.035, 0.07, 0.07), parent=head)

for o in list(sc.objects):
    if o.parent is None and o is not root and o.type in ("MESH", "EMPTY"):
        mw = o.matrix_world.copy(); o.parent = root; o.matrix_world = mw
root.rotation_euler = (0, 0, math.radians(BODY_YAW))

# inverted-hull outlines on every mesh
for o in sc.objects:
    if o.type != "MESH": continue
    o.data.materials.append(OUTLINE)
    sol = o.modifiers.new("outline", "SOLIDIFY")
    sol.thickness = 0.0045 if not o.name.startswith(("eye", "brow", "nose")) else 0.0015
    sol.offset = 1.0; sol.use_flip_normals = True; sol.use_rim = False; sol.material_offset = 1
for m in MAT.values(): m.use_backface_culling = False

# animation: eased keys at 1 and 8 (Bezier auto-clamped = ease in/out); pitch dips mid turn
def key(o, f, yaw, pitch=0.0, roll=0.0):
    o.rotation_euler = (math.radians(pitch), math.radians(roll), math.radians(yaw)); o.keyframe_insert("rotation_euler", frame=f)
key(head, 1, YAW0, PITCH0); key(head, 8, YAW1, PITCH1, ROLL1)
key(chest, 1, CHEST0); key(chest, 8, CHEST1)
for o in (head, chest):
    pass  # new keys default to Bezier, auto-clamped handles (ease in/out)
# chin dip as an extra key (pitch only) at mid frame
sc.frame_set(4, subframe=0.5); ry = head.rotation_euler.z
head.rotation_euler = (math.radians(PITCH_MID), 0, ry); head.keyframe_insert("rotation_euler", index=0, frame=4.5)

# light and world
sun = bpy.data.objects.new("Sun", bpy.data.lights.new("Sun", "SUN")); sc.collection.objects.link(sun)
sun.data.energy = 3.0; sun.rotation_euler = (math.radians(50), 0, math.radians(150))
world = bpy.data.worlds.new("W"); sc.world = world; world.use_nodes = True
bg = next(n for n in world.node_tree.nodes if n.type == "BACKGROUND"); bg.inputs[0].default_value = lin("#D8D8D8")

cam = bpy.data.objects.new("Cam", bpy.data.cameras.new("Cam")); sc.collection.objects.link(cam)
cam.location = CAM_LOC; cam.rotation_euler = [math.radians(r) for r in CAM_ROT]
cam.data.lens = FOCAL; cam.data.sensor_width = 36; sc.camera = cam

r = sc.render
for eng in ("BLENDER_EEVEE", "BLENDER_EEVEE_NEXT"):
    try: r.engine = eng; break
    except TypeError: pass
r.resolution_x, r.resolution_y, r.resolution_percentage = 1920, 1080, 100
r.image_settings.file_format = "PNG"; r.image_settings.color_mode = "RGB"
sc.view_settings.view_transform = "Standard"
try: sc.eevee.taa_render_samples = 8
except Exception: pass

# depth material override (near white -> far black), outlines off
dm = bpy.data.materials.new("Depth"); dm.use_nodes = True; nt = dm.node_tree; nt.nodes.clear()
o_ = nt.nodes.new("ShaderNodeOutputMaterial"); em = nt.nodes.new("ShaderNodeEmission")
cd = nt.nodes.new("ShaderNodeCameraData"); mr = nt.nodes.new("ShaderNodeMapRange")
mr.inputs["From Min"].default_value = 0.8; mr.inputs["From Max"].default_value = 1.22
mr.inputs["To Min"].default_value = 1.0; mr.inputs["To Max"].default_value = 0.05
nt.links.new(cd.outputs["View Z Depth"], mr.inputs["Value"]); nt.links.new(mr.outputs["Result"], em.inputs["Color"])
nt.links.new(em.outputs[0], o_.inputs[0])

log = []
for f in FRAMES:
    sc.frame_set(f)
    log.append(f"frame {f}: head yaw {math.degrees(head.rotation_euler.z):.1f} pitch {math.degrees(head.rotation_euler.x):.1f} roll {math.degrees(head.rotation_euler.y):.1f} chest {math.degrees(chest.rotation_euler.z):.1f}")
    bg.inputs[0].default_value = lin("#D8D8D8"); sc.view_layers[0].material_override = None
    sc.view_settings.view_transform = "Standard"
    for o in sc.objects:
        if o.type == "MESH": o.modifiers["outline"].show_render = True
    r.filepath = os.path.join(OUT, f"turn-{f:02d}.png"); bpy.ops.render.render(write_still=True)
    bg.inputs[0].default_value = (0, 0, 0, 1); sc.view_layers[0].material_override = dm
    sc.view_settings.view_transform = "Raw"  # depth values written linear
    for o in sc.objects:
        if o.type == "MESH": o.modifiers["outline"].show_render = False
    r.filepath = os.path.join(OUT, f"depth-{f:02d}.png"); bpy.ops.render.render(write_still=True)
print("\n".join(log))
open(os.path.join(OUT, "angles.txt"), "w").write("\n".join(log) + "\n")
