# Wan 2.2 image-to-video (open weights, Wan-AI/Wan2.2-I2V-A14B-Diffusers, MoE high/low-noise experts) on a Modal GPU.
# Runs diffusers' WanImageToVideoPipeline. Weights live on the Volume "anime-video-weights" (downloaded once,
# transformers stored as bf16).
# Usage (from the repo root, M = the modal CLI):
#   M run lab/anime-video/wan22_i2v.py::download             # once: ~126 GB pull, transformers fp32 -> bf16
#   M run lab/anime-video/wan22_i2v.py::check                # CPU-only: files present, pipeline imports
#   M run lab/anime-video/wan22_i2v.py::main --image A.png [--last B.png] --prompt "..." \
#       --out lab/anime-video/out/NAME.mp4 [--frames 81 --width 480 --height 832 --steps 30 --seed 42]
# First+last frame: diffusers 0.36 accepts `last_image` for 2.2 A14B (VAE latent + mask path; the CLIP branch is
# 2.1-only). Wan 2.2 A14B I2V was not released as an FLF model, so last-frame quality is not guaranteed.
# Frames must be 4x+1 (81 = ~5 s at 16 fps). The input is center-cropped to W:H.
import modal, io, json, os, pathlib, sys, time

REPO_ID = "Wan-AI/Wan2.2-I2V-A14B-Diffusers"
VOL_NAME = "anime-video-weights"
WDIR = "/w/wan22-i2v-a14b"
GPU = "H100"
MEM_GB = 96
RATE = {"H100": 3.95, "A100-80GB": 2.50}  # $/h, modal billing rates 2026-10-23; memory $0.008/GiB/h
NEG = ("色调艳丽，过曝，静态，细节模糊不清，字幕，风格，作品，画作，画面，静止，整体发灰，最差质量，低质量，JPEG压缩残留，"
       "丑陋的，残缺的，多余的手指，画得不好的手部，画得不好的脸部，畸形的，毁容的，形态畸形的肢体，手指融合，"
       "静止不动的画面，杂乱的背景，三条腿，背景人很多，倒着走")  # Wan's default negative prompt

image = (
    modal.Image.debian_slim(python_version="3.12")
    .apt_install("ffmpeg", "libgl1", "libglib2.0-0")
    .env({"HF_HOME": "/w/hf", "HF_XET_HIGH_PERFORMANCE": "1", "PYTHONUNBUFFERED": "1",
          "PYTORCH_CUDA_ALLOC_CONF": "expandable_segments:True", "TOKENIZERS_PARALLELISM": "false"})
    .pip_install("torch==2.8.0", "torchvision==0.23.0", index_url="https://download.pytorch.org/whl/cu128")
    .pip_install("numpy<2", "diffusers==0.36.0", "transformers==4.57.1", "accelerate", "safetensors",
                 "huggingface_hub[hf_xet]", "ftfy", "imageio[ffmpeg]", "imageio-ffmpeg", "sentencepiece",
                 "protobuf", "pillow")
)
app = modal.App("anime-wan22", image=image)
vol = modal.Volume.from_name(VOL_NAME, create_if_missing=True)


def _to_bf16_shards(d, shard_bytes=5 * 2**30):
    """Rewrite every *.safetensors in dir d as bf16 shards + a diffusers index, then delete the originals."""
    import torch
    from safetensors import safe_open
    from safetensors.torch import save_file
    srcs = sorted(p for p in os.listdir(d) if p.endswith(".safetensors") and not p.startswith("bf16-"))
    if not srcs:
        return
    n, cur, size, names = 0, {}, 0, []

    def flush():
        nonlocal n, cur, size
        n += 1; name = f"bf16-{n:05d}.safetensors"
        save_file(cur, os.path.join(d, name), metadata={"format": "pt"}); names.append(list(cur)); cur, size = {}, 0
    for s in srcs:
        with safe_open(os.path.join(d, s), "pt") as f:
            for k in f.keys():
                t = f.get_tensor(k)
                t = t.to(torch.bfloat16) if t.is_floating_point() else t
                cur[k] = t.contiguous(); size += t.numel() * t.element_size()
                if size >= shard_bytes:
                    flush()
    if cur:
        flush()
    for s in srcs:
        os.remove(os.path.join(d, s))
    wmap = {}
    for i, keys in enumerate(names, 1):
        final = f"diffusion_pytorch_model-{i:05d}-of-{n:05d}.safetensors"
        os.rename(os.path.join(d, f"bf16-{i:05d}.safetensors"), os.path.join(d, final))
        wmap.update({k: final for k in keys})
    json.dump({"metadata": {}, "weight_map": wmap},
              open(os.path.join(d, "diffusion_pytorch_model.safetensors.index.json"), "w"))
    print(f"{d}: {len(srcs)} file(s) -> {n} bf16 shards", flush=True)


@app.function(cpu=8, memory=32768, timeout=3 * 3600, volumes={"/w": vol})
def download_weights() -> dict:
    from huggingface_hub import snapshot_download
    t0 = time.time()
    done = f"{WDIR}/.ready"
    if not os.path.exists(done):
        snapshot_download(REPO_ID, local_dir=WDIR, ignore_patterns=["assets/*", "examples/*"], max_workers=16)
        print(f"downloaded in {time.time() - t0:.0f}s", flush=True)
        vol.commit()
        for sub in ("transformer", "transformer_2"):
            _to_bf16_shards(f"{WDIR}/{sub}")
            vol.commit()
        open(done, "w").write("ok")
        vol.commit()
    sizes = [os.path.getsize(os.path.join(r, f)) for r, _, fs in os.walk(WDIR) for f in fs]
    return {"seconds": round(time.time() - t0), "gb": round(sum(sizes) / 1e9, 1), "files": len(sizes)}


@app.function(cpu=2, memory=8192, timeout=600, volumes={"/w": vol})
def check_env() -> str:
    import diffusers
    from diffusers import WanImageToVideoPipeline  # noqa
    cfg = json.load(open(f"{WDIR}/model_index.json"))
    miss = [p for p in ("transformer", "transformer_2", "vae", "text_encoder", "tokenizer", "scheduler")
            if not os.path.isdir(f"{WDIR}/{p}")]
    return f"diffusers {diffusers.__version__}, boundary_ratio={cfg.get('boundary_ratio')}, missing={miss}"


@app.function(gpu=GPU, memory=MEM_GB * 1024, timeout=20 * 60, volumes={"/w": vol})
def generate(prompt: str, image: bytes, last: bytes, width: int, height: int, frames: int, steps: int,
             guide: float, guide2: float, seed: int) -> dict:
    t0 = time.time()
    import torch
    from PIL import Image
    from diffusers import AutoencoderKLWan, WanImageToVideoPipeline
    from diffusers.utils import export_to_video
    vae = AutoencoderKLWan.from_pretrained(WDIR, subfolder="vae", torch_dtype=torch.float32)
    pipe = WanImageToVideoPipeline.from_pretrained(WDIR, vae=vae, torch_dtype=torch.bfloat16)
    pipe.enable_model_cpu_offload()  # both 14B experts (57 GB bf16) + T5 do not fit 80 GB together
    t_load = time.time() - t0
    first = _crop(image, width, height)
    lastim = _crop(last, width, height) if last else None
    t1 = time.time()
    kw = {"last_image": lastim} if lastim is not None else {}
    frames_out = pipe(image=first, prompt=prompt, negative_prompt=NEG, height=height, width=width,
                      num_frames=frames, guidance_scale=guide, guidance_scale_2=guide2,
                      num_inference_steps=steps, generator=torch.Generator("cuda").manual_seed(seed), **kw).frames[0]
    t_gen = time.time() - t1
    export_to_video(frames_out, "/tmp/out.mp4", fps=16)
    return {"mp4": open("/tmp/out.mp4", "rb").read(), "load_s": round(t_load, 1), "gen_s": round(t_gen, 1),
            "container_s": round(time.time() - t0, 1), "n_frames_out": len(frames_out),
            "gpu_name": torch.cuda.get_device_name(0),
            "peak_vram_gb": round(torch.cuda.max_memory_allocated() / 2**30, 1)}


def _prep(path, w, h):
    return pathlib.Path(path).read_bytes()  # cropped in the container (the local modal venv has no PIL)


def _crop(data, w, h):
    """Center-crop image bytes to the W:H aspect and resize to exactly W x H."""
    from PIL import Image
    im = Image.open(io.BytesIO(data)).convert("RGB")
    W, H = im.size
    if W / H > w / h:
        nw = round(H * w / h); im = im.crop(((W - nw) // 2, 0, (W - nw) // 2 + nw, H))
    else:
        nh = round(W * h / w); im = im.crop((0, (H - nh) // 2, W, (H - nh) // 2 + nh))
    return im.resize((w, h), Image.LANCZOS)


@app.local_entrypoint()
def main(image: str, prompt: str, out: str, last: str = "", frames: int = 81, width: int = 480,
         height: int = 832, steps: int = 30, guide: float = 3.5, guide2: float = 3.5, seed: int = 42):
    assert (frames - 1) % 4 == 0, "frames must be 4x+1"
    assert width % 16 == 0 and height % 16 == 0, "width/height must be multiples of 16"
    first = _prep(image, width, height)
    lastb = _prep(last, width, height) if last else b""
    t0 = time.time()
    r = generate.remote(prompt, first, lastb, width, height, frames, steps, guide, guide2, seed)
    wall = time.time() - t0
    outp = pathlib.Path(out); outp.parent.mkdir(parents=True, exist_ok=True)
    outp.write_bytes(r.pop("mp4"))
    cost = r["container_s"] / 3600 * (RATE[GPU] + MEM_GB * 0.008)
    meta = {"model": REPO_ID, "pipeline": "diffusers 0.36.0 WanImageToVideoPipeline", "image": image,
            "last": last or None, "prompt": prompt, "width": width, "height": height, "frames": frames, "fps": 16,
            "steps": steps, "guide": guide, "guide2": guide2, "seed": seed, "gpu": GPU, "wall_s": round(wall, 1),
            "gpu_s": r["container_s"], "est_cost_usd": round(cost, 3), **r}
    outp.with_suffix(".json").write_text(json.dumps(meta, indent=2))
    print(json.dumps(meta, indent=2))


@app.local_entrypoint()
def download():
    print(download_weights.remote())


@app.local_entrypoint()
def check():
    print(check_env.remote())
