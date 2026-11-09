# Stage 0 anime look: two-tone toon materials (Shader to RGB -> constant ramp), flat unlit hair and eyes,
# inverted-hull black outlines, one sun, orthographic side camera on his right side (gold eye visible),
# tall transparent frame for a 2D tilt in the compositor.
import bpy, math
from mathutils import Vector

sc = bpy.data.scenes["WalkTest"]

def lin(hexs):
    h = hexs.lstrip("#"); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c] + [1.0]

def toon(m, lit_hex, shadow_mul=0.62, shadow_tint=(0.92, 0.9, 1.05), flat=False):
    m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial"); em = nt.nodes.new("ShaderNodeEmission")
    nt.links.new(em.outputs[0], out.inputs[0])
    lit = lin(lit_hex)
    if flat:
        em.inputs["Color"].default_value = lit; return
    dif = nt.nodes.new("ShaderNodeBsdfDiffuse"); s2r = nt.nodes.new("ShaderNodeShaderToRGB")
    ramp = nt.nodes.new("ShaderNodeValToRGB"); ramp.color_ramp.interpolation = "CONSTANT"
    sh = [lit[i] * shadow_mul * shadow_tint[i] for i in range(3)] + [1]
    ramp.color_ramp.elements[0].color = sh; ramp.color_ramp.elements[1].color = lit
    ramp.color_ramp.elements[1].position = 0.18
    nt.links.new(dif.outputs[0], s2r.inputs[0]); nt.links.new(s2r.outputs["Color"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], em.inputs["Color"])

M = bpy.data.materials
toon(M["Skin"], "#D69467"); toon(M["TeeNavy"], "#25356B", 0.6); toon(M["Mustard"], "#E2A72E")
toon(M["Shorts"], "#2A2A2E", 0.55); toon(M["Sole"], "#F4F4F0", 0.8); toon(M["Strap"], "#25356B")
toon(M["Hair"], "#141418", flat=True); toon(M["EyeGold"], "#EAA81A", flat=True); toon(M["EyeBrown"], "#663928", flat=True)

ol = M.get("Outline") or M.new("Outline"); toon(ol, "#141012", flat=True); ol.use_backface_culling = True
for o in sc.objects:
    if not o.name.startswith("SI_") or o.type != "MESH": continue
    if ol.name not in [m.name for m in o.data.materials if m]: o.data.materials.append(ol)
    idx = [m.name for m in o.data.materials].index(ol.name)
    sol = o.modifiers.get("outline") or o.modifiers.new("outline", "SOLIDIFY")
    sol.thickness = 0.006 if o.name not in ("SI_eye_R", "SI_eye_L") else 0.002
    sol.offset = 1.0; sol.use_flip_normals = True; sol.use_rim = False; sol.material_offset = idx
    for m in o.data.materials:
        if m and m.name != ol.name: m.use_backface_culling = False

# light: one sun, front-right of him, from above
sun = sc.objects.get("Sun")
if not sun:
    sun = bpy.data.objects.new("Sun", bpy.data.lights.new("Sun", "SUN")); sc.collection.objects.link(sun)
sun.data.energy = 3.0; sun.rotation_euler = (math.radians(50), 0, math.radians(-120))

# camera: orthographic, on his right side (-X), looking +X; tall frame covers 2.1 m of height
cam = sc.objects.get("SideCam")
if not cam:
    cam = bpy.data.objects.new("SideCam", bpy.data.cameras.new("SideCam")); sc.collection.objects.link(cam)
cam.data.type = "ORTHO"; cam.data.ortho_scale = 2.1
cam.location = (-6, 0, 0.98); cam.rotation_euler = (math.radians(90), 0, math.radians(-90))
sc.camera = cam
r = sc.render
r.engine = "BLENDER_EEVEE"; r.resolution_x, r.resolution_y = 1620, 3240; r.resolution_percentage = 100
r.film_transparent = True; r.image_settings.file_format = "PNG"; r.image_settings.color_mode = "RGBA"
sc.view_settings.view_transform = "Standard"
try: sc.eevee.taa_render_samples = 16
except Exception: pass
print("look set; camera", cam.location[:], "ortho", cam.data.ortho_scale)
