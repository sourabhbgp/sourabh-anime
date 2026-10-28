"""side_v7 step 4 (= 44_build_v6.py on parts7) side_v6 step 4 (from 34_build_v5.py; runs INSIDE the live Blender): build scene "SideWalk" from parts6/.
v6: arms are rigid pieces (upper arm, forearm, hand), each 100 % on one bone; new hand bones at the wrists.
v5 notes:
v5: the ankle is a rigid hinge too. Shin piece 100 % shin bone; foot piece 100 % foot bone except the toes
(the toe joint blend at the ball is kept). v3 notes:
v3 change only: each leg is two rigid pieces. Thigh piece 100 % on the thigh bone; shin piece on the shin bone,
with the foot/toe blend at the ankle kept exactly as v2. No skin weights cross the knee.
v2: cloth on its own rigid bones (near_tube, far_tube on the pelvis at the hips; near_sleeve, far_sleeve on the
chest at the shoulders; hem = lower shirt on the pelvis; near_sole, far_sole on the feet at the toe post).
Preserve-volume skinning was tried on the legs and dropped: no visible gain, knee-front stretch 2.65 vs 2.23.

Run: python3 ~/Desktop/blender-experiments/tools/bl.py tools/53_build_v7.py   (from lab/blender-walk/)
Units: 1 Blender unit = 100 source px. Source pixel (x, y) -> world (x/100, depth, (1536 - y)/100).
Each part = a grid mesh (CELL px cells) textured with its own pixels (unlit, BLENDED), deformed by one armature
with scripted weights. Bones lie in the picture plane; poses are rotations about the camera axis only.
Camera: ortho, window WIN_W x WIN_H source px at 1:1, follows the hip (keyed in 05_animate.py).
"""
import bpy, json, math
import numpy as np
from mathutils import Vector

LAB = "/Users/sourabh/Desktop/sourabh-anime/lab/blender-walk"
META = json.load(open(LAB + "/parts7/parts.json"))
PV = META["pivots"]
CELL = 5
SC_NAME = "SideWalk"
WIN_W, WIN_H = 1500, 1700


def W(x, y, d=0.0):
    return Vector((x / 100.0, d, (1536.0 - y) / 100.0))


# ---------- scene (only this scene's own objects are touched) ----------
sc = bpy.data.scenes.get(SC_NAME)
if sc:
    for ob in list(sc.collection.all_objects):
        bpy.data.objects.remove(ob, do_unlink=True)
else:
    sc = bpy.data.scenes.new(SC_NAME)
bpy.context.window_manager.windows[0].scene = sc
r = sc.render
r.resolution_x, r.resolution_y, r.resolution_percentage = WIN_W, WIN_H, 100
r.fps = 24
sc.frame_start, sc.frame_end = 1, 96
try:
    r.engine = "BLENDER_EEVEE"
except TypeError:
    r.engine = "BLENDER_EEVEE_NEXT"
r.film_transparent = True
r.filter_size = 0.0
sc.view_settings.view_transform = "Standard"
sc.view_settings.look = "None"
r.image_settings.file_format = "PNG"
r.image_settings.color_mode = "RGBA"
r.image_settings.color_depth = "8"
try:
    sc.eevee.taa_render_samples = 8
except Exception:
    pass

cd = bpy.data.cameras.get("SW_cam") or bpy.data.cameras.new("SW_cam")
cd.type = "ORTHO"
cd.ortho_scale = max(WIN_W, WIN_H) / 100.0
cam = bpy.data.objects.new("SW_cam", cd)
sc.collection.objects.link(cam)
cam.rotation_euler = (math.radians(90), 0, 0)
cam.location = (PV["hip"][0] / 100.0, -30.0, (1536 - 740) / 100.0)
sc.camera = cam


def image_material(name, path):
    img = bpy.data.images.load(path, check_existing=True)
    img.reload()
    img.colorspace_settings.name = "sRGB"
    img.alpha_mode = "STRAIGHT"
    m = bpy.data.materials.get("SW_" + name) or bpy.data.materials.new("SW_" + name)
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
    m.use_transparency_overlap = False
    return m, img


def grid_mesh(name, depth):
    x0, y0, x1, y1 = META["parts"][name]["bbox"]
    m, img = image_material(name, LAB + "/parts7/" + name + ".png")
    w, h = img.size
    a = np.array(img.pixels[:], dtype=np.float32).reshape(h, w, 4)[::-1, :, 3]  # row 0 = top
    nx, ny = math.ceil(w / CELL), math.ceil(h / CELL)
    occ = np.zeros((ny, nx), bool)
    for j in range(ny):
        for i in range(nx):
            occ[j, i] = a[j * CELL:(j + 1) * CELL, i * CELL:(i + 1) * CELL].max() > 0.004
    occ2 = occ.copy()
    occ2[1:] |= occ[:-1]; occ2[:-1] |= occ[1:]
    o3 = occ2.copy(); occ2[:, 1:] |= o3[:, :-1]; occ2[:, :-1] |= o3[:, 1:]
    verts, vidx, faces = [], {}, []

    def v(i, j):
        if (i, j) not in vidx:
            vidx[(i, j)] = len(verts)
            verts.append(((x0 + i * CELL) / 100.0, 0.0, (1536.0 - (y0 + j * CELL)) / 100.0))
        return vidx[(i, j)]

    for j in range(ny):
        for i in range(nx):
            if occ2[j, i]:
                faces.append((v(i, j + 1), v(i + 1, j + 1), v(i + 1, j), v(i, j)))
    me = bpy.data.meshes.new("SW_" + name)
    me.from_pydata(verts, [], faces)
    uvl = me.uv_layers.new(name="UVMap")
    for poly in me.polygons:
        for li in poly.loop_indices:
            co = verts[me.loops[li].vertex_index]
            uvl.data[li].uv = ((co[0] * 100 - x0) / w, 1.0 - ((1536 - co[2] * 100) - y0) / h)
    me.materials.append(m)
    ob = bpy.data.objects.new("SW_" + name, me)
    ob.location.y = depth  # ortho camera at -Y: smaller y = nearer = drawn on top
    sc.collection.objects.link(ob)
    return ob


# ---------- armature ----------
def P(k):
    return PV[k]


def up(k, n=40):
    return [P(k)[0], P(k)[1] - n]


B = {  # name: (head px, tail px, parent)
    "root": (P("hip"), up("hip", 60), None),
    "pelvis": (P("hip"), P("spine"), "root"),
    "spine": (P("spine"), P("chest"), "pelvis"),
    "chest": (P("chest"), P("neck"), "spine"),
    "neck": (P("neck"), P("head"), "chest"),
    "head": (P("head"), [500, 40], "neck"),
    "hair_back": (P("hair_back"), [380, 160], "head"),
    "hair_top": (P("hair_top"), [470, 0], "head"),
    "hair_front": (P("hair_front"), [610, 110], "head"),
    "near_thigh": (P("hip"), P("near_knee"), "pelvis"),
    "near_shin": (P("near_knee"), P("near_ankle"), "near_thigh"),
    "near_foot": (P("near_ankle"), P("near_ball"), "near_shin"),
    "near_toe": (P("near_ball"), P("near_toe"), "near_foot"),
    "far_thigh": (P("far_hip"), P("far_knee"), "pelvis"),
    "far_shin": (P("far_knee"), P("far_ankle"), "far_thigh"),
    "far_foot": (P("far_ankle"), P("far_ball"), "far_shin"),
    "far_toe": (P("far_ball"), P("far_toe"), "far_foot"),
    "near_upperarm": (P("near_shoulder"), P("near_elbow"), "chest"),
    "near_forearm": (P("near_elbow"), P("near_hand"), "near_upperarm"),
    "far_upperarm": (P("far_shoulder"), P("far_elbow"), "chest"),
    "far_forearm": (P("far_elbow"), P("far_hand"), "far_upperarm"),
    "near_hand": (P("near_wrist"), P("near_hand"), "near_forearm"),
    "far_hand": (P("far_wrist"), P("far_hand"), "far_forearm"),
    "near_tube": (P("hip"), [430, 1045], "pelvis"),
    "far_tube": (P("far_hip"), [505, 1045], "pelvis"),
    "near_sleeve": (P("near_shoulder"), [505, 545], "chest"),
    "far_sleeve": (P("far_shoulder"), [385, 540], "chest"),
    "hem": ([480, 660], [480, 780], "pelvis"),
    "near_sole": (P("near_ball"), P("near_heel"), "near_foot"),
    "far_sole": (P("far_ball"), P("far_heel"), "far_foot"),
}
ad = bpy.data.armatures.new("SW_rig")
rig = bpy.data.objects.new("SW_rig", ad)
rig.location.y = 0.0
sc.collection.objects.link(rig)
ad.display_type = "STICK"
rig.show_in_front = True
win = bpy.context.window_manager.windows[0]
with bpy.context.temp_override(window=win, scene=sc, view_layer=sc.view_layers[0], active_object=rig, object=rig):
    sc.view_layers[0].objects.active = rig
    bpy.ops.object.mode_set(mode="EDIT")
    for n, (hd, tl, par) in B.items():
        eb = ad.edit_bones.new(n)
        eb.head = W(*hd); eb.tail = W(*tl); eb.roll = 0
    for n, (hd, tl, par) in B.items():
        if par:
            ad.edit_bones[n].parent = ad.edit_bones[par]
            ad.edit_bones[n].use_connect = False
    bpy.ops.object.mode_set(mode="OBJECT")
for pb in rig.pose.bones:
    pb.rotation_mode = "QUATERNION"


# ---------- scripted weights (source px coords) ----------
def sm(e0, e1, x):
    t = np.clip((x - e0) / (e1 - e0), 0, 1)
    return t * t * (3 - 2 * t)


def along(X, Y, a, b):
    """Distance along the a->b axis of points (X, Y)."""
    ax, ay = PV[a]; bx, by = PV[b]
    d = np.array([bx - ax, by - ay], float); L = np.linalg.norm(d); d /= L
    return (X - ax) * d[0] + (Y - ay) * d[1], L


def limb_leg(s, X, Y):
    hipk = "hip" if s == "near" else "far_hip"
    t, Lt = along(X, Y, hipk, s + "_knee")
    shin = sm(Lt - 32, Lt + 32, t)  # knee band +-32 px along the thigh axis
    ank_y = PV[s + "_ankle"][1]
    foot = sm(ank_y - 38, ank_y + 4, Y)  # ankle band
    bx = PV[s + "_ball"][0]
    toe = foot * sm(bx - 14, bx + 14, X) * sm(ank_y + 15, ank_y + 40, Y)
    foot = foot - toe
    return {s + "_thigh": (1 - shin) * (1 - foot - toe), s + "_shin": shin * (1 - foot - toe), s + "_foot": foot, s + "_toe": toe}


def limb_arm(s, X, Y):
    t, Lu = along(X, Y, s + "_shoulder", s + "_elbow")
    fo = sm(Lu - 28, Lu + 28, t)
    return {s + "_upperarm": 1 - fo, s + "_forearm": fo}


def weights(name, X, Y):
    if name == "hair":
        cx, cy = PV["head_centre"]
        rr = sm(45, 90, np.hypot(X - cx, Y - cy))
        front = sm(530, 560, X)
        top = (1 - front) * sm(80, 55, Y)
        back = (1 - front) * (1 - top) * sm(480, 455, X)
        w = {"hair_front": rr * front, "hair_top": rr * top, "hair_back": rr * back}
        w["head"] = np.clip(1 - sum(w.values()), 0, 1)
        return w
    if name == "head":
        return {"head": np.ones_like(X)}
    if name == "neck":
        n = sm(305, 275, Y)
        return {"neck": n, "chest": 1 - n}
    if name == "torso":
        c = sm(620, 520, Y); p = sm(680, 750, Y)  # lower shirt = the hem flap (rigid below 750)
        return {"chest": c, "hem": p, "spine": np.clip(1 - c - p, 0, 1)}
    # shorts: the waist stays on the pelvis, each leg tube is rigid on its own bone below a soft fabric band
    # (the band takes the fold/stretch at the hip, so no gap opens at the cut between waist and tube)
    seam = 485 + (Y - 900) * 0.1
    if name == "shorts_near":
        # the front waist piece (right of the seam, above y 885) stays put; below it the whole tube is rigid
        t = sm(850, 930, Y) * np.maximum(sm(seam + 12, seam - 4, X), sm(882, 892, Y))
        return {"pelvis": 1 - t, "near_tube": t}
    if name == "far_tube":
        t = sm(880, 960, Y)
        return {"pelvis": 1 - t, "far_tube": t}
    if name == "near_sleeve_in":
        name = "near_sleeve"
    if name.endswith("_sleeve"):
        s = name.split("_")[0]
        t = sm(370, 440, Y)  # shoulder seam region blends to the chest; the sleeve body is rigid
        return {"chest": 1 - t, s + "_sleeve": t}
    if name == "back_fill":
        return {"chest": np.ones_like(X)}
    if name.endswith("_sole"):
        return {name: np.ones_like(X)}
    if name.endswith("_thigh"):
        return {name: np.ones_like(X)}
    if name.endswith("_shin"):
        return {name: np.ones_like(X)}
    if name.endswith("_foot"):
        s = name.split("_")[0]
        ank_y = PV[s + "_ankle"][1]; bx = PV[s + "_ball"][0]
        t = sm(bx - 14, bx + 14, X) * sm(ank_y + 15, ank_y + 40, Y)  # toes on the toe bone (as v2 to v4)
        return {s + "_foot": 1 - t, s + "_toe": t}
    if name.endswith("_fore"):
        return {name.split("_")[0] + "_forearm": np.ones_like(X)}
    if name.endswith("_hand"):
        return {name: np.ones_like(X)}
    if name.endswith("_arm"):
        return {name.split("_")[0] + "_upperarm": np.ones_like(X)}
    if False:
        return limb_arm(name.split("_")[0], X, Y)
    raise KeyError(name)


nverts = 0
for k, n in enumerate(META["order"]):
    ob = grid_mesh(n, 0.02 * (len(META["order"]) - k))
    co = np.array([v.co[:] for v in ob.data.vertices])
    X, Y = co[:, 0] * 100, 1536 - co[:, 2] * 100
    for bone, w in weights(n, X, Y).items():
        vg = ob.vertex_groups.new(name=bone)
        w = np.broadcast_to(w, X.shape)
        for i in np.nonzero(w > 1e-4)[0]:
            vg.add([int(i)], float(w[i]), "REPLACE")
    mod = ob.modifiers.new("Armature", "ARMATURE")
    mod.object = rig
    nverts += len(ob.data.vertices)

for area in win.screen.areas:
    if area.type == "VIEW_3D":
        sp = area.spaces.active
        sp.region_3d.view_perspective = "CAMERA"
        try:
            sp.shading.type = "MATERIAL"
        except TypeError:
            sp.shading.type = "SOLID"
        area.tag_redraw()
print("SideWalk built:", len(sc.collection.objects), "objects,", nverts, "verts")
