# Isolated Codex video generation. Existing model volume is READ ONLY. No downloads, cleanup or publishing.

import modal, io, json, os, pathlib, sys, time

ANISORA_COMMIT = "6cdce3a17548d7ff0f2e05978469f134da25e68e"  # index-anisora main on 2026-10-23

VOL_NAME = "anime-video-weights"

WDIR = "/w/anisora/V3.2"

GPU = "H100"

MEM_GB = 96

RATE = {"H100": 3.95, "A100-80GB": 2.50}  # $/h, modal billing rates 2026-10-23; memory $0.008/GiB/h

SUFFIX = "aesthetic score: 6.0. motion score: 3.0. There is no text in the video."

image = (
    modal.Image.debian_slim(python_version="3.12")
    .apt_install("git", "ffmpeg", "libgl1", "libglib2.0-0")
    .env({"HF_HOME": "/w/hf", "HF_XET_HIGH_PERFORMANCE": "1", "PYTHONUNBUFFERED": "1",
          "PYTORCH_CUDA_ALLOC_CONF": "expandable_segments:True", "TOKENIZERS_PARALLELISM": "false"})
    .pip_install("torch==2.8.0", "torchvision==0.23.0", index_url="https://download.pytorch.org/whl/cu128")
    .pip_install("https://github.com/Dao-AILab/flash-attention/releases/download/v2.8.3/"
                 "flash_attn-2.8.3+cu12torch2.8cxx11abiTRUE-cp312-cp312-linux_x86_64.whl")
    .pip_install("numpy<2", "diffusers==0.36.0", "transformers==4.57.1", "tokenizers", "accelerate",
                 "safetensors", "huggingface_hub[hf_xet]", "easydict", "ftfy", "imageio[ffmpeg]",
                 "imageio-ffmpeg", "opencv-python-headless", "sentencepiece", "protobuf", "tqdm", "pillow")
    .run_commands(
        f"git init -q /src && cd /src && git remote add origin https://github.com/bilibili/index-anisora"
        f" && git fetch -q --depth 1 origin {ANISORA_COMMIT} && git checkout -q FETCH_HEAD"
        " && rm -rf /src/anisoraV1* /src/anisoraV2* /src/anisora_rl /src/data_pipeline /src/assets",
    )
)

app = modal.App("s1-34-modal-walk", image=image)

vol = modal.Volume.from_name(VOL_NAME, create_if_missing=False).read_only()

@app.function(cpu=2, memory=8192, timeout=600, volumes={"/w": vol})
def check_env() -> str:
    # files only: importing `wan` initialises CUDA, which fails on a CPU container
    need = ["models_t5_umt5-xxl-enc-bf16.pth", "Wan2.1_VAE.pth", "google/umt5-xxl/tokenizer.json",
            "high_noise_model/config.json", "low_noise_model/config.json",
            "high_noise_model/diffusion_pytorch_model.safetensors.index.json",
            "low_noise_model/diffusion_pytorch_model.safetensors.index.json"]
    miss = [p for p in need if not os.path.exists(f"{WDIR}/{p}")]
    return f"missing={miss}"

def _patch_attention():
    """Without flash-attn, model.py's flash_attention() asserts. Use SDPA with a proper key-padding mask."""
    import torch, wan.modules.attention as A, wan.modules.model as M
    if A.FLASH_ATTN_2_AVAILABLE or A.FLASH_ATTN_3_AVAILABLE:
        return "flash_attn"

    def sdpa(q, k, v, q_lens=None, k_lens=None, dropout_p=0., softmax_scale=None, q_scale=None,
             causal=False, window_size=(-1, -1), deterministic=False, dtype=torch.bfloat16, version=None):
        out_dtype = q.dtype
        q, k, v = (x.to(dtype).transpose(1, 2) for x in (q, k, v))
        mask = None
        if k_lens is not None and bool((k_lens < k.shape[2]).any()):
            mask = (torch.arange(k.shape[2], device=k.device)[None, :] < k_lens[:, None].to(k.device))[:, None, None, :]
        o = torch.nn.functional.scaled_dot_product_attention(q, k, v, attn_mask=mask, is_causal=causal,
                                                             scale=softmax_scale)
        return o.transpose(1, 2).contiguous().to(out_dtype)
    M.flash_attention = sdpa
    return "sdpa"

@app.function(gpu=GPU, memory=MEM_GB * 1024, timeout=30 * 60, max_containers=1, volumes={"/w": vol},
              env={"HF_HOME": "/tmp/hf", "HF_HUB_OFFLINE": "1", "TRANSFORMERS_OFFLINE": "1"})
def generate(image: bytes, jobs: list, width: int, height: int, frames: int, steps: int, shift: float,
             guide: float) -> dict:
    """jobs: list of {name, prompt, seed}; all first-frame I2V from ONE keyframe. Models load once for all jobs."""
    t0 = time.time()
    os.chdir("/src/anisoraV3.2"); sys.path.insert(0, "/src/anisoraV3.2")
    import torch
    import wan
    from wan.configs import WAN_CONFIGS
    from wan.modules.model import WanModel
    from wan.utils.utils import save_video
    attn = _patch_attention()
    _fp = getattr(WanModel, "_codex_original_loader", WanModel.from_pretrained.__func__)
    WanModel._codex_original_loader = _fp
    WanModel.from_pretrained = classmethod(lambda cls, *a, **k: _fp(cls, *a, **{**k, "torch_dtype": torch.bfloat16}))
    cfg = WAN_CONFIGS["i2v-A14B"]
    pipe = wan.WanI2V(config=cfg, checkpoint_dir=WDIR, checkpoint_dir_lowname="low_noise_model",
                      checkpoint_dir_highname="high_noise_model", device_id=0, rank=0, convert_model_dtype=True)
    t_load = time.time() - t0
    img = _crop(image, width, height)
    clips = []
    for j in jobs:
        t1 = time.time()
        video = pipe.generate(j["prompt"], [img], [0.0], max_area=width * height, frame_num=frames, shift=shift,
                              sample_solver="unipc", sampling_steps=steps, guide_scale=guide, seed=j["seed"],
                              offload_model=True)
        save_video(tensor=video[None], save_file="/tmp/out.mp4", fps=cfg.sample_fps, nrow=1, normalize=True,
                   value_range=(-1, 1))
        clips.append({"name": j["name"], "mp4": open("/tmp/out.mp4", "rb").read(), "seed": j["seed"],
                      "gen_s": round(time.time() - t1, 1), "out_shape": list(video.shape)})
        print("done", j["name"], clips[-1]["gen_s"], flush=True)
    return {"clips": clips, "load_s": round(t_load, 1), "container_s": round(time.time() - t0, 1),
            "attention": attn, "gpu_name": torch.cuda.get_device_name(0), "fps": cfg.sample_fps,
            "peak_vram_gb": round(torch.cuda.max_memory_allocated() / 2**30, 1)}

def _crop(data, w, h):
    from PIL import Image
    im = Image.open(io.BytesIO(data)).convert("RGB")
    W, H = im.size
    if W / H > w / h:
        nw = round(H * w / h); im = im.crop(((W - nw) // 2, 0, (W - nw) // 2 + nw, H))
    else:
        nh = round(W * h / w); im = im.crop((0, (H - nh) // 2, W, (H - nh) // 2 + nh))
    return im.resize((w, h), Image.LANCZOS)

@app.local_entrypoint()
def main(jobs: str = "jobs.json", key: str = "key.png", frames: int = 73):
    here = pathlib.Path(__file__).parent
    J = json.loads((here / jobs).read_text())
    for j in J:
        j["prompt"] = j["prompt"] + " " + j.get("suffix", SUFFIX)
    t = time.time()
    r = generate.remote((here / key).read_bytes(), J, 832, 480, frames, 8, 5.0, 1.0)
    wall = round(time.time() - t, 1)
    for c in r.pop("clips"):
        (here / f"clip-{c['name']}.mp4").write_bytes(c.pop("mp4"))
        r.setdefault("clip_meta", []).append(c)
    r["wall_s"] = wall
    r["est_usd_gpu"] = round(r["container_s"] / 3600 * RATE[GPU], 3)
    r["est_usd_mem"] = round(r["container_s"] / 3600 * MEM_GB * 0.008, 3)
    (here / "modal-run.json").write_text(json.dumps(r, indent=2))
    print(json.dumps(r, indent=2))
