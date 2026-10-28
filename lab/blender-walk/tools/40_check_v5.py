"""side_v5 step 8 (plan parts5; leg probes on the foot pieces) (from 20_check_v2.py: leg probes on the shin pieces; out parts5/check.json) (from 08_check.py, plan = parts5/plan.json, out parts5/check.json; runs INSIDE the live Blender): measured self-check on the EVALUATED (deformed) meshes and bones.

Run: python3 ~/Desktop/blender-experiments/tools/bl.py tools/40_check_v5.py   -> parts5/check.json + printed summary
- foot slide: the deformed sole vertices nearest the drawn heel and ball points, world x/y range during each
  stance run (heel: heel+flat phases, ball: flat+ball phases), in source px and in screen px (x 0.38)
- knee direction: sign of the thigh->shin turn on the evaluated bones (forward only = always >= 0)
- stretch: per-face area ratio deformed/rest on every part (rubber = far from 1)
- arms vs legs: correlation of near upper-arm angle with near thigh angle (opposite = negative)
- bob: hip height range
"""
import bpy, json, math
import numpy as np
from mathutils import Vector

LAB = "/Users/sourabh/Desktop/sourabh-anime/lab/blender-walk"
PLAN = json.load(open(LAB + "/parts5/plan.json"))
PV = json.load(open(LAB + "/parts/parts.json"))["pivots"]
sc = bpy.data.scenes["SideWalk"]
rig = sc.objects["SW_rig"]
dg = bpy.context.evaluated_depsgraph_get()
SH = 0.448


def wpt(x, y):
    return Vector((x / 100.0, 0, (1536 - y) / 100.0))


legs = {s: sc.objects[f"SW_{s}_foot"] for s in ("near", "far")}
soles = {s: sc.objects[f"SW_{s}_sole"] for s in ("near", "far")}
sprobe = {}
for s, ob in soles.items():
    co = np.array([v.co[:] for v in ob.data.vertices])
    sprobe[s] = int(np.argmin(((co - np.array(wpt(*PV[f"{s}_ball"]))) ** 2).sum(1)))
probe = {}
for s, ob in legs.items():
    co = np.array([v.co[:] for v in ob.data.vertices])
    for key in ("heel", "ball"):
        p = np.array(wpt(*PV[f"{s}_{key}"]))
        p[2] += 0.06  # 6 px above the sole line: a vertex inside the sandal
        probe[(s, key)] = int(np.argmin(((co - p) ** 2).sum(1)))
rest_area = {}
for ob in sc.objects:
    if ob.type == "MESH":
        rest_area[ob.name] = np.array([p.area for p in ob.data.polygons])

rows = []
stretch = {n: [1e9, 0] for n in rest_area}
for fr in PLAN["frames"]:
    f = fr["f"]
    sc.frame_set(f)
    dg = bpy.context.evaluated_depsgraph_get()
    row = {"f": f}
    for s, ob in legs.items():
        me = ob.evaluated_get(dg).data
        for key in ("heel", "ball"):
            v = me.vertices[probe[(s, key)]].co
            row[f"{s}_{key}"] = (v.x * 100, v.z * 100)
        row[f"{s}_phase"] = fr[s]["phase"]
        v = soles[s].evaluated_get(dg).data.vertices[sprobe[s]].co
        row[f"{s}_sole"] = (v.x * 100, v.z * 100)
        th = rig.pose.bones[f"{s}_thigh"]; sh = rig.pose.bones[f"{s}_shin"]
        a = (th.tail - th.head); b = (sh.tail - sh.head)
        row[f"{s}_knee"] = math.degrees(math.atan2(a.z, a.x) - math.atan2(b.z, b.x))
        row[f"{s}_knee"] = (row[f"{s}_knee"] + 180) % 360 - 180
        row[f"{s}_thigh_ang"] = math.degrees(math.atan2(a.x, -a.z))
        ua = rig.pose.bones[f"{s}_upperarm"]; u = ua.tail - ua.head
        row[f"{s}_arm_ang"] = math.degrees(math.atan2(u.x, -u.z))
    row["hip_z"] = rig.pose.bones["root"].head.z * 100
    rows.append(row)
    for ob in sc.objects:
        if ob.type != "MESH":
            continue
        me = ob.evaluated_get(dg).data
        ar = np.array([p.area for p in me.polygons]) / np.maximum(rest_area[ob.name], 1e-9)
        stretch[ob.name][0] = min(stretch[ob.name][0], float(ar.min()))
        stretch[ob.name][1] = max(stretch[ob.name][1], float(ar.max()))

res = {"slide": {}, "knee_min": {}, "knee_max": {}}
for s in ("near", "far"):
    for key, phases in (("heel", ("heel", "flat")), ("ball", ("flat", "ball")), ("sole", ("flat", "ball"))):
        worst, run = (0, 0), []
        for r in rows + [{"f": -1, f"{s}_phase": "x"}]:
            if r[f"{s}_phase"] in phases:
                run.append(r[f"{s}_{key}"])
            elif run:
                xs = [p[0] for p in run]; ys = [p[1] for p in run]
                worst = (max(worst[0], max(xs) - min(xs)), max(worst[1], max(ys) - min(ys)))
                run = []
        res["slide"][f"{s}_{key}"] = {"x_src_px": round(worst[0], 2), "y_src_px": round(worst[1], 2),
                                      "x_screen_px": round(worst[0] * SH, 2)}
    ks = [r[f"{s}_knee"] for r in rows]
    res["knee_min"][s], res["knee_max"][s] = round(min(ks), 1), round(max(ks), 1)
for s in ("near", "far"):
    a = np.array([r[f"{s}_arm_ang"] for r in rows]); t = np.array([r[f"{s}_thigh_ang"] for r in rows])
    res[f"{s}_arm_vs_thigh_corr"] = round(float(np.corrcoef(a, t)[0, 1]), 3)
    res[f"{s}_arm_range"] = [round(float(a.min()), 1), round(float(a.max()), 1)]
    res[f"{s}_thigh_range"] = [round(float(t.min()), 1), round(float(t.max()), 1)]
hz = [r["hip_z"] for r in rows]
res["bob_px"] = round(max(hz) - min(hz), 1)
res["bob_pct_h"] = round(100 * (max(hz) - min(hz)) / 1475, 2)
res["stretch_area_ratio"] = {k.replace("SW_", ""): [round(v[0], 2), round(v[1], 2)] for k, v in stretch.items()}
low = min(rows, key=lambda r: r["hip_z"]); high = max(rows, key=lambda r: r["hip_z"])
res["bob_low_frame_in_step"] = (low["f"] - 1) % 12; res["bob_high_frame_in_step"] = (high["f"] - 1) % 12
json.dump({"summary": res, "rows": rows}, open(LAB + "/parts5/check.json", "w"), indent=1)
sc.frame_set(1)
print(json.dumps(res, indent=1))
