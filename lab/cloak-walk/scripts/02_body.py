# Stage 0 stand-in body: skin-modifier limbs grown along the metarig joints, tee and shorts as larger shells over
# the same joints, simple head + hair blob + flat eyes, flip-flop slabs. Run in the live Blender (scene WalkTest).
import bpy, bmesh
from mathutils import Vector

sc = bpy.data.scenes["WalkTest"]; col = sc.collection
mr = sc.objects["metarig"]; B = mr.data.bones

def P(n, end="head"):
    b = B[n]; return Vector(b.head_local if end == "head" else b.tail_local)

def mirror(v): return Vector((-v.x, v.y, v.z))

def skin_obj(name, pts, edges, radii):
    """pts: list of Vector, edges: index pairs, radii: (rx, ry) per point. Returns a real mesh (modifiers applied)."""
    me = bpy.data.meshes.new(name + "_src"); me.from_pydata([tuple(p) for p in pts], edges, [])
    ob = bpy.data.objects.new(name + "_src", me); col.objects.link(ob)
    sk = ob.modifiers.new("skin", "SKIN"); sk.use_smooth_shade = True
    sv = me.skin_vertices[0].data
    for i, r in enumerate(radii): sv[i].radius = r
    sv[0].use_root = True
    sub = ob.modifiers.new("sub", "SUBSURF"); sub.levels = 2
    dg = bpy.context.evaluated_depsgraph_get(); ev = ob.evaluated_get(dg)
    out = bpy.data.meshes.new_from_object(ev); out.name = name
    bpy.data.objects.remove(ob); bpy.data.meshes.remove(me)
    o = bpy.data.objects.new(name, out); col.objects.link(o)
    for p in out.polygons: p.use_smooth = True
    return o

def chain_body(scale_r=1.0, parts=("torso", "arms", "legs"), arm_end="hand", leg_end="toe"):
    pts, edges, rad = [], [], []
    def add(p, r):
        pts.append(p); rad.append((r[0] * scale_r, r[1] * scale_r)); return len(pts) - 1
    pelvis = add(P("spine"), (0.125, 0.085))
    waist = add(P("spine.002"), (0.105, 0.075)); edges.append((pelvis, waist))
    chest = add(P("spine.003"), (0.13, 0.085)); edges.append((waist, chest))
    neck = add(P("spine.004"), (0.05, 0.05)); edges.append((chest, neck))
    if "neck" in parts:
        nt = add(P("spine.006"), (0.045, 0.045)); edges.append((neck, nt))
    for side in (1, -1):
        f = (lambda v: v) if side == 1 else mirror
        if "arms" in parts:
            sh = add(f(P("upper_arm.L")), (0.05, 0.05)); edges.append((chest, sh))
            el = add(f(P("forearm.L")), (0.036, 0.036)); edges.append((sh, el))
            if arm_end in ("wrist", "hand"):
                wr = add(f(P("hand.L")), (0.028, 0.026)); edges.append((el, wr))
            if arm_end == "hand":
                ha = add(f(P("hand.L", "tail")), (0.032, 0.014)); edges.append((wr, ha))
        if "legs" in parts:
            hp = add(f(P("thigh.L")), (0.078, 0.078)); edges.append((pelvis, hp))
            kn = add(f(P("shin.L")), (0.05, 0.052)); edges.append((hp, kn))
            if leg_end in ("ankle", "toe"):
                an = add(f(P("foot.L")), (0.034, 0.036)); edges.append((kn, an))
            if leg_end == "toe":
                to = add(f(P("toe.L")), (0.04, 0.02)); edges.append((an, to))
                tt = add(f(P("toe.L", "tail")), (0.036, 0.016)); edges.append((to, tt))
    return pts, edges, rad

def mat(name, hexs):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    h = hexs.lstrip("#"); srgb = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    lin = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in srgb]
    m.diffuse_color = (*lin, 1); m["hex"] = hexs
    return m

SKIN, NAVY, MUSTARD, BLACK, WHITE = mat("Skin", "#D69467"), mat("TeeNavy", "#1F2D5C"), mat("Mustard", "#E2A72E"), mat("Shorts", "#1A1A1C"), mat("Sole", "#F2F2F0")
HAIR, STRAP = mat("Hair", "#121216"), mat("Strap", "#1F2D5C")

for n in [o.name for o in col.objects if o.name.startswith("SI_")]:
    bpy.data.objects.remove(bpy.data.objects[n])

pts, edges, rad = chain_body(parts=("torso", "arms", "legs", "neck"))
body = skin_obj("SI_body", pts, edges, rad); body.data.materials.append(SKIN)

# tee: torso + upper arms to just above the elbow, oversized (drop shoulder), hem at the hips
pts, edges, rad = chain_body(scale_r=1.22, parts=("torso", "arms"), arm_end="none")
# cut arms halfway: move each elbow point toward the shoulder so sleeves end above the elbow
for i in range(len(pts)):
    pass
tee = skin_obj("SI_tee", pts, edges, rad); tee.data.materials.append(NAVY)
bm = bmesh.new(); bm.from_mesh(tee.data)
hip_z = P("spine").z - 0.03
el_x = abs(P("forearm.L").x) - 0.05
dele = [v for v in bm.verts if v.co.z < hip_z or abs(v.co.x) > el_x or v.co.z > P("spine.004").z + 0.01]
bmesh.ops.delete(bm, geom=dele, context="VERTS"); bm.to_mesh(tee.data); bm.free()
sol = tee.modifiers.new("thick", "SOLIDIFY"); sol.thickness = 0.006

# shorts: pelvis + thighs to just above the knee
pts, edges, rad = chain_body(scale_r=1.18, parts=("torso", "legs"), leg_end="none")
sho = skin_obj("SI_shorts", pts, edges, rad); sho.data.materials.append(BLACK)
bm = bmesh.new(); bm.from_mesh(sho.data)
knee_z = P("shin.L").z + 0.06
dele = [v for v in bm.verts if v.co.z < knee_z or v.co.z > P("spine.001").z]
bmesh.ops.delete(bm, geom=dele, context="VERTS"); bm.to_mesh(sho.data); bm.free()
sho.modifiers.new("thick", "SOLIDIFY").thickness = 0.006

# head (anime proportions, a bit bigger than the metarig head), hair blob, flat eyes
hc = P("spine.006") + Vector((0, -0.01, 0.105))
bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=0.105, location=hc)
head = bpy.context.active_object; head.name = "SI_head"; head.scale = (0.95, 1.0, 1.15); head.data.materials.append(SKIN)
for p in head.data.polygons: p.use_smooth = True
bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, radius=0.118, location=hc + Vector((0, 0.012, 0.035)))
hair = bpy.context.active_object; hair.name = "SI_hair"; hair.scale = (1.0, 1.02, 0.95); hair.data.materials.append(HAIR)
bm = bmesh.new(); bm.from_mesh(hair.data)
dele = [v for v in bm.verts if v.co.z < -0.03 and v.co.y < 0.02]   # open the face
bmesh.ops.delete(bm, geom=dele, context="VERTS"); bm.to_mesh(hair.data); bm.free()
for p in hair.data.polygons: p.use_smooth = True
GOLD, BROWN = mat("EyeGold", "#EAA81A"), mat("EyeBrown", "#663928")
for side, m in ((-1, GOLD), (1, BROWN)):          # his right eye (picture left from the front) = -X = gold
    bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=8, radius=0.02, location=hc + Vector((0.038 * side, -0.093, 0.0)))
    e = bpy.context.active_object; e.name = f"SI_eye_{'R' if side < 0 else 'L'}"; e.scale = (0.9, 0.35, 1.3); e.data.materials.append(m)

# flip-flops: white sole slab + navy strap under each foot
for side in (1, -1):
    f = (lambda v: v) if side == 1 else mirror
    heel, tip = f(P("heel.02.L")), f(P("toe.L", "tail"))
    c = Vector((f(P("foot.L")).x, (heel.y + tip.y) / 2 - 0.01, 0.008))
    bpy.ops.mesh.primitive_cube_add(size=1, location=c)
    s = bpy.context.active_object; s.name = f"SI_sole_{'L' if side > 0 else 'R'}"
    s.scale = (0.085, abs(heel.y - tip.y) + 0.06, 0.016); s.data.materials.append(WHITE)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.035, minor_radius=0.008, location=c + Vector((0, -0.04, 0.03)))
    t = bpy.context.active_object; t.name = f"SI_strap_{'L' if side > 0 else 'R'}"; t.scale = (1.1, 0.8, 0.6); t.data.materials.append(STRAP)

# collar and cuffs: mustard rings
bpy.ops.mesh.primitive_torus_add(major_radius=0.062, minor_radius=0.012, location=P("spine.004") + Vector((0, -0.005, 0.0)))
c = bpy.context.active_object; c.name = "SI_collar"; c.data.materials.append(MUSTARD)
print("built", [o.name for o in col.objects if o.name.startswith("SI_")])
