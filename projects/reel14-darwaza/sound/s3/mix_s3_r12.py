"""Reel 14 Darwaza r12 (BUILD-R12-BRIEF.md, qa-audio #4): scene 3's honk ALONE, exactly as mix_s3_r7.py places it
(same file, slice, level, outside reverb, pan, start/end fades and master gain), so mix_r12.py can take it off her
"Beta" (subtract) and put it in the gap after her line (add). mix_s3_r7.py is untouched; this runs its code up to the
foley bus and writes stems/r12/honk.wav (the scene 3 local clock, the same gain as stems/r7/fx.wav).
Run from this folder: ../../../../.venv-voice/bin/python mix_s3_r12.py
"""
import json
src = open("mix_s3_r7.py").read()
src = src[:src.index("# ---------------- master")]
g = {"__name__": "mix_s3_r7_head"}
exec(compile(src, "mix_s3_r7.py(head)", "exec"), g)
np, T, Bus, db = g["np"], g["T"], g["Bus"], g["db"]
gain = json.load(open("scene3-r7.json"))["master_db"]
hb = Bus()
hb.put(g["lvl"](g["h2"], -9) + g["wet"](g["lvl"](g["h2"], -9), g["IR_OUT"], -14), T["honk1"], 0.3)
tt = g["tt"]
startf = np.clip(tt / 0.01, 0, 1)[:, None]
endf = np.cos(np.clip((tt - T["out"]) / 0.70, 0, 1) * np.pi / 2)[:, None]
a = hb.arr() * startf * endf * db(gain)
import os
os.makedirs("stems/r12", exist_ok=True)
g["write"] = None
import subprocess
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f64le", "-ar", str(g["SR"]), "-ac", "2", "-i", "-", "-c:a", "pcm_f32le",
                "stems/r12/honk.wav"], input=a[: int(g["END"] * g["SR"])].astype(np.float64).tobytes(), check=True)
json.dump({"honk1_local_s": T["honk1"], "gain_db": gain}, open("stems/r12/honk.json", "w"))
print("honk at", T["honk1"], "gain", gain)
