# FLUX 3 Image Klein image generation on a Modal GPU (diffusers modular pipeline).
# The weights are cached on a Volume after the first run; the model loads once per run and draws every job.
# Usage (from the repo root):
#   <modal> run lab/open-image/flux3-modal/flux3_gen.py --jobs JOBS.json --out DIR [--gpu H100]
# JOBS.json: [{"name": "key-s1", "prompt": "...", "refs": ["path.png", ...], "width": 1024, "height": 576, "seed": 1}]
# Needs the Modal secret "huggingface" (HF_TOKEN) from an account that accepted the FLUX 3 Klein license.
import modal, json, pathlib, time, io, sys

REPO_ID = "black-forest-labs/flux-3-image-klein"
PRICE_PER_H = {"H100": 3.95, "A100-80GB": 2.50, "L40S": 1.95}  # Modal list prices, 2026-10-26

image = (
    modal.Image.debian_slim(python_version="3.12")
    .apt_install("git")
    .env({"HF_HOME": "/hf", "PYTHONUNBUFFERED": "1"})
    .pip_install("torch==2.11.0", "torchvision==0.26.0", index_url="https://download.pytorch.org/whl/cu128")
    .pip_install("git+https://github.com/huggingface/diffusers.git", "transformers>=5.17", "accelerate",
                 "huggingface_hub", "safetensors", "sentencepiece", "pillow")
)
app = modal.App("flux3-gen", image=image)
weights = modal.Volume.from_name("flux3-weights", create_if_missing=True)


def gen_impl(jobs: list) -> dict:
    import torch
    from diffusers import ModularPipeline
    from huggingface_hub import snapshot_download
    from PIL import Image
    t0 = time.time()
    snapshot_download(REPO_ID, allow_patterns=["model.safetensors", "config.json", "manifest.json", "ae.safetensors",
                                               "text_encoder/*", "transformer/*", "vae/*", "*.json"])
    weights.commit()
    t_dl = time.time() - t0
    pipe = ModularPipeline.from_pretrained(REPO_ID)
    pipe.load_components(dtype=torch.bfloat16)
    pipe.to("cuda")
    t_load = time.time() - t0 - t_dl
    out = []
    for j in jobs:
        refs = [Image.open(io.BytesIO(b)).convert("RGB") for b in j.get("refs", [])]
        kw = dict(prompt=j["prompt"], generator=torch.Generator().manual_seed(j.get("seed", 1)), output="images")
        if refs:
            kw["image"] = refs if len(refs) > 1 else refs[0]
        for k in ("width", "height"):
            if k in j:
                kw[k] = j[k]
        torch.cuda.synchronize(); t = time.time()
        img = pipe(**kw)[0]
        torch.cuda.synchronize(); dt = time.time() - t
        buf = io.BytesIO(); img.save(buf, "PNG")
        out.append({"name": j["name"], "png": buf.getvalue(), "seconds": round(dt, 1)})
        print(f"{j['name']}: {dt:.1f}s", flush=True)
    return {"gpu": torch.cuda.get_device_name(0), "download_s": round(t_dl, 1), "load_s": round(t_load, 1),
            "total_s": round(time.time() - t0, 1), "images": out}


secret = [modal.Secret.from_name("huggingface")]
kwargs = dict(timeout=3600, volumes={"/hf": weights}, secrets=secret, memory=65536)


@app.function(gpu="H100", **kwargs)
def gen_h100(jobs: list) -> dict:
    return gen_impl(jobs)


@app.function(gpu="L40S", **kwargs)
def gen_l40s(jobs: list) -> dict:
    return gen_impl(jobs)


@app.local_entrypoint()
def main(jobs: str, out: str, gpu: str = "H100"):
    spec = json.loads(pathlib.Path(jobs).read_text())
    base = pathlib.Path(jobs).parent
    for j in spec:
        j["refs"] = [(base / r).read_bytes() for r in j.get("refs", [])]
    res = (gen_h100 if gpu == "H100" else gen_l40s).remote(spec)
    od = pathlib.Path(out); od.mkdir(parents=True, exist_ok=True)
    for im in res["images"]:
        (od / f"{im['name']}.png").write_bytes(im["png"])
    rate = PRICE_PER_H[gpu] / 3600
    per = [im["seconds"] for im in res["images"]]
    summary = {"gpu": res["gpu"], "download_s": res["download_s"], "load_s": res["load_s"], "total_s": res["total_s"],
               "seconds_per_image": per, "usd_per_image": [round(s * rate, 4) for s in per],
               "usd_this_run": round(res["total_s"] * rate, 3)}
    (od / "timings.json").write_text(json.dumps(summary, indent=2))
    print(json.dumps(summary, indent=2))
