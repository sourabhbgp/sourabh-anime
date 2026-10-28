"""side_v7 step 5 (plan parts7) side_v6 step 5 (plan parts6, hand bones) (14_animate_v2.py reading parts7/plan.json) (from 05_animate.py; runs INSIDE the live Blender): key scene SideWalk from parts4/plan.json, on ones (every frame keyed,
LINEAR). Bone keys: root location (hip path), every other bone a rotation about the camera axis equal to
(its world angle change) - (its parent's world angle change). Camera x = hip x + CAM_LEAD, on ones.

Run: python3 ~/Desktop/blender-experiments/tools/bl.py tools/54_animate_v7.py
Camera x = the plan's cam (constant speed); the hip surges +-6 % around it.
"""
import bpy, json, math
from mathutils import Vector, Quaternion
from bpy_extras import anim_utils

LAB = "/Users/sourabh/Desktop/sourabh-anime/lab/blender-walk"
PLAN = json.load(open(LAB + "/parts7/plan.json"))
CAM_LEAD = 0.0
sc = bpy.data.scenes["SideWalk"]
rig = sc.objects["SW_rig"]
cam = sc.objects["SW_cam"]
PARENT = {"pelvis": None, "spine": "pelvis", "chest": "spine", "neck": "chest", "head": "neck",
          "hair_back": "head", "hair_top": "head", "hair_front": "head",
          "near_thigh": "pelvis", "near_shin": "near_thigh", "near_foot": "near_shin", "near_toe": "near_foot",
          "far_thigh": "pelvis", "far_shin": "far_thigh", "far_foot": "far_shin", "far_toe": "far_foot",
          "near_upperarm": "chest", "near_forearm": "near_upperarm", "far_upperarm": "chest", "far_forearm": "far_upperarm",
          "near_tube": "pelvis", "far_tube": "pelvis", "near_sleeve": "chest", "far_sleeve": "chest", "hem": "pelvis",
          "near_sole": "near_foot", "far_sole": "far_foot", "near_hand": "near_forearm", "far_hand": "far_forearm"}

for ob in (rig, cam):
    ob.animation_data_clear()
for pb in rig.pose.bones:
    pb.location = (0, 0, 0); pb.rotation_quaternion = (1, 0, 0, 0)

view_axis = Vector((0, -1, 0))  # toward the camera: CCW in the picture
axis_local = {n: (rig.data.bones[n].matrix_local.to_3x3().inverted() @ view_axis).normalized() for n in PARENT}
root_m = rig.data.bones["root"].matrix_local.to_3x3().inverted()

for fr in PLAN["frames"]:
    f = fr["f"]
    Wd = fr["world"]
    dx, dy = fr["root"]
    pr = rig.pose.bones["root"]
    pr.location = root_m @ Vector((dx / 100.0, 0, dy / 100.0))
    pr.keyframe_insert("location", frame=f)
    for n, par in PARENT.items():
        a = Wd[n] - (Wd[par] if par else 0.0)
        pb = rig.pose.bones[n]
        pb.rotation_quaternion = Quaternion(axis_local[n], math.radians(a))
        pb.keyframe_insert("rotation_quaternion", frame=f)
    cam.location.x = (fr["cam"] + CAM_LEAD) / 100.0
    cam.keyframe_insert("location", index=0, frame=f)

for ob in (rig, cam):
    act = ob.animation_data.action
    cb = anim_utils.action_get_channelbag_for_slot(act, ob.animation_data.action_slot)
    for fc in cb.fcurves:
        for kp in fc.keyframe_points:
            kp.interpolation = "LINEAR"
sc.frame_set(1)
print("keyed", len(PLAN["frames"]), "frames; v =", PLAN["v"])
