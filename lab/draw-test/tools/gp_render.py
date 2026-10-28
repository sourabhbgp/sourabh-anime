"""Headless Blender: build Grease Pencil v3 drawings from a JSON spec and render them.
Run: Blender -b --factory-startup --python gp_render.py -- spec.json
Spec: {"W":px,"H":px,"bg":[r,g,b],"out":"dir/prefix_","frames":[{"frame":n,"strokes":[
  {"pts":[[x,y],...], "r":[px,...] or px, "color":[r,g,b], "kind":"line"|"fill", "layer":"fill"|"shadow"|"line", "cyclic":bool}]}]}
Pixel coords, y down. One GP keyframe per entry; GP holds it until the next key (on twos = keys 2 apart).
"""
import bpy, json, sys
spec = json.load(open(sys.argv[sys.argv.index("--") + 1]))
W, H = spec["W"], spec["H"]
S = 0.01  # world units per pixel
sc = bpy.context.scene
for o in list(bpy.data.objects):
    bpy.data.objects.remove(o, do_unlink=True)
cam_d = bpy.data.cameras.new("cam"); cam_d.type = "ORTHO"; cam_d.ortho_scale = max(W, H) * S
cam = bpy.data.objects.new("cam", cam_d); sc.collection.objects.link(cam)
cam.location = (0, -10, 0); cam.rotation_euler = (1.5707963, 0, 0); sc.camera = cam
sc.render.resolution_x, sc.render.resolution_y = W, H
sc.render.resolution_percentage = int(spec.get("percent", 100))
sc.view_settings.view_transform = "Standard"
sc.render.film_transparent = bool(spec.get("transparent", False))
w = bpy.data.worlds.new("w"); sc.world = w
w.use_nodes = True
bgn = next(n for n in w.node_tree.nodes if n.type == "BACKGROUND")
bgn.inputs[0].default_value = (*[c ** 2.2 for c in spec.get("bg", [1, 1, 1])], 1)
try:
    sc.eevee.taa_render_samples = 16
except Exception:
    pass
sc.render.image_settings.file_format = "PNG"
sc.render.image_settings.color_mode = "RGBA" if spec.get("transparent") else "RGB"

gp = bpy.data.grease_pencils.new("draw")
gp.stroke_depth_order = "2D"
ob = bpy.data.objects.new("draw", gp); sc.collection.objects.link(ob)
mats = {}
def mat_index(kind, color):
    key = (kind, tuple(round(c, 4) for c in color))
    if key in mats:
        return mats[key]
    m = bpy.data.materials.new(f"{kind}{len(mats)}")
    bpy.data.materials.create_gpencil_data(m)
    g = m.grease_pencil
    lin = (*[c ** 2.2 for c in color], 1.0)
    if kind == "line":
        g.show_stroke, g.show_fill = True, False
        g.color = lin
    else:
        g.show_stroke, g.show_fill = False, True
        g.fill_color = lin
    gp.materials.append(m)
    mats[key] = len(gp.materials) - 1
    return mats[key]

layer_names = ["fill", "shadow", "line", "top"]
layers = {n: gp.layers.new(n) for n in layer_names}
for l in layers.values():
    l.use_lights = False
for f in spec["frames"]:
    by_layer = {n: [] for n in layer_names}
    for s in f["strokes"]:
        by_layer[s.get("layer", "line")].append(s)
    for n in layer_names:
        fr = layers[n].frames.new(f["frame"])
        d = fr.drawing
        strokes = by_layer[n]
        if not strokes:
            continue
        d.add_strokes([len(s["pts"]) for s in strokes])
        if "material_index" not in [a.name for a in d.attributes]:
            d.attributes.new("material_index", "INT", "CURVE")
        if "cyclic" not in [a.name for a in d.attributes]:
            d.attributes.new("cyclic", "BOOLEAN", "CURVE")
        for nm, typ, dom in [("hide_stroke", "BOOLEAN", "CURVE"), ("opacity", "FLOAT", "POINT"), ("fill_id", "INT", "CURVE")]:
            if nm not in [a.name for a in d.attributes]:
                d.attributes.new(nm, typ, dom)
        d.attributes["hide_stroke"].data.foreach_set("value", [s.get("kind") == "fill" for s in strokes])
        # Blender 5.2: a stroke only renders its fill when fill_id != 0 (unique id per fill region)
        d.attributes["fill_id"].data.foreach_set("value", [(i + 1) if s.get("kind") == "fill" else 0 for i, s in enumerate(strokes)])
        d.attributes["opacity"].data.foreach_set("value", [1.0] * sum(len(s["pts"]) for s in strokes))
        d.attributes["material_index"].data.foreach_set("value", [mat_index(s.get("kind", "line"), s["color"]) for s in strokes])
        d.attributes["cyclic"].data.foreach_set("value", [bool(s.get("cyclic", s.get("kind") == "fill")) for s in strokes])
        for st, s in zip(d.strokes, strokes):
            r = s.get("r", 2)
            rs = r if isinstance(r, list) else [r] * len(s["pts"])
            for p, (x, y), rr in zip(st.points, s["pts"], rs):
                p.position = ((x - W / 2) * S, 0, (H / 2 - y) * S)
                p.radius = rr * S
        d.tag_positions_changed()
if spec.get("debug"):
    print("MATS", [(m.name, m.grease_pencil.show_fill, m.grease_pencil.show_stroke) for m in gp.materials], "OBSLOTS", [s.material.name if s.material else None for s in ob.material_slots])
    for n in layer_names:
        for fr in layers[n].frames:
            d = fr.drawing
            print("L", n, fr.frame_number, len(d.strokes), [a.name for a in d.attributes], [s.material_index for s in d.strokes], [s.cyclic for s in d.strokes])
frames = [f["frame"] for f in spec["frames"]]
sc.frame_start, sc.frame_end = min(frames), spec.get("frame_end", max(frames) + 1)
sc.render.filepath = spec["out"]
bpy.ops.render.render(animation=True)
print("RENDERED", sc.frame_start, sc.frame_end)
