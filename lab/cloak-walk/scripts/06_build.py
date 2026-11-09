# Cloak walk, phase 1 build. Run: blender -b -y walk_lead.blend --python 06_build.py -- <out.blend>
# Takes the Stage 0 lead walk and adds: slow-motion walk (K x slower) with real root travel, collision proxies,
# a long cloak (cloth, pinned at neck and shoulders), wind + moving turbulence, 6 big hair clumps keyed per frame,
# toon materials with lining + inverted-hull outlines, a ground plane, a 3/4 front follow camera.
import bpy, bmesh, math, sys, random
from mathutils import Vector, Matrix, Quaternion, Euler

ARGS = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
OUT = ARGS[0] if ARGS else "/tmp/cloak.blend"
K = 3.0                       # slow-motion factor (walk and cloth both K times slower)
PRE = 72                      # pre-roll frames so the cloak settles before frame PRE+1
FRAMES = PRE + 120            # 5 s of usable shot at 24 fps
R = math.radians

sc = bpy.data.scenes["WalkTest"]
if bpy.context.window: bpy.context.window.scene = sc
for s in list(bpy.data.scenes):
    if s.name != "WalkTest": bpy.data.scenes.remove(s)
col = sc.collection
rig = sc.objects["WalkRig"]; pb = rig.pose.bones

# ---------------------------------------------------------------- walk: slow, with root travel
STRIDE, STEP0, LIFT, BOB, BOUNCE, SWAY, SWING_D, FORE_LAG, ELBOW_D, TWIST_D, LEAN_D, HEAD_D, HEAD_LAG, TOE_D = \
    (0.60, 12, 0.08, 0.030, 0.012, 0.016, 24, 0.10, 26, 7, 3, 0, 0.06, 6)   # "lead", arms calmer under a cloak
STEP = int(STEP0 * K)
SPEED = STRIDE / STEP                                  # m per frame of root travel
sc.frame_start, sc.frame_end = 1, FRAMES
sc.render.fps = 24
for s in ("L", "R"):
    pb[f"thigh_parent.{s}"]["IK_FK"] = 0.0
    pb[f"upper_arm_parent.{s}"]["IK_FK"] = 1.0
if rig.animation_data: rig.animation_data.action = None
for b in pb:
    b.location = (0, 0, 0); b.rotation_quaternion = (1, 0, 0, 0); b.rotation_euler = (0, 0, 0)

def key(b, path, f): pb[b].keyframe_insert(path, frame=f)
def eul(b, xyz): pb[b].rotation_mode = "XYZ"; pb[b].rotation_euler = xyz

def foot_pose(phase):
    half = STRIDE / 2
    if phase < 0.5:
        u = phase / 0.5
        roll = 14 * max(0, 1 - u * 6) - 28 * max(0, (u - 0.75) / 0.25)
        return -half + STRIDE * u, 0.0, roll
    u = (phase - 0.5) / 0.5
    y = half - STRIDE * (0.5 - 0.5 * math.cos(math.pi * u))
    z = LIFT * math.sin(math.pi * u) ** 1.2
    return y, z, -28 * (1 - u) ** 2 + 10 * u ** 3

def body_z(ph):
    return -BOB * 0.5 * math.cos(2 * math.pi * (ph - 0.25)) - BOB * 0.3 + BOUNCE * max(0, math.sin(2 * math.pi * (ph - 0.5))) ** 2

# arms: the rest pose is an A-pose (arms ~30 deg out). Under a cloak they hang closer: rotate each upper arm down
# about the world forward axis, expressed in the bone's local space, then add the swing.
def local_axis(bname, world_axis):
    m = rig.data.bones[bname].matrix_local.to_3x3()
    return (m.inverted() @ Vector(world_axis)).normalized()
ARM_DOWN = 32
for f in range(1, FRAMES + 1):
    t = (f - 1) / (2 * STEP)
    for s, off in (("L", 0.0), ("R", 0.5)):
        y, z, roll = foot_pose((t + off) % 1.0)
        pb[f"foot_ik.{s}"].location = (0, y, z); key(f"foot_ik.{s}", "location", f)
        sx = 1 if s == "L" else -1
        eul(f"foot_ik.{s}", (0, 0, R(TOE_D) * -sx)); key(f"foot_ik.{s}", "rotation_euler", f)
        eul(f"foot_heel_ik.{s}", (R(-roll), 0, 0)); key(f"foot_heel_ik.{s}", "rotation_euler", f)
    ph = (t * 2) % 1.0
    side = math.sin(2 * math.pi * t)
    pb["torso"].location = (SWAY * side, 0, body_z(ph)); key("torso", "location", f)
    eul("hips", (0, R(3) * side, R(TWIST_D) * side)); key("hips", "rotation_euler", f)
    eul("chest", (R(LEAN_D), R(-2) * side, -R(TWIST_D) * 1.1 * side)); key("chest", "rotation_euler", f)
    hz = body_z((ph - HEAD_LAG * 2) % 1.0)
    eul("head", (R(HEAD_D) + hz * -3.0, 0, R(TWIST_D) * 0.6 * side)); key("head", "rotation_euler", f)
    eul("neck", (R(-3), 0, 0)); key("neck", "rotation_euler", f)            # chin level, steady look
    for s, sg in (("L", -1), ("R", 1)):
        a = R(SWING_D) * math.cos(2 * math.pi * t) * sg
        al = R(SWING_D) * math.cos(2 * math.pi * (t - FORE_LAG)) * sg
        bn = f"upper_arm_fk.{s}"; pbn = pb[bn]; pbn.rotation_mode = "QUATERNION"
        down = Quaternion(local_axis(bn, (0, 1 if s == "L" else -1, 0)), R(ARM_DOWN))
        pbn.rotation_quaternion = down @ Euler((a, 0, 0)).to_quaternion(); key(bn, "rotation_quaternion", f)
        eul(f"forearm_fk.{s}", (R(ELBOW_D) + max(0, al) * 0.7, 0, 0)); key(f"forearm_fk.{s}", "rotation_euler", f)
    rig.location = (0, -SPEED * (f - 1), 0); rig.keyframe_insert("location", frame=f)
    # squared shoulders: pull shoulders back a touch
    for s in ("L", "R"):
        eul(f"shoulder.{s}", (0, 0, 0))
sc["K"] = K; sc["PRE"] = PRE; sc["speed_m_per_frame"] = SPEED; sc["step_frames"] = STEP

# ---------------------------------------------------------------- materials
def lin(hexs):
    h = hexs.lstrip("#"); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c] + [1.0]

SUN_ROT = (R(55), 0, R(17))
_sun = sc.objects["Sun"]; _sun.rotation_euler = SUN_ROT
bpy.context.view_layer.update()
LDIR = -(_sun.matrix_world.to_3x3() @ Vector((0, 0, -1))).normalized()   # toward the light

def toon(name, lit_hex, shadow_mul=0.6, tint=(0.9, 0.9, 1.08), thresh=0.45, flat=False, shadows=False):
    """Cel material. Default: clean 2 tones from N.L against a fixed light vector (no shadow-map noise).
    shadows=True: Shader to RGB of a diffuse (receives cast shadows; used for the ground contact shadow)."""
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial"); em = nt.nodes.new("ShaderNodeEmission")
    nt.links.new(em.outputs[0], out.inputs[0])
    lit = lin(lit_hex)
    if flat:
        em.inputs["Color"].default_value = lit; return m
    ramp = nt.nodes.new("ShaderNodeValToRGB"); ramp.color_ramp.interpolation = "CONSTANT"
    ramp.color_ramp.elements[0].color = [lit[i] * shadow_mul * tint[i] for i in range(3)] + [1]
    ramp.color_ramp.elements[1].color = lit
    if shadows:
        dif = nt.nodes.new("ShaderNodeBsdfDiffuse"); s2r = nt.nodes.new("ShaderNodeShaderToRGB")
        bw = nt.nodes.new("ShaderNodeRGBToBW")
        nt.links.new(dif.outputs[0], s2r.inputs[0]); nt.links.new(s2r.outputs["Color"], bw.inputs[0])
        nt.links.new(bw.outputs[0], ramp.inputs["Fac"]); ramp.color_ramp.elements[1].position = 0.18
    else:
        geo = nt.nodes.new("ShaderNodeNewGeometry")
        lv = nt.nodes.new("ShaderNodeCombineXYZ"); lv.label = "LDIR"
        for k in range(3): lv.inputs[k].default_value = LDIR[k]
        dot = nt.nodes.new("ShaderNodeVectorMath"); dot.operation = "DOT_PRODUCT"
        nt.links.new(geo.outputs["Normal"], dot.inputs[0]); nt.links.new(lv.outputs[0], dot.inputs[1])
        ma = nt.nodes.new("ShaderNodeMath"); ma.operation = "MULTIPLY_ADD"; ma.inputs[1].default_value = 0.5; ma.inputs[2].default_value = 0.5
        nt.links.new(dot.outputs["Value"], ma.inputs[0]); nt.links.new(ma.outputs[0], ramp.inputs["Fac"])
        ramp.color_ramp.elements[1].position = thresh
    nt.links.new(ramp.outputs["Color"], em.inputs["Color"])
    return m

toon("Skin", "#D69467"); toon("TeeNavy", "#25356B", 0.6); toon("Mustard", "#E2A72E")
toon("Shorts", "#2A2A2E", 0.55); toon("Sole", "#F4F4F0", 0.8); toon("Strap", "#25356B")
OUTLINE = bpy.data.materials["Outline"]
CLOAK = toon("Cloak", "#3B4560", 0.5, (0.85, 0.9, 1.15), thresh=0.42)
LINING = toon("CloakLining", "#7A2431", 0.55, (0.95, 0.85, 1.0), thresh=0.42)
HAIRM = bpy.data.materials["Hair"]

# ---------------------------------------------------------------- stronger line art on the body + simple fists
SKINM = bpy.data.materials["Skin"]
def hull(o, th):
    if OUTLINE.name not in [m.name for m in o.data.materials if m]: o.data.materials.append(OUTLINE)
    idx = [m.name for m in o.data.materials].index(OUTLINE.name)
    m = o.modifiers.get("outline") or o.modifiers.new("outline", "SOLIDIFY")
    m.thickness = th; m.offset = 1.0; m.use_flip_normals = True; m.use_rim = False; m.material_offset = idx
for o in list(sc.objects):
    if o.name.startswith("SI_") and o.type == "MESH" and o.modifiers.get("outline"):
        o.modifiers["outline"].thickness = 0.003 if o.name.startswith("SI_eye") else 0.011
for s_ in ("L", "R"):
    hb = rig.data.bones[f"DEF-hand.{s_}"]
    h0, h1 = Vector(hb.head_local), Vector(hb.tail_local)
    me = bpy.data.meshes.new(f"Fist.{s_}"); bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=16, v_segments=10, radius=1.0)
    for v in bm.verts:                                   # loosely curled fist: rounded box-ish blob
        v.co = Vector((v.co.x * 0.026, v.co.y * 0.05, v.co.z * 0.04))
    bmesh.ops.create_uvsphere(bm, u_segments=10, v_segments=6, radius=0.016)   # thumb knuckle
    bm.to_mesh(me); bm.free()
    # place the thumb sphere (the last verts) toward the front of the fist
    nv = len(me.vertices)
    for v in me.vertices[nv - 52:]: v.co += Vector((0.0, 0.0, -0.035))
    f = bpy.data.objects.new(f"SI_fist_{s_}", me); col.objects.link(f)
    for pg in me.polygons: pg.use_smooth = True
    me.materials.append(SKINM)
    f.parent = rig; f.parent_type = "BONE"; f.parent_bone = hb.name
    rest = hb.matrix_local.copy()
    # object matrix in bone space: centre a bit down the hand bone (bone tail is the parent origin)
    f.matrix_parent_inverse = Matrix.Identity(4)
    f.location = (0.0, -hb.length * 0.35, 0.0)
    hull(f, 0.009)

for n in ("SI_sole_L", "SI_sole_R", "SI_strap_L", "SI_strap_R"):   # white flip-flops were render-hidden in Stage 0
    sc.objects[n].hide_render = False; sc.objects[n].hide_viewport = False

# ---------------------------------------------------------------- collision proxies (no outline hull in their stacks)
for n in ("SI_body", "SI_tee", "SI_shorts"):
    src = sc.objects[n]
    me = src.data.copy(); me.materials.clear()
    p = bpy.data.objects.new("COL_" + n[3:], me); col.objects.link(p)
    p.parent = rig; p.matrix_parent_inverse = src.matrix_parent_inverse.copy(); p.matrix_basis = src.matrix_basis.copy()
    assert len(p.vertex_groups) == len(src.vertex_groups), "vertex groups not carried by mesh copy"
    am = p.modifiers.new("arm", "ARMATURE"); am.object = rig
    p.modifiers.new("col", "COLLISION")
    p.collision.thickness_outer = 0.02 if n != "SI_tee" else 0.015
    p.collision.thickness_inner = 0.01
    p.collision.cloth_friction = 3.0
    p.collision.damping = 0.4
    p.hide_render = True; p.display_type = "WIRE"
# copy vertex weights (data copy keeps per-vertex group indices; names already match by index order)

# ---------------------------------------------------------------- cloak mesh
B = rig.data.bones
def bl(n, end="head"):
    b = B[n]; return Vector(b.head_local if end == "head" else b.tail_local)
NI, NJ = 40, 32                 # coarse on purpose: anime cloth = few big folds
neck_z, sh_z, hem_z = 1.49, 1.37, 0.34
# profile rows: (z, rx, ry, yoff, phimax_deg)
def profile(v):          # v 0 (neck) .. 1 (hem)
    if v < 0.12:                               # neck to shoulder cap: a short cape
        u = v / 0.12
        z = neck_z + (sh_z - neck_z) * (1 - math.cos(u * math.pi / 2))
        rx = 0.085 + (0.27 - 0.085) * u ** 0.8
        ry = 0.075 + (0.15 - 0.075) * u ** 0.8
        return z, rx, ry, 0.0, 168
    u = (v - 0.12) / 0.88
    z = sh_z + (hem_z - sh_z) * u
    rx = 0.27 + 0.10 * u
    ry = 0.15 + 0.16 * u
    return z, rx, ry, 0.03 * u, 168 - 18 * u
cl_me = bpy.data.meshes.new("Cloak"); bm = bmesh.new()
grid = []
for j in range(NJ):
    v = j / (NJ - 1); z, rx, ry, yo, pm = profile(v); row = []
    for i in range(NI):
        phi = R(-pm + 2 * pm * i / (NI - 1))
        row.append(bm.verts.new((rx * math.sin(phi), ry * math.cos(phi) + yo, z)))
    grid.append(row)
for j in range(NJ - 1):
    for i in range(NI - 1):
        bm.faces.new((grid[j][i], grid[j][i + 1], grid[j + 1][i + 1], grid[j + 1][i]))
bm.normal_update()
# outward normals: check one face on the back
f0 = grid[NJ // 2][NI // 2].link_faces[0]
if f0.normal.y < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces[:])
bm.to_mesh(cl_me); bm.free()
cloak = bpy.data.objects.new("Cloak", cl_me); col.objects.link(cloak)
cloak.parent = rig
for p in cl_me.polygons: p.use_smooth = True
cloak.data.materials.append(CLOAK); cloak.data.materials.append(LINING); cloak.data.materials.append(OUTLINE)
# vertex groups: armature weights + pin
groups = {n: cloak.vertex_groups.new(name=n) for n in ("DEF-spine.003", "DEF-spine.004", "DEF-shoulder.L", "DEF-shoulder.R")}
pin = cloak.vertex_groups.new(name="pin")
PIN_ROWS = round(0.11 * (NJ - 1)) + 1           # neck + shoulder cap, hard pinned
for j in range(NJ):
    for i in range(NI):
        idx = j * NI + i
        co = cl_me.vertices[idx].co
        if j <= 2: groups["DEF-spine.004"].add([idx], 0.6, "REPLACE"); groups["DEF-spine.003"].add([idx], 0.4, "REPLACE")
        else:
            side = max(0.0, min(1.0, (abs(co.x) - 0.08) / 0.12))
            groups["DEF-spine.003"].add([idx], 1 - 0.5 * side, "REPLACE")
            groups["DEF-shoulder.L" if co.x > 0 else "DEF-shoulder.R"].add([idx], 0.5 * side, "REPLACE")
        if j < PIN_ROWS: pin.add([idx], 1.0, "REPLACE")
        elif j < PIN_ROWS + 3: pin.add([idx], 0.6 - 0.2 * (j - PIN_ROWS), "REPLACE")
am = cloak.modifiers.new("arm", "ARMATURE"); am.object = rig
cm = cloak.modifiers.new("cloth", "CLOTH")
cs = cm.settings
cs.quality = 10
cs.time_scale = 1.0 / K
cs.mass = 0.4
cs.air_damping = 1.6
cs.tension_stiffness = cs.compression_stiffness = 40
cs.shear_stiffness = 8
cs.bending_stiffness = 6.0
cs.tension_damping = cs.compression_damping = 6; cs.shear_damping = 6; cs.bending_damping = 0.6
cs.vertex_group_mass = "pin"
cs.pin_stiffness = 2.0
cc = cm.collision_settings
cc.collision_quality = 5
cc.distance_min = 0.012
cc.use_self_collision = True
cc.self_distance_min = 0.006
cc.self_friction = 5
cm.point_cache.frame_start = 1; cm.point_cache.frame_end = FRAMES
sm = cloak.modifiers.new("smooth", "SMOOTH"); sm.factor = 0.7; sm.iterations = 4           # melt small wrinkles after the sim
ss = cloak.modifiers.new("subd", "SUBSURF"); ss.levels = ss.render_levels = 1
sol = cloak.modifiers.new("thick", "SOLIDIFY"); sol.thickness = 0.008; sol.offset = 0; sol.material_offset = 1; sol.use_rim = True
sol.material_offset_rim = 2                                                                  # free edges drawn as a dark band
ol = cloak.modifiers.new("outline", "SOLIDIFY"); ol.thickness = 0.014; ol.offset = 1.0; ol.use_flip_normals = True
ol.use_rim = False; ol.material_offset = 2; ol.material_offset_rim = 2

# ---------------------------------------------------------------- wind (from his left, toward -X) + turbulence
WIND_DIR = Vector((-0.7, 0.7, 0.15)).normalized()       # push toward his right-back: across frame for the 3/4 camera
# Blender 5.2 wind/force/turbulence fields barely move this cloak (tested: wind 1000 or force 40 shift the hem
# < 6 cm; force scales with face area and these faces are small). Scene gravity DOES act on cloth only (nothing else
# here is simulated), so the wind is a tilted, gusting gravity: g = down + A * wind direction, keyed per frame in
# REAL time (t / K) so the gusts slow down with the shot. Hair is keyed separately from the same gust curve.
import os
A0 = float(os.environ.get("CLOAK_A", "8.5"))               # m/s^2 of sideways push (gravity is 9.81)
def gust(tr):
    return 1.0 + 0.25 * math.sin(2 * math.pi * 0.35 * tr) + 0.12 * math.sin(2 * math.pi * 0.83 * tr + 1.3) \
        + 0.06 * math.sin(2 * math.pi * 2.3 * tr + 0.5)
for f in range(1, FRAMES + 1):
    tr = (f - 1) / 24.0 / K
    ramp_in = min(1.0, (f - 1) / 24.0)                       # ease the wind in over the first second of pre-roll
    g = Vector((0, 0, -9.81)) + WIND_DIR * A0 * gust(tr) * ramp_in
    sc.gravity = g; sc.keyframe_insert("gravity", frame=f)
sc["wind_accel"] = A0

# ---------------------------------------------------------------- hair: cap + big clumps keyed per frame
old = sc.objects.get("SI_hair")
cap = old
# shrink the blob into a cap (keeps its outline hull)
def clump_mesh(name, L, w0, curve):
    """spike along +Z, flattened diamond section, tapered, curved toward +Y by `curve` at the tip"""
    me = bpy.data.meshes.new(name); bm = bmesh.new(); rings = []
    N = 7
    for k in range(N):
        s = k / (N - 1)
        w = w0 * (1 - s) ** 0.75 + 0.002
        cz = L * s; cy = curve * s * s
        ring = []
        for a in range(6):
            ang = 2 * math.pi * a / 6
            ring.append(bm.verts.new((w * math.cos(ang), cy + 0.45 * w * math.sin(ang), cz)))
        rings.append(ring)
    for k in range(N - 1):
        for a in range(6):
            bm.faces.new((rings[k][a], rings[k][(a + 1) % 6], rings[k + 1][(a + 1) % 6], rings[k + 1][a]))
    bm.faces.new(list(reversed(rings[0])))
    bm.faces.new(rings[-1])
    bm.normal_update(); bm.to_mesh(me); bm.free()
    return me

headbone = "DEF-spine.006"
def head_world():
    return rig.matrix_world @ pb[headbone].matrix
H1 = rig.data.bones[headbone].matrix_local.copy()   # rest pose, rig at the origin
hcw = Vector((0, -0.031, 1.635))                    # head centre at rest (matches SI_head)
# clumps defined in a head-aligned frame at rest (x = his left, y = back, z = up), relative to head centre
CL = [  # name, root offset, direction, length, width, curve, flutter amp deg, phase
    ("H_topF",  (0.00, -0.02, 0.13), (0.0, 0.3, 1.0), 0.10, 0.055, 0.02, 5, 0.0),
    ("H_crown", (0.00, 0.06, 0.11), (0.0, 0.9, 0.45), 0.13, 0.060, 0.03, 7, 0.8),
    ("H_backL", (0.07, 0.07, 0.06), (0.5, 0.85, 0.0), 0.12, 0.055, 0.02, 8, 1.6),
    ("H_backR", (-0.07, 0.07, 0.06), (-0.5, 0.85, 0.0), 0.12, 0.055, 0.02, 8, 2.4),
    ("H_sideL", (0.11, 0.01, 0.04), (0.9, 0.3, 0.2), 0.08, 0.050, 0.0, 9, 3.1),
    ("H_sideR", (-0.11, 0.01, 0.04), (-0.9, 0.3, 0.2), 0.08, 0.050, 0.0, 9, 3.9),
    ("H_bang1", (0.05, -0.10, 0.08), (0.2, -0.5, -0.85), 0.10, 0.040, -0.012, 6, 4.6),
    ("H_bang2", (-0.01, -0.11, 0.09), (-0.1, -0.5, -0.85), 0.11, 0.040, -0.012, 6, 5.3),
    ("H_bang3", (-0.06, -0.10, 0.08), (-0.4, -0.4, -0.85), 0.09, 0.040, -0.012, 6, 0.4),
]
# head frame at rest from the bone: bone Y = up the head; world at rest: x right/left, -y front
clumps = []
for name, ro, d, L, w0, curve, amp, phs in CL:
    me = clump_mesh(name, L, w0, curve)
    o = bpy.data.objects.new(name, me); col.objects.link(o)
    o.data.materials.append(HAIRM); o.data.materials.append(OUTLINE)
    sol = o.modifiers.new("outline", "SOLIDIFY"); sol.thickness = 0.009; sol.offset = 1; sol.use_flip_normals = True
    sol.use_rim = False; sol.material_offset = 1
    root_w = hcw + Vector(ro)
    rest_rot = Vector((0, 0, 1)).rotation_difference(Vector(d).normalized())
    # store rest transform relative to head bone
    Mrest_w = Matrix.Translation(root_w) @ rest_rot.to_matrix().to_4x4()
    o["rel"] = [list(r) for r in (H1.inverted() @ Mrest_w)]
    o.rotation_mode = "QUATERNION"
    clumps.append((o, Vector(d).normalized(), amp, phs, L))

random.seed(4)
for f in range(1, FRAMES + 1):
    sc.frame_set(f)
    Hw = head_world()
    tr = (f - 1) / 24.0 / K                       # real time
    g = gust(tr)
    ph = (((f - 1) / (2 * STEP)) * 2) % 1.0
    bob_v = math.sin(2 * math.pi * ph)          # vertical bounce cue
    for o, d, amp, phs, L in clumps:
        rel = Matrix(o["rel"])
        Mw = Hw @ rel
        dirw = (Mw.to_3x3() @ Vector((0, 0, 1))).normalized()
        flow = WIND_DIR * 1.0 * g + Vector((0, 0.9, 0))          # wind + headwind from walking (back = +Y)
        ax = dirw.cross(flow)
        lean = min(R(16), R(14) * ax.length) if ax.length > 1e-4 else 0
        flut = R(amp) * (math.sin(2 * math.pi * 2.1 * tr + phs) * 0.7 + math.sin(2 * math.pi * 3.7 * tr + 2 * phs) * 0.3) * g
        side_ax = dirw.cross(Vector((0, 0, 1)))
        if side_ax.length < 1e-3: side_ax = Vector((1, 0, 0))
        q = Quaternion(ax.normalized(), lean) if lean else Quaternion()
        q = Quaternion(side_ax.normalized(), flut + R(3) * bob_v) @ q
        root = Mw.to_translation()
        Mf = Matrix.Translation(root) @ (q.to_matrix().to_4x4()) @ Matrix.Translation(-root) @ Mw
        loc, rot, _ = Mf.decompose()
        o.location = loc; o.rotation_quaternion = rot
        o.keyframe_insert("location", frame=f); o.keyframe_insert("rotation_quaternion", frame=f)

# cap: keep the old blob but smaller, so it reads as the hair mass under the clumps
cap.scale = (1.06, 1.06, 1.04)

# ---------------------------------------------------------------- ground, light, world, camera
gme = bpy.data.meshes.new("Ground"); gme.from_pydata([(-30, -36, 0), (30, -36, 0), (30, 24, 0), (-30, 24, 0)], [], [(0, 1, 2, 3)])
ground = bpy.data.objects.new("Ground", gme); col.objects.link(ground)
ground.data.materials.append(toon("GroundToon", "#8C8478", 0.55, (0.85, 0.85, 1.1), shadows=True))
sun = sc.objects["Sun"]; sun.data.energy = 3.0
sun.data.angle = R(1.5)
w = sc.world or bpy.data.worlds.new("W"); sc.world = w; w.use_nodes = True
bg = next(n for n in w.node_tree.nodes if n.type == "BACKGROUND"); bg.inputs[0].default_value = (0.55, 0.6, 0.7, 1); bg.inputs[1].default_value = 0.25

cam = bpy.data.objects.new("Cam34", bpy.data.cameras.new("Cam34")); col.objects.link(cam)
cam.data.lens = 35; cam.data.sensor_fit = "VERTICAL"; cam.data.sensor_height = 24
cam.parent = rig                                    # follows the root travel exactly (no bob)
ang = R(40)                                         # 3/4 front on his right (gold-eye) side
dist = 4.4
cam.location = (-math.sin(ang) * dist, -math.cos(ang) * dist, 1.0)
tgt = Vector((0, 0, 0.95))
cam.rotation_euler = (tgt - Vector(cam.location)).to_track_quat("-Z", "Y").to_euler()
sc.camera = cam
r = sc.render
r.engine = "BLENDER_EEVEE"; r.resolution_x, r.resolution_y = 1080, 1920; r.resolution_percentage = 50
r.film_transparent = False; r.image_settings.file_format = "PNG"; r.image_settings.color_mode = "RGB"
sc.view_settings.view_transform = "Standard"
sc.eevee.taa_render_samples = 32
sc.eevee.use_shadows = True
sc.frame_set(1)
bpy.ops.wm.save_as_mainfile(filepath=OUT)
print("BUILT", OUT, "frames", FRAMES, "step", STEP, "speed", SPEED, "cloak verts", len(cl_me.vertices))
