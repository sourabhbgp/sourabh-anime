# Bake the cloak (frame stepping, in-memory cache) and render frames in the same process.
# Run: blender -b -y cloak.blend --python 07_bake_render.py -- <out_dir> <frames: "73,79,85" or "73-192"> [pct] [bake_end]
import bpy, sys, time, pathlib
A = sys.argv[sys.argv.index("--") + 1:]
OUT = pathlib.Path(A[0]); OUT.mkdir(parents=True, exist_ok=True)
spec = A[1]
if "-" in spec: a, b = map(int, spec.split("-")); FR = list(range(a, b + 1))
else: FR = [int(x) for x in spec.split(",")]
PCT = int(A[2]) if len(A) > 2 else 50
END = int(A[3]) if len(A) > 3 else max(FR)
sc = bpy.context.scene
sc.render.resolution_percentage = PCT
cl = sc.objects["Cloak"].modifiers["cloth"]
cl.settings.quality = cl.settings.quality          # mark the cache outdated so the bake below really simulates
sc.frame_set(sc.frame_start)
t0 = time.time()
for f in range(sc.frame_start, END + 1):
    sc.frame_set(f)
    if f % 24 == 0: print(f"BAKE frame {f} {time.time() - t0:.0f}s", flush=True)
tb = time.time() - t0
print(f"BAKE_DONE {END - sc.frame_start + 1} frames in {tb:.1f}s ({tb / (END - sc.frame_start + 1):.2f} s/frame)", flush=True)
t1 = time.time()
for f in FR:
    sc.frame_set(f)
    sc.render.filepath = str(OUT / f"f_{f:04d}.png")
    bpy.ops.render.render(write_still=True)
tr = time.time() - t1
print(f"RENDER_DONE {len(FR)} frames in {tr:.1f}s ({tr / len(FR):.2f} s/frame)", flush=True)
