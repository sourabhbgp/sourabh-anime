"""Blender multiplane shot: rigid art layers at three depths, a slow camera push, light, dust, depth of field.

Run headless (Blender is installed globally in /Applications):
  /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup -P build.py -- <shot> [seconds]
Writes PNG frames to out/<shot>/ ; mux with ffmpeg (see README).

Every layer is a flat image on a plane: nothing bends (rule: no part warps). Planes are sized so that at the
first frame all three project exactly onto the original panel, so frame 0 looks like the panel itself.
"""
import math
import random
import sys

import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector

HERE = __file__.rsplit("/", 1)[0] + "/"

SHOTS = {
    "bed-sad": dict(
        size=(1440, 2555),
        face=(180, 1290),          # push anchor (pixels in the panel): her face
        glow=(190, 1340, 430),     # warm phone glow: centre x, y, radius (px)
        glow_on=(0.30, 0.80),      # she wakes the phone: glow fades in between these seconds
        seconds=2.2,
    ),
    "dark": dict(
        size=(1440, 2595),
        face=(260, 1300),
        glow=None,                 # phone face down: no glow
        seconds=1.8,
    ),
}

DEPTH = {"bg": 10.0, "mid": 7.5, "fg": 6.0}
START_ZOOM = 1.03     # the panels carry a thin white gutter line; the reel pushes start at 1.03 to hide it
PUSH = 0.24           # camera dolly in metres (bg 1.024x, mid 1.033x, fg 1.042x)
FSTOP = 1.0
GLOW = 0.10          # phone glow strength (0.30 and 0.16 washed her face out)
FPS = 30
RES = (1080, 1920)
LENS, SENSOR_H = 50.0, 36.0


def clear():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def image_material(name, path, alpha=True):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    tex = nt.nodes.new("ShaderNodeTexImage")
    tex.image = bpy.data.images.load(path)
    tex.interpolation = "Cubic"
    tex.extension = "CLIP"
    emi = nt.nodes.new("ShaderNodeEmission")
    nt.links.new(tex.outputs["Color"], emi.inputs["Color"])
    if alpha:
        tr = nt.nodes.new("ShaderNodeBsdfTransparent")
        mix = nt.nodes.new("ShaderNodeMixShader")
        nt.links.new(tex.outputs["Alpha"], mix.inputs["Fac"])
        nt.links.new(tr.outputs[0], mix.inputs[1])
        nt.links.new(emi.outputs[0], mix.inputs[2])
        nt.links.new(mix.outputs[0], out.inputs["Surface"])
        m.surface_render_method = "BLENDED"
    else:
        nt.links.new(emi.outputs[0], out.inputs["Surface"])
    return m


def glow_material(name, color, strength):
    """Additive soft radial glow (emission added on top, falloff by distance from the plane centre)."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    grad = nt.nodes.new("ShaderNodeTexGradient")
    grad.gradient_type = "SPHERICAL"
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.interpolation = "EASE"
    ramp.color_ramp.elements[0].position = 0.0
    ramp.color_ramp.elements[0].color = (0, 0, 0, 1)
    ramp.color_ramp.elements[1].position = 1.0
    ramp.color_ramp.elements[1].color = (1, 1, 1, 1)
    emi = nt.nodes.new("ShaderNodeEmission")
    emi.inputs["Color"].default_value = (*color, 1)
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    add = nt.nodes.new("ShaderNodeAddShader")
    mul = nt.nodes.new("ShaderNodeMath")
    mul.operation = "MULTIPLY"
    mul.inputs[1].default_value = strength
    # object coords run -0.5..0.5 across the plane; doubled so the spherical gradient reaches 0 at the plane edge
    dbl = nt.nodes.new("ShaderNodeVectorMath")
    dbl.operation = "SCALE"
    dbl.inputs["Scale"].default_value = 2.0
    nt.links.new(tc.outputs["Object"], dbl.inputs[0])
    nt.links.new(dbl.outputs[0], grad.inputs["Vector"])
    nt.links.new(grad.outputs["Fac"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], mul.inputs[0])
    nt.links.new(mul.outputs[0], emi.inputs["Strength"])
    nt.links.new(tr.outputs[0], add.inputs[0])
    nt.links.new(emi.outputs[0], add.inputs[1])
    nt.links.new(add.outputs[0], out.inputs["Surface"])
    m.surface_render_method = "BLENDED"
    return m, mul.inputs[1]


def plane(name, w, h, loc, mat):
    bpy.ops.mesh.primitive_plane_add(size=1, location=loc)
    o = bpy.context.active_object
    o.name = name
    o.scale = (w, h, 1)
    o.data.materials.append(mat)
    return o


def ease(t):
    return 0.5 - 0.5 * math.cos(math.pi * max(0.0, min(1.0, t)))


def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    shot = argv[0] if argv else "bed-sad"
    S = SHOTS[shot]
    seconds = float(argv[1]) if len(argv) > 1 else S["seconds"]
    nframes = round(seconds * FPS)
    pw, ph = S["size"]

    clear()
    sc = bpy.context.scene
    sc.render.engine = "BLENDER_EEVEE"
    sc.render.resolution_x, sc.render.resolution_y = RES
    sc.render.fps = FPS
    sc.frame_start, sc.frame_end = 0, nframes - 1
    try:
        sc.view_settings.view_transform = "Standard"
    except TypeError:
        pass
    sc.render.film_transparent = False
    sc.world = bpy.data.worlds.new("w")
    sc.world.color = (0, 0, 0)

    cam_data = bpy.data.cameras.new("cam")
    cam_data.lens, cam_data.sensor_fit, cam_data.sensor_height = LENS, "VERTICAL", SENSOR_H
    cam_data.clip_start, cam_data.clip_end = 0.1, 100
    cam = bpy.data.objects.new("cam", cam_data)
    sc.collection.objects.link(cam)
    sc.camera = cam
    cam.location = (0, 0, 0)

    # frame height at distance d (metres); the panel fills START_ZOOM of it at frame 0
    tan_half = (SENSOR_H / 2) / LENS

    def panel_dims(d):
        hgt = 2 * d * tan_half * START_ZOOM
        return hgt * pw / ph, hgt

    def px_to_world(px, py, d):
        w, h = panel_dims(d)
        return (px / pw - 0.5) * w, (0.5 - py / ph) * h

    layers = {}
    for key in ("bg", "mid", "fg"):
        d = DEPTH[key]
        w, h = panel_dims(d)
        mat = image_material(key, f"{HERE}layers/{shot}-{key}.png", alpha=key != "bg")
        layers[key] = plane(key, w, h, (0, 0, -d), mat)

    # phone glow: just in front of the mid layer, fades in when she wakes the phone
    if S["glow"]:
        gx, gy, gr = S["glow"]
        dg = DEPTH["mid"] - 0.02
        wx, wy = px_to_world(gx, gy, dg)
        rw = panel_dims(dg)[0] * gr / pw
        gmat, gstr = glow_material("glow", (1.0, 0.62, 0.32), 0.0)
        plane("glow", 2 * rw, 2 * rw, (wx, wy, -dg), gmat)
        on0, on1 = S["glow_on"]
        for f in range(nframes):
            t = f / FPS
            gstr.default_value = GLOW * ease((t - on0) / (on1 - on0))
            gstr.keyframe_insert("default_value", frame=f)

    # dust motes in the air between the bed and the camera: tiny, faint, slow, never looping
    rnd = random.Random(7)
    dmat, _ = glow_material("dust", (0.75, 0.82, 1.0), 0.35)
    for i in range(14):
        d = rnd.uniform(5.0, 7.2)
        x, y = px_to_world(rnd.uniform(200, 1440), rnd.uniform(300, 1700), d)
        s = rnd.uniform(0.02, 0.045)
        o = plane(f"dust{i}", s, s, (x, y, -d), dmat)
        vx, vy = rnd.uniform(-0.02, 0.02), rnd.uniform(0.005, 0.03)
        for f in (0, nframes - 1):
            t = f / FPS
            o.location = (x + vx * t, y + vy * t, -d)
            o.keyframe_insert("location", frame=f)

    # camera: dolly in, translating so the face (on the mid layer) stays put on screen = a push anchored on her
    fx, fy = px_to_world(*S["face"], DEPTH["mid"])
    for f in range(nframes):
        dz = PUSH * ease(f / (nframes - 1))
        cam.location = (fx * dz / DEPTH["mid"], fy * dz / DEPTH["mid"], -dz)
        cam.keyframe_insert("location", frame=f)

    cam_data.dof.use_dof = True
    cam_data.dof.aperture_fstop = FSTOP
    cam_data.dof.focus_distance = DEPTH["mid"]  # refocused per frame below
    for f in range(nframes):
        dz = PUSH * ease(f / (nframes - 1))
        cam_data.dof.focus_distance = DEPTH["mid"] - dz
        cam_data.dof.keyframe_insert("focus_distance", frame=f)

    # guard: no layer edge may enter the frame on any frame
    for f in (0, nframes // 2, nframes - 1):
        sc.frame_set(f)
        for key, o in layers.items():
            for cx, cy in ((-0.5, -0.5), (0.5, -0.5), (-0.5, 0.5), (0.5, 0.5)):
                p = world_to_camera_view(sc, cam, o.matrix_world @ Vector((cx, cy, 0)))
                inside = 0.0 < p.x < 1.0 and 0.0 < p.y < 1.0
                edge_in = (cx < 0 and p.x > 0) or (cx > 0 and p.x < 1) or (cy < 0 and p.y > 0) or (cy > 0 and p.y < 1)
                assert not inside and not edge_in, f"{key} edge visible at frame {f}: {tuple(round(v, 3) for v in p)}"

    sc.render.image_settings.file_format = "PNG"
    sc.render.filepath = f"{HERE}out/{shot}{'-%gs' % seconds if len(argv) > 1 else ''}/f_"
    bpy.ops.render.render(animation=True)
    print("DONE", shot, nframes)


main()
