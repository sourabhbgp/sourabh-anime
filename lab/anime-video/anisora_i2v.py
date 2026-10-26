# Index-AniSora V3.2 image-to-video on a Modal GPU (bilibili, Wan 2.2 A14B MoE base, 8-step distilled).
# Repo github.com/bilibili/index-anisora (folder anisoraV3.2, pinned below); weights HF IndexTeam/Index-anisora, V3.2/.
# Weights live on the Volume "anime-video-weights" (downloaded once by `download`, DiTs stored as bf16).
# Usage (from the repo root, M = the modal CLI):
#   M run lab/anime-video/anisora_i2v.py::download            # once: ~126 GB pull, DiTs fp32 -> bf16 on the Volume
#   M run lab/anime-video/anisora_i2v.py::check               # CPU-only: files present, imports work
#   M run lab/anime-video/anisora_i2v.py::main --image A.png [--last B.png] --prompt "..." \
#       --out lab/anime-video/out/NAME.mp4 [--also-i2v OUT2.mp4] [--frames 81 --width 720 --height 1280 --steps 8 --seed 4096]
# First+last frame: native. Images go in with temporal positions 0.0 and 1.0 (repo format "a.png,b.png&&0,1").
# Frames must be 8x+1 (81 = ~5 s at 16 fps). Sizes: 480x832 or 720x1280 (portrait), the input is center-cropped to W:H.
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
app = modal.App("anime-anisora", image=image)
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
        snapshot_download("IndexTeam/Index-anisora", allow_patterns=["V3.2/*"], local_dir="/w/anisora",
                          max_workers=16)
        print(f"downloaded in {time.time() - t0:.0f}s", flush=True)
        vol.commit()
        for sub in ("high_noise_model", "low_noise_model"):
            idx = f"{WDIR}/{sub}/diffusion_pytorch_model.safetensors.index.json"
            if os.path.exists(f"{WDIR}/{sub}/diffusion_pytorch_model.safetensors") and os.path.exists(idx):
                os.remove(idx)  # repo ships a stale index next to the single 57 GB file
            _to_bf16_shards(f"{WDIR}/{sub}")
            vol.commit()
        open(done, "w").write("ok")
        vol.commit()
    out = {}
    for root, _, files in os.walk(WDIR):
        for f in files:
            out[os.path.relpath(os.path.join(root, f), WDIR)] = os.path.getsize(os.path.join(root, f))
    return {"seconds": round(time.time() - t0), "gb": round(sum(out.values()) / 1e9, 1), "files": len(out)}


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


@app.function(gpu=GPU, memory=MEM_GB * 1024, timeout=20 * 60, volumes={"/w": vol})
def generate(prompt: str, images: list, jobs: list, width: int, height: int, frames: int,
             steps: int, shift: float, guide: float, seed: int) -> dict:
    """jobs: list of temporal-position lists, e.g. [[0.0], [0.0, 1.0]] = first-frame clip, then first+last clip
    (job k uses the first len(positions) images). The models load once for all jobs."""
    t0 = time.time()
    os.chdir("/src/anisoraV3.2"); sys.path.insert(0, "/src/anisoraV3.2")
    import torch
    import wan
    from wan.configs import WAN_CONFIGS
    from wan.modules.model import WanModel
    from wan.utils.utils import save_video
    attn = _patch_attention()
    _fp = WanModel.from_pretrained.__func__  # load the DiTs straight into bf16
    WanModel.from_pretrained = classmethod(lambda cls, *a, **k: _fp(cls, *a, torch_dtype=torch.bfloat16, **k))
    cfg = WAN_CONFIGS["i2v-A14B"]
    pipe = wan.WanI2V(config=cfg, checkpoint_dir=WDIR, checkpoint_dir_lowname="low_noise_model",
                      checkpoint_dir_highname="high_noise_model", device_id=0, rank=0,
                      convert_model_dtype=True)
    t_load = time.time() - t0
    imgs = [_crop(b, width, height) for b in images]
    clips = []
    for positions in jobs:
        t1 = time.time()
        video = pipe.generate(prompt, imgs[:len(positions)], positions, max_area=width * height, frame_num=frames,
                              shift=shift, sample_solver="unipc", sampling_steps=steps, guide_scale=guide,
                              seed=seed, offload_model=True)
        save_video(tensor=video[None], save_file="/tmp/out.mp4", fps=cfg.sample_fps, nrow=1, normalize=True,
                   value_range=(-1, 1))
        clips.append({"mp4": open("/tmp/out.mp4", "rb").read(), "positions": positions,
                      "gen_s": round(time.time() - t1, 1), "out_shape": list(video.shape)})
    return {"clips": clips, "load_s": round(t_load, 1), "container_s": round(time.time() - t0, 1),
            "attention": attn, "gpu_name": torch.cuda.get_device_name(0),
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
def main(image: str, prompt: str, out: str, last: str = "", also_i2v: str = "", frames: int = 81, width: int = 480,
         height: int = 832, steps: int = 8, shift: float = 5.0, guide: float = 1.0, seed: int = 4096):
    """--also-i2v OUT2.mp4 (with --last): same container also renders the first-frame-only clip to OUT2."""
    assert (frames - 1) % 8 == 0, "frames must be 8x+1"
    full = prompt if "motion score" in prompt else f"{prompt.rstrip('. ')}. {SUFFIX}"
    imgs, jobs, outs = [_prep(image, width, height)], [], []
    if last:
        imgs.append(_prep(last, width, height))
        if also_i2v:
            jobs.append([0.0]); outs.append((also_i2v, ""))
        jobs.append([0.0, 1.0]); outs.append((out, last))
    else:
        jobs.append([0.0]); outs.append((out, ""))
    t0 = time.time()
    r = generate.remote(full, imgs, jobs, width, height, frames, steps, shift, guide, seed)
    wall = time.time() - t0
    clips = r.pop("clips")
    load_share = r["container_s"] - sum(c["gen_s"] for c in clips)  # load + overhead, split evenly
    for c, (path, lastp) in zip(clips, outs):
        outp = pathlib.Path(path); outp.parent.mkdir(parents=True, exist_ok=True)
        outp.write_bytes(c.pop("mp4"))
        gpu_s = round(c["gen_s"] + load_share / len(clips), 1)
        cost = gpu_s / 3600 * (RATE[GPU] + MEM_GB * 0.008)
        meta = {"model": "IndexTeam/Index-anisora V3.2 (Wan2.2 i2v-A14B base)", "repo_commit": ANISORA_COMMIT,
                "image": image, "last": lastp or None, "prompt": full, "width": width, "height": height,
                "frames": frames, "fps": 16, "steps": steps, "shift": shift, "guide": guide, "seed": seed,
                "gpu": GPU, "wall_s_whole_call": round(wall, 1), "clips_in_call": len(clips), "gpu_s": gpu_s,
                "est_cost_usd": round(cost, 3), **c, **r}
        outp.with_suffix(".json").write_text(json.dumps(meta, indent=2))
        print(json.dumps(meta, indent=2))


@app.local_entrypoint()
def download():
    print(download_weights.remote())


@app.local_entrypoint()
def check():
    print(check_env.remote())
