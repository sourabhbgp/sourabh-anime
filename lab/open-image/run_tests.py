"""Run open-model image tests from a JSON list, one after another, logging time per image.

Usage: python3 run_tests.py tests.json
Each test: {"id", "engine": "zimg"|"klein", "prompt", "w", "h", "refs": [paths], "strength": float, "seed": int}
- zimg + no refs: Z-Image-Turbo text to image
- zimg + 1 ref: Z-Image-Turbo image to image (strength = how much of the ref is kept)
- klein + refs: FLUX.2-klein-4B edit with up to 4 reference images
- klein + no refs: FLUX.2-klein-4B text to image
Skips tests whose output already exists. Results append to out/results.jsonl.
"""
import json, os, subprocess, sys, time, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
ZIMG = "OsaurusAI/Z-Image-Turbo-mflux-8bit"
KLEIN = "mflux-community/flux2-klein-4b-mflux-q8"


def cmd_for(t, out):
    w, h, seed = str(t.get("w", 768)), str(t.get("h", 1344)), str(t.get("seed", 7))
    refs = [os.path.join(HERE, r) for r in t.get("refs", [])]
    if t["engine"] == "zimg":
        c = ["mflux-generate-z-image-turbo", "-m", ZIMG, "--base-model", "z-image-turbo"]
        if refs:
            c += ["--image-path", refs[0], "--image-strength", str(t.get("strength", 0.5))]
    elif refs:
        c = ["mflux-generate-flux2-edit", "-m", KLEIN, "--base-model", "flux2-klein-4b", "--image-paths", *refs]
    else:
        c = ["mflux-generate-flux2", "-m", KLEIN, "--base-model", "flux2-klein-4b"]
    if t.get("lora"):
        c += ["--lora", os.path.join(HERE, t["lora"]), str(t.get("lora_scale", 1.0))]
    if t.get("low_ram"):
        c += ["--low-ram"]
    return c + ["--prompt", t["prompt"], "--width", w, "--height", h, "--seed", seed, "--output", out]


def main():
    tests = json.load(open(sys.argv[1]))
    os.makedirs(OUT, exist_ok=True)
    for t in tests:
        out = os.path.join(OUT, t["id"] + ".png")
        if os.path.exists(out):
            continue
        free = shutil.disk_usage("/").free / 1e9
        if free < 30:
            print(f"STOP: only {free:.0f} GB free disk", flush=True)
            return
        start = time.time()
        r = subprocess.run(cmd_for(t, out), capture_output=True, text=True)
        secs = round(time.time() - start, 1)
        peak = next((l.split(":")[-1].strip() for l in r.stdout.splitlines()[::-1] if "Peak MLX memory" in l), "")
        rec = {**t, "secs": secs, "ok": r.returncode == 0 and os.path.exists(out), "peak": peak}
        if not rec["ok"]:
            rec["err"] = (r.stderr or r.stdout)[-600:]
        with open(os.path.join(OUT, "results.jsonl"), "a") as f:
            f.write(json.dumps(rec) + "\n")
        print(f"{t['id']}: {'ok' if rec['ok'] else 'FAIL'} {secs}s {peak}", flush=True)


if __name__ == "__main__":
    main()
