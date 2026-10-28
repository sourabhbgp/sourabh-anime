"""Step 2 (runs INSIDE Blender): build scene WalkCutout from parts/ + parts.json.

Run live:  python3 ~/Desktop/blender-experiments/tools/bl.py tools/cutout/02_build.py
Units: 1 Blender unit = 100 px. Pixel (x, y) -> world (x/100, depth, (1080 - y)/100).
Camera: ortho, scale 19.2, looks +Y, frames exactly the 1920x1080 plate.
Each part = a grid mesh (CELL px cells, empty cells dropped) with its own pixels as an unlit texture,
deformed by one armature with scripted vertex weights (no automatic weights).
"""
import bpy, json, os, math
import numpy as np
from mathutils import Vector

FINAL = "/Users/sourabh/Desktop/sourabh-anime/projects/youtube-01-intro/final"
CUT = FINAL + "/art/wip/cutout"
META = json.load(open(CUT + "/parts.json"))
CELL = 6
SC_NAME = "WalkCutout"


def px(x, y, d=0.0):
    return Vector((x / 100.0, d, (1080.0 - y) / 100.0))


# ---------- scene ----------
sc = bpy.data.scenes.get(SC_NAME)
if sc:  # rebuild clean, only this scene's own data
    for ob in list(sc.collection.all_objects):
        bpy.data.objects.remove(ob, do_unlink=True)
else:
    sc = bpy.data.scenes.new(SC_NAME)
bpy.context.window_manager.windows[0].scene = sc
sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 1920, 1080, 100
sc.render.fps = 24
sc.frame_start, sc.frame_end = 1, 72
sc.render.engine = "BLENDER_EEVEE"
sc.render.film_transparent = True
sc.render.filter_size = 0.0
sc.view_settings.view_transform = "Standard"
sc.view_settings.look = "None"
sc.view_settings.exposure = 0
sc.view_settings.gamma = 1
sc.render.image_settings.file_format = "PNG"
sc.render.image_settings.color_mode = "RGBA"
sc.render.image_settings.color_depth = "8"
try:
    sc.eevee.taa_render_samples = 16
except Exception:
    pass

cam_data = bpy.data.cameras.new("WC_cam")
cam_data.type = "ORTHO"
cam_data.ortho_scale = 19.2
cam = bpy.data.objects.new("WC_cam", cam_data)
sc.collection.objects.link(cam)
cam.location = (9.6, -20.0, 5.4)
cam.rotation_euler = (math.radians(90), 0, 0)
sc.camera = cam


def image_material(name, path, interp="Linear"):
    img = bpy.data.images.load(path, check_existing=True)
    img.reload()
    img.colorspace_settings.name = "sRGB"
    img.alpha_mode = "STRAIGHT"
    m = bpy.data.materials.get("WC_" + name) or bpy.data.materials.new("WC_" + name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    tex = nt.nodes.new("ShaderNodeTexImage"); tex.image = img; tex.interpolation = interp; tex.extension = "CLIP"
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


def grid_mesh(name, path, bbox, depth):
    """Grid of CELL px quads over the part image; drop cells with no alpha (1-cell margin)."""
    m, img = image_material(name, path)
    w, h = img.size
    a = np.array(img.pixels[:], dtype=np.float32).reshape(h, w, 4)[::-1, :, 3]  # row 0 = top
    nx, ny = math.ceil(w / CELL), math.ceil(h / CELL)
    occ = np.zeros((ny, nx), bool)
    for j in range(ny):
        for i in range(nx):
            occ[j, i] = a[j * CELL:(j + 1) * CELL, i * CELL:(i + 1) * CELL].max() > 0.004
    occ2 = occ.copy()
    occ2[1:] |= occ[:-1]; occ2[:-1] |= occ[1:]; occ2[:, 1:] |= occ2[:, :-1].copy(); occ2[:, :-1] |= occ2[:, 1:].copy()
    x0, y0 = bbox[0], bbox[1]
    verts, vidx, faces, uvs = [], {}, [], []

    def v(i, j):
        if (i, j) not in vidx:
            u = min(i * CELL, w); t = min(j * CELL, h)
            vidx[(i, j)] = len(verts)
            verts.append(((x0 + u) / 100.0, 0.0, (1080.0 - (y0 + t)) / 100.0))
        return vidx[(i, j)]

    for j in range(ny):
        for i in range(nx):
            if occ2[j, i]:
                faces.append((v(i, j + 1), v(i + 1, j + 1), v(i + 1, j), v(i, j)))
    me = bpy.data.meshes.new("WC_" + name)
    me.from_pydata(verts, [], faces)
    uvl = me.uv_layers.new(name="UVMap")
    for poly in me.polygons:
        for li in poly.loop_indices:
            co = verts[me.loops[li].vertex_index]
            uvl.data[li].uv = ((co[0] * 100 - x0) / w, 1.0 - ((1080 - co[2] * 100) - y0) / h)
    me.materials.append(m)
    ob = bpy.data.objects.new("WC_" + name, me)
    ob.location.y = depth  # depth only orders the layers (ortho)
    sc.collection.objects.link(ob)
    return ob


# ---------- plate (viewing only; the final frames are composited over plate.png in step 4) ----------
pm, pimg = image_material("plate", CUT + "/plate.png")
me = bpy.data.meshes.new("WC_plate")
me.from_pydata([(0, 0, 0), (19.2, 0, 0), (19.2, 0, 10.8), (0, 0, 10.8)], [], [(0, 1, 2, 3)])
uvl = me.uv_layers.new(name="UVMap")
for li, uv in zip(range(4), [(0, 0), (1, 0), (1, 1), (0, 1)]):
    uvl.data[li].uv = uv
me.materials.append(pm)
plate = bpy.data.objects.new("WC_plate", me)
plate.location.y = 1.0
plate.hide_render = True
sc.collection.objects.link(plate)

# ---------- armature: every bone points up (+Z) from its pivot, so local x = screen x, local y = screen up ----------
B = {  # name: (pivot px, parent)
    "root": ((950, 955), None),
    "body": ((950, 520), "root"),
    "hips": ((950, 520), "body"),
    "spine": ((950, 470), "body"),
    "chest": ((950, 330), "spine"),
    "neck": ((950, 190), "chest"),
    "head": ((950, 165), "neck"),
    "hair_c": ((950, 75), "head"),     # crown clump (barely moves)
    "hair_L": ((905, 105), "head"),    # his left side lock
    "hair_R": ((995, 105), "head"),    # his right side lock
    "hair_n": ((950, 135), "head"),    # nape tips (move most)
    "armup.L": ((872, 215), "chest"),
    "armup.R": ((1030, 215), "chest"),
    "armlo.L": ((862, 525), "hips"),
    "armlo.R": ((1052, 545), "hips"),
    "thigh.L": ((905, 560), "hips"),
    "thigh.R": ((998, 560), "hips"),
    "foot.L": ((910, 900), "root"),
    "foot.R": ((985, 920), "root"),
}
ad = bpy.data.armatures.new("WC_rig")
rig = bpy.data.objects.new("WC_rig", ad)
rig.location.y = -0.5
sc.collection.objects.link(rig)
ad.display_type = "STICK"
rig.show_in_front = True
with bpy.context.temp_override(window=bpy.context.window_manager.windows[0], scene=sc,
                               view_layer=sc.view_layers[0], active_object=rig, object=rig):
    bpy.context.view_layer.objects.active = rig
    bpy.ops.object.mode_set(mode="EDIT")
    for n, ((x, y), par) in B.items():
        eb = ad.edit_bones.new(n)
        h = px(x, y, 0) - Vector((0, 0, 0))
        h.y = 0
        eb.head = h
        eb.tail = h + Vector((0, 0, 0.4))
        eb.roll = 0
    for n, (_, par) in B.items():
        if par:
            ad.edit_bones[n].parent = ad.edit_bones[par]
    bpy.ops.object.mode_set(mode="OBJECT")
for pb in rig.pose.bones:
    pb.rotation_mode = "XYZ"


# ---------- parts + scripted weights ----------
def smooth(e0, e1, x):
    t = np.clip((x - e0) / (e1 - e0), 0, 1)
    return t * t * (3 - 2 * t)


def weights(name, X, Y):
    """Return {bone: weight array} for vertices at pixel coords X, Y."""
    if name == "hair":
        # 4 clumps; roots (near the head centre) stay with the head, tips take the clump bone
        r = smooth(20, 70, np.hypot(X - 950, Y - 100))
        sl, sr = smooth(915, 885, X), smooth(985, 1015, X)
        mid = (1 - sl) * (1 - sr)
        w = {"hair_L": r * sl, "hair_R": r * sr, "hair_n": r * mid * smooth(125, 155, Y),
             "hair_c": r * mid * smooth(75, 45, Y)}
        w["head"] = np.clip(1 - sum(w.values()), 0, 1)
        return w
    if name == "neck":  # rides the chest: a neck moving against the collar tore it (v1)
        return {"chest": np.ones_like(X)}
    if name == "shirt":
        c = smooth(330, 250, Y)
        hp = smooth(400, 480, Y)
        return {"chest": c, "hips": hp, "spine": np.clip(1 - c - hp, 0, 1)}
    if name.startswith("arm"):
        s = name[-1]
        # same chest / spine / hips ramp as the shirt, so arm and shirt side never part (v1 gap at frame 15)
        c = smooth(330, 250, Y)
        hp = smooth(400, 480, Y)
        return {"armup." + s: c, "spine": np.clip(1 - c - hp, 0, 1), "armlo." + s: hp}
    if name == "shorts":
        legw = smooth(585, 670, Y)
        side = smooth(935, 965, X)  # 0 = his left, 1 = his right
        return {"hips": 1 - legw, "thigh.L": legw * (1 - side), "thigh.R": legw * side}
    if name.startswith("leg"):
        s = name[3]
        planted = name in ("legR", "legL_plant")  # planted drawing (his right leg) or push-off (his left)
        knee, ank = (735, 895) if planted else (705, 815)
        f = smooth(knee, ank, Y)
        return {"thigh." + s: 1 - f, "foot." + s: f}
    if name.startswith("foot"):
        return {"foot." + name[4]: np.ones_like(X)}
    raise KeyError(name)


DRAW = ["legR", "legR_push", "legL", "legL_plant", "footR", "footR_sole", "footL", "footL_flat", "shorts", "neck", "shirt", "armL", "armR", "hair"]
for k, n in enumerate(DRAW):
    bb = META["parts"][n]["bbox"]
    ob = grid_mesh(n, CUT + "/parts/" + n + ".png", bb, -0.01 * (k + 1))
    co = np.array([v.co[:] for v in ob.data.vertices])
    X, Y = co[:, 0] * 100, 1080 - co[:, 2] * 100
    for bone, w in weights(n, X, Y).items():
        vg = ob.vertex_groups.new(name=bone)
        for i, wi in enumerate(np.broadcast_to(w, X.shape)):
            if wi > 1e-4:
                vg.add([i], float(wi), "REPLACE")
    pass  # no parenting: the Armature modifier alone deforms
    mod = ob.modifiers.new("Armature", "ARMATURE")
    mod.object = rig

# limb drawing swap: the mirrored limb drawings start hidden
for n in ["legR_push", "footR_sole", "legL_plant", "footL_flat"]:
    o = bpy.data.objects["WC_" + n]
    o.hide_render = True
    o.hide_viewport = True

# viewport: look through the camera, material shading
for area in bpy.context.window_manager.windows[0].screen.areas:
    if area.type == "VIEW_3D":
        sp = area.spaces.active
        sp.region_3d.view_perspective = "CAMERA"
        sp.shading.type = "MATERIAL" if "MATERIAL" in [i.identifier for i in sp.shading.bl_rna.properties["type"].enum_items] else "SOLID"
        area.tag_redraw()
print("built", len(sc.collection.objects), "objects;", "verts:",
      sum(len(o.data.vertices) for o in sc.collection.objects if o.type == "MESH"))
