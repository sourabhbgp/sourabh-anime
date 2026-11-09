# Phase 2 shot set: a painted-style Bengaluru evening lane built at real scale around the slow cloak walk.
# Run: blender -b -y cloak_v6.blend --python 08_scene.py -- <out.blend>
# Lane runs along Y (he walks toward -Y). Road 6 m wide, compound walls, 2-3 storey houses (3 m floors) set back,
# water tanks on roofs, electric poles with sagging wires, a few trees, lit windows. Everything uses the same N.L
# cel shader and the same light vector as the character; distance haze mixes far things toward the horizon colour.
# Evening light: low warm key from his front-left, cool violet shadows. Camera: 3/4 front, follows, slow push in.
import bpy, bmesh, math, random, sys
from mathutils import Vector, Matrix

ARGS = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
OUT = ARGS[0] if ARGS else "/tmp/shot.blend"
R = math.radians
sc = bpy.context.scene; col = sc.collection
rig = sc.objects["WalkRig"]
PRE, FR = int(sc["PRE"]), 120
random.seed(11)

def lin(hexs):
    h = hexs.lstrip("#"); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]

# ---------------------------------------------------------------- light: low warm evening key
sun = sc.objects["Sun"]
sun.rotation_euler = (R(55), 0, R(12))            # 35 deg above horizon, from ahead of him down the lane, a bit to his left
sun.data.energy = 4.0; sun.data.color = (1.0, 0.78, 0.55); sun.data.angle = R(0.6)
bpy.context.view_layer.update()
LDIR = -(sun.matrix_world.to_3x3() @ Vector((0, 0, -1))).normalized()
WARM = (1.08, 0.86, 0.68)                           # lit side multiplier
COOL = (0.62, 0.6, 0.86)                            # shadow side multiplier (violet)
HAZE = lin("#E9A98A")                               # horizon colour
for m in bpy.data.materials:                         # regrade every character toon material to the evening light
    if not m.node_tree: continue
    lv = next((n for n in m.node_tree.nodes if n.type == "COMBXYZ" and n.label == "LDIR"), None)
    ramp = next((n for n in m.node_tree.nodes if n.type == "VALTORGB"), None)
    if lv is None or ramp is None or m.get("graded"): continue
    for k in range(3): lv.inputs[k].default_value = LDIR[k]
    e0, e1 = ramp.color_ramp.elements[0], ramp.color_ramp.elements[1]
    lit = list(e1.color)[:3]
    e1.color = [lit[i] * WARM[i] for i in range(3)] + [1]
    e0.color = [lit[i] * 0.55 * COOL[i] for i in range(3)] + [1]
    m["graded"] = True

def cel(name, hexs, shadow=0.55, emit=None, haze=True, cast=False):
    """background cel material: N.L 2 tones with the shared light, mixed toward HAZE by view distance."""
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial"); em = nt.nodes.new("ShaderNodeEmission")
    nt.links.new(em.outputs[0], out.inputs[0])
    base = lin(hexs)
    if emit:
        em.inputs["Color"].default_value = base + [1]; em.inputs["Strength"].default_value = emit; return m
    ramp = nt.nodes.new("ShaderNodeValToRGB"); ramp.color_ramp.interpolation = "CONSTANT"
    ramp.color_ramp.elements[0].color = [base[i] * shadow * COOL[i] for i in range(3)] + [1]
    ramp.color_ramp.elements[1].color = [base[i] * WARM[i] for i in range(3)] + [1]
    if cast:      # ground: receives cast shadows (his contact shadow) via Shader to RGB
        dif = nt.nodes.new("ShaderNodeBsdfDiffuse"); s2r = nt.nodes.new("ShaderNodeShaderToRGB"); bw = nt.nodes.new("ShaderNodeRGBToBW")
        nt.links.new(dif.outputs[0], s2r.inputs[0]); nt.links.new(s2r.outputs["Color"], bw.inputs[0]); nt.links.new(bw.outputs[0], ramp.inputs["Fac"])
        ramp.color_ramp.elements[1].position = 0.12
    else:
        geo = nt.nodes.new("ShaderNodeNewGeometry"); lv = nt.nodes.new("ShaderNodeCombineXYZ"); lv.label = "LDIR"
        for k in range(3): lv.inputs[k].default_value = LDIR[k]
        dot = nt.nodes.new("ShaderNodeVectorMath"); dot.operation = "DOT_PRODUCT"
        nt.links.new(geo.outputs["Normal"], dot.inputs[0]); nt.links.new(lv.outputs[0], dot.inputs[1])
        ma = nt.nodes.new("ShaderNodeMath"); ma.operation = "MULTIPLY_ADD"; ma.inputs[1].default_value = 0.5; ma.inputs[2].default_value = 0.5
        nt.links.new(dot.outputs["Value"], ma.inputs[0]); nt.links.new(ma.outputs[0], ramp.inputs["Fac"])
        ramp.color_ramp.elements[1].position = 0.45
    last = ramp.outputs["Color"]
    if haze:
        cd = nt.nodes.new("ShaderNodeCameraData"); mr = nt.nodes.new("ShaderNodeMapRange")
        mr.inputs["From Min"].default_value = 10; mr.inputs["From Max"].default_value = 70
        mr.inputs["To Max"].default_value = 0.75
        nt.links.new(cd.outputs["View Distance"], mr.inputs["Value"])
        mix = nt.nodes.new("ShaderNodeMix"); mix.data_type = "RGBA"
        nt.links.new(mr.outputs["Result"], mix.inputs["Factor"]); nt.links.new(last, mix.inputs[6])
        mix.inputs[7].default_value = HAZE + [1]; last = mix.outputs[2]
    nt.links.new(last, em.inputs["Color"])
    return m

INK = bpy.data.materials["Outline"]
def box(name, c, size, mat, outline=0.0):
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts: v.co = Vector((v.co.x * size[0], v.co.y * size[1], v.co.z * size[2]))
    bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); col.objects.link(o); o.location = c
    me.materials.append(mat)
    if outline:
        me.materials.append(INK)
        s = o.modifiers.new("outline", "SOLIDIFY"); s.thickness = outline; s.offset = 1; s.use_flip_normals = True
        s.use_rim = False; s.material_offset = 1
    return o

set_col = bpy.data.collections.new("Lane"); col.children.link(set_col)
def to_set(o):
    for c in o.users_collection: c.objects.unlink(o)
    set_col.objects.link(o); return o

# ---------------------------------------------------------------- ground
sc.objects["Ground"].hide_render = True
ROAD = cel("Road", "#6F6A73", 0.6, cast=True, haze=False)
EDGE = cel("RoadEdge", "#A89480", 0.6, cast=True, haze=False)
to_set(box("road", (0, 10, -0.05), (6.4, 120, 0.1), ROAD))
for sx in (-1, 1):
    to_set(box(f"edge{sx}", (sx * 3.6, 10, -0.04), (1.0, 120, 0.1), EDGE))
    to_set(box(f"drain{sx}", (sx * 3.15, 10, -0.03), (0.12, 120, 0.1), cel("Drain", "#3B3840", 0.7, haze=False)))

PATCH = cel("Patch", "#5E5A63", 0.6, cast=True, haze=False)
for k in range(28):                                # old tar patches: breaks up the empty road
    to_set(box(f"patch{k}", (random.uniform(-2.6, 2.6), random.uniform(-14, 60), -0.045),
               (random.uniform(0.6, 2.2), random.uniform(0.8, 3.0), 0.1), PATCH))

# ---------------------------------------------------------------- houses
PASTEL = ["#F0D68A", "#BFE0C8", "#F2B8A8", "#A9CDE8", "#EFE6D2", "#F6C98E", "#C9B8E6", "#E8A3A0"]
WALLC = ["#D9CDB8", "#C8B9A0", "#E3D7C3"]
WIN = cel("Window", "#2E3348", 0.8)
WINLIT = cel("WindowLit", "#FFB45E", emit=1.0)
GRILL = cel("Grill", "#3A3236", 0.7)
TANK = cel("Tank", "#26262A", 0.7)
TRUNK = cel("Trunk", "#5A4232", 0.6)
LEAF = cel("Leaf", "#4E7A48", 0.55)
LEAF2 = cel("Leaf2", "#3F6A44", 0.55)
POLE = cel("Pole", "#8C8A88", 0.6)

def house(sx, y0, w, floors, colhex, i):
    x_in = sx * 4.6                          # facade plane facing the lane
    d = 9.0; h = floors * 3.0 + 0.4
    cx = x_in + sx * d / 2
    m = cel(f"House{i}", colhex, 0.58)
    to_set(box(f"house{i}", (cx, y0 + w / 2, h / 2), (d, w, h), m, outline=0.05))
    to_set(box(f"parapet{i}", (cx, y0 + w / 2, h + 0.45), (d + 0.15, w + 0.15, 0.9), m, outline=0.04))
    for fl in range(floors):
        zc = fl * 3.0 + 1.7
        nwin = max(1, int(w // 2.4))
        for k in range(nwin):
            yc = y0 + (k + 0.5) * w / nwin
            lit = random.random() < 0.35
            to_set(box(f"win{i}_{fl}_{k}", (x_in - sx * 0.03, yc, zc), (0.08, 1.1, 1.3), WINLIT if lit else WIN))
            to_set(box(f"sill{i}_{fl}_{k}", (x_in - sx * 0.12, yc, zc + 0.78), (0.3, 1.4, 0.12), m))
        if fl >= 1 and random.random() < 0.6:   # balcony slab + grill
            to_set(box(f"bal{i}_{fl}", (x_in - sx * 0.6, y0 + w / 2, fl * 3.0 + 0.1), (1.2, w * 0.7, 0.18), m, outline=0.03))
            to_set(box(f"balg{i}_{fl}", (x_in - sx * 1.15, y0 + w / 2, fl * 3.0 + 0.65), (0.06, w * 0.7, 0.9), GRILL))
    if random.random() < 0.8:                    # black water tank on the roof
        bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.75, depth=1.4, location=(cx + sx * random.uniform(-2, 2), y0 + w * random.uniform(0.3, 0.7), h + 0.7 + 0.25))
        t = bpy.context.active_object; t.name = f"tank{i}"; t.data.materials.append(TANK); to_set(t)
    # compound wall + gate gap toward the lane
    wc = cel(f"Wall{i}", random.choice(WALLC), 0.6)
    gate = random.uniform(1.2, w - 2.6)
    to_set(box(f"cw{i}a", (sx * 3.35, y0 + gate / 2, 0.65), (0.22, gate, 1.3), wc, outline=0.025))
    to_set(box(f"cw{i}b", (sx * 3.35, y0 + gate + 1.4 + (w - gate - 1.4) / 2, 0.65), (0.22, max(0.1, w - gate - 1.4), 1.3), wc, outline=0.025))
    to_set(box(f"gate{i}", (sx * 3.35, y0 + gate + 0.7, 0.6), (0.06, 1.4, 1.2), GRILL))

i = 0
for sx in (-1, 1):
    y = -26.0 + random.uniform(0, 3)
    while y < 75:
        w = random.uniform(5.5, 8.5); fl = random.choice([2, 2, 3, 3, 4])
        house(sx, y, w, fl, PASTEL[i % len(PASTEL)], i); i += 1
        y += w + random.uniform(0.0, 0.6)
# lane end: a row of far houses across the lane so the street closes into a painted backdrop
for k in range(7):
    w = random.uniform(5, 9)
    to_set(box(f"far{k}", (-18 + k * 6.2, 82, random.uniform(5, 11) / 2), (w, 6, random.uniform(5, 11)), cel(f"Far{k}", PASTEL[(k + 3) % 8], 0.6)))

# ---------------------------------------------------------------- trees, poles, wires
def tree(x, y, s):
    bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.16 * s, depth=4.5 * s, location=(x, y, 2.25 * s))
    t = bpy.context.active_object; t.data.materials.append(TRUNK); to_set(t)
    for k in range(5):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=random.uniform(1.0, 1.6) * s,
                                              location=(x + random.uniform(-1, 1) * s, y + random.uniform(-1, 1) * s, (4.6 + random.uniform(-0.4, 1.0)) * s))
        b = bpy.context.active_object; b.data.materials.append(LEAF if k % 2 else LEAF2)
        b.data.materials.append(INK)
        sm = b.modifiers.new("ol", "SOLIDIFY"); sm.thickness = 0.06; sm.offset = 1; sm.use_flip_normals = True; sm.use_rim = False; sm.material_offset = 1
        to_set(b)
for (x, y, s) in ((4.1, 38, 1.1), (-4.0, 47, 1.15), (4.0, 58, 1.2)):   # near trees read as floating blobs: keep them far
    tree(x, y, s)
WIRE = cel("Wire", "#1E1C22", 0.9, haze=False)
poles = []
for k, y in enumerate(range(-20, 80, 24)):
    for sx in (-1, 1):
        if (k + (sx > 0)) % 2: continue
        x = sx * 3.05
        to_set(box(f"pole{k}{sx}", (x, y, 4.5), (0.22, 0.22, 9.0), POLE, outline=0.03))
        to_set(box(f"arm{k}{sx}", (x - sx * 0.5, y, 8.3), (1.3, 0.1, 0.1), POLE))
        poles.append((x, y))
def wire(p0, p1, sag, name):
    cu = bpy.data.curves.new(name, "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = 0.012
    sp = cu.splines.new("POLY"); n = 16; sp.points.add(n - 1)
    for k in range(n):
        u = k / (n - 1); p = p0.lerp(p1, u); p.z -= sag * 4 * u * (1 - u)
        sp.points[k].co = (*p, 1)
    o = bpy.data.objects.new(name, cu); col.objects.link(o); cu.materials.append(WIRE); to_set(o)
left = sorted([p for p in poles if p[0] < 0], key=lambda p: p[1]); right = sorted([p for p in poles if p[0] > 0], key=lambda p: p[1])
for side in (left, right):
    for a, b in zip(side, side[1:]):
        for dz, dx in ((8.3, 0.0), (8.0, 0.4), (7.7, -0.3)):
            wire(Vector((a[0] + dx, a[1], dz)), Vector((b[0] + dx, b[1], dz)), 0.6, "w")
for a in left:                                    # cross-lane wires
    b = min(right, key=lambda p: abs(p[1] - a[1]))
    wire(Vector((a[0], a[1], 8.0)), Vector((b[0], b[1], 7.9)), 0.5, "wx")

# ---------------------------------------------------------------- sky (camera only) and dark ambient for lighting
w = sc.world; nt = w.node_tree; nt.nodes.clear()
out = nt.nodes.new("ShaderNodeOutputWorld")
tc = nt.nodes.new("ShaderNodeTexCoord"); sep = nt.nodes.new("ShaderNodeSeparateXYZ")
nt.links.new(tc.outputs["Generated"], sep.inputs[0])
ramp = nt.nodes.new("ShaderNodeValToRGB"); cr = ramp.color_ramp
cr.elements[0].position = 0.0; cr.elements[0].color = HAZE + [1]
cr.elements[1].position = 0.45; cr.elements[1].color = lin("#5B5C9A") + [1]
e = cr.elements.new(0.12); e.color = lin("#E79A86") + [1]
e = cr.elements.new(0.25); e.color = lin("#B486A0") + [1]
nt.links.new(sep.outputs["Z"], ramp.inputs["Fac"])
skyb = nt.nodes.new("ShaderNodeBackground"); nt.links.new(ramp.outputs["Color"], skyb.inputs[0])
amb = nt.nodes.new("ShaderNodeBackground"); amb.inputs[0].default_value = (0.35, 0.3, 0.45, 1); amb.inputs[1].default_value = 0.15
lp = nt.nodes.new("ShaderNodeLightPath"); mix = nt.nodes.new("ShaderNodeMixShader")
nt.links.new(lp.outputs["Is Camera Ray"], mix.inputs[0]); nt.links.new(amb.outputs[0], mix.inputs[1]); nt.links.new(skyb.outputs[0], mix.inputs[2])
nt.links.new(mix.outputs[0], out.inputs[0])

# ---------------------------------------------------------------- camera: 3/4 front, follows the root, slow push in
cam = sc.objects["Cam34"]
cam.data.lens = 32
tgt = Vector((0, 0, 1.05))
def place(f, dist, h, ang):
    p = Vector((-math.sin(ang) * dist, -math.cos(ang) * dist, h))
    cam.location = p
    cam.rotation_euler = (tgt + Vector((0, 0, 0.05)) - p).to_track_quat("-Z", "Y").to_euler()
    cam.keyframe_insert("location", frame=f); cam.keyframe_insert("rotation_euler", frame=f)
place(PRE + 1, 5.6, 0.8, R(24))
place(PRE + FR, 4.4, 0.85, R(20))
sc.frame_start, sc.frame_end = 1, PRE + FR
r = sc.render; r.resolution_x, r.resolution_y, r.resolution_percentage = 1080, 1920, 100
sc.eevee.taa_render_samples = 32
sc.eevee.shadow_resolution_scale = 1.0
r.use_motion_blur = False
bpy.ops.wm.save_as_mainfile(filepath=OUT)
print("SCENE", OUT, "objects", len(set_col.objects))
