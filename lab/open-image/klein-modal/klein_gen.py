# FLUX.2 klein 4B (distilled, bf16) generation and edits on a Modal GPU, with an optional LoRA (e.g., lead klein-v1).
# The weights are cached on a Volume after the first run; the model loads once per run and draws every job.
# Usage (from the repo root):
#   <modal> run lab/open-image/klein-modal/klein_gen.py --jobs JOBS.json --out DIR [--lora PATH] [--gpu H100]
# JOBS.json: [{"name": "m0", "prompt": "...", "refs": ["face.png"], "width": 1024, "height": 1024, "seed": 12}]
# refs are paths relative to JOBS.json; with refs it edits, without it draws from the prompt.
import modal, json, pathlib, time, io

REPO_ID = "black-forest-labs/FLUX.2-klein-4B"
PRICE_PER_H = {"H100": 3.95, "L40S": 1.95}  # Modal list prices, 2026-10-26

image = (
    modal.Image.debian_slim(python_version="3.12")
    .apt_install("git")
    .env({"HF_HOME": "/hf", "PYTHONUNBUFFERED": "1"})
    .pip_install("torch==2.11.0", "torchvision==0.26.0", index_url="https://download.pytorch.org/whl/cu128")
    .pip_install("git+https://github.com/huggingface/diffusers.git", "transformers>=5.17", "accelerate",
                 "huggingface_hub", "safetensors", "peft", "sentencepiece", "pillow")
)
app = modal.App("klein-gen", image=image)
weights = modal.Volume.from_name("klein-weights", create_if_missing=True)


def gen_impl(jobs: list, lora: bytes | None, lora_scale: float) -> dict:
    import torch
    from diffusers import Flux2KleinPipeline
    from PIL import Image
    t0 = time.time()
    pipe = Flux2KleinPipeline.from_pretrained(REPO_ID, torch_dtype=torch.bfloat16).to("cuda")
    weights.commit()
    if lora:
        open("/tmp/lora.safetensors", "wb").write(lora)
        pipe.load_lora_weights("/tmp/lora.safetensors", adapter_name="char")
        pipe.set_adapters(["char"], adapter_weights=[lora_scale])
    t_load = time.time() - t0
    out = []
    for j in jobs:
        refs = [Image.open(io.BytesIO(b)).convert("RGB") for b in j.get("refs", [])]
        kw = dict(prompt=j["prompt"], width=j.get("width", 1024), height=j.get("height", 1024),
                  num_inference_steps=j.get("steps", 4), guidance_scale=1.0,
                  generator=torch.Generator("cuda").manual_seed(j.get("seed", 1)))
        if refs:
            kw["image"] = refs if len(refs) > 1 else refs[0]
        torch.cuda.synchronize(); t = time.time()
        img = pipe(**kw).images[0]
        torch.cuda.synchronize(); dt = time.time() - t
        buf = io.BytesIO(); img.save(buf, "PNG")
        out.append({"name": j["name"], "png": buf.getvalue(), "seconds": round(dt, 1)})
        print(f"{j['name']}: {dt:.1f}s", flush=True)
    return {"gpu": torch.cuda.get_device_name(0), "load_s": round(t_load, 1), "total_s": round(time.time() - t0, 1), "images": out}


kwargs = dict(timeout=3600, volumes={"/hf": weights}, memory=32768)


@app.function(gpu="H100", **kwargs)
def gen_h100(jobs: list, lora: bytes | None = None, lora_scale: float = 1.0) -> dict:
    return gen_impl(jobs, lora, lora_scale)


@app.function(gpu="L40S", **kwargs)
def gen_l40s(jobs: list, lora: bytes | None = None, lora_scale: float = 1.0) -> dict:
    return gen_impl(jobs, lora, lora_scale)


@app.local_entrypoint()
def main(jobs: str, out: str, lora: str = "", lora_scale: float = 1.0, gpu: str = "H100"):
    spec = json.loads(pathlib.Path(jobs).read_text())
    base = pathlib.Path(jobs).parent
    for j in spec:
        j["refs"] = [(base / r).read_bytes() for r in j.get("refs", [])]
    lb = pathlib.Path(lora).read_bytes() if lora else None
    res = (gen_h100 if gpu == "H100" else gen_l40s).remote(spec, lb, lora_scale)
    od = pathlib.Path(out); od.mkdir(parents=True, exist_ok=True)
    for im in res["images"]:
        (od / f"{im['name']}.png").write_bytes(im["png"])
    rate = PRICE_PER_H[gpu] / 3600
    per = [im["seconds"] for im in res["images"]]
    summary = {"gpu": res["gpu"], "load_s": res["load_s"], "total_s": res["total_s"], "seconds_per_image": per,
               "usd_per_image": [round(s * rate, 4) for s in per], "usd_this_run": round(res["total_s"] * rate, 3)}
    (od / "timings.json").write_text(json.dumps(summary, indent=2))
    print(json.dumps(summary, indent=2))
