# S6-S7 moves (copy of ../../S3/handover-video/hand_i2v.py; per-clip width/height, A100 first, 100 min timeout): Index-AniSora V3.2 (Wan 2.2 A14B base, 8-step distilled) image-to-video on Modal, several clips
# in ONE container (the models load once). Image, weights volume and loading are lab/anime-video/anisora_i2v.py's
# (same image definition, so Modal reuses the built image). Frames come back as a near-lossless mp4 (x264 crf 6,
# 4:4:4), not the repo's quality-8 file, so the composite does not start from a soft picture.
# Usage (from this folder, M = ~/Desktop/personal-brand/experiments/voice-clone/.venv/bin/modal):
#   M run moves_i2v.py --jobs runs/run1.json     -> raw/<clip name>.mp4 + .json (cost) per clip
import modal, io, json, os, pathlib, subprocess, sys, time

ANISORA_COMMIT = "6cdce3a17548d7ff0f2e05978469f134da25e68e"  # index-anisora main on 2026-10-23
VOL_NAME = "anime-video-weights"
WDIR = "/w/anisora/V3.2"
GPU = ["A100-80GB", "H100"]   # moves67: A100 first (cheaper), H100 fallback (Sourabh 2026-11-17)
MEM_GB = 96
RATE = {"H100": 3.95, "A100-80GB": 2.50}  # $/h, modal billing rates 2026-10-23; memory $0.008/GiB/h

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


def _patch_attention():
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


def _run(clips: list, width: int, height: int, steps: int, shift: float, guide: float) -> dict:
    """clips: [{name, image (bytes), keys [(bytes, pos)], last (bytes or b''), prompt, seed, frames}]."""
    t0 = time.time()
    W0, H0 = width, height
    os.chdir("/src/anisoraV3.2"); sys.path.insert(0, "/src/anisoraV3.2")
    import numpy as np, torch
    import wan
    from PIL import Image
    from wan.configs import WAN_CONFIGS
    from wan.modules.model import WanModel
    attn = _patch_attention()
    _fp = WanModel.from_pretrained.__func__
    WanModel.from_pretrained = classmethod(lambda cls, *a, **k: _fp(cls, *a, torch_dtype=torch.bfloat16, **k))
    cfg = WAN_CONFIGS["i2v-A14B"]
    pipe = wan.WanI2V(config=cfg, checkpoint_dir=WDIR, checkpoint_dir_lowname="low_noise_model",
                      checkpoint_dir_highname="high_noise_model", device_id=0, rank=0, convert_model_dtype=True)
    t_load = time.time() - t0
    out = []
    for c in clips:
        t1 = time.time()
        width, height = c.get("width", W0), c.get("height", H0)   # per clip size (moves67)
        imgs = [Image.open(io.BytesIO(c["image"])).convert("RGB").resize((width, height), Image.LANCZOS)]
        pos = [0.0]
        for kb, kp in c.get("keys", []):     # middle keys (handover): [(bytes, position 0..1), ...]
            imgs.append(Image.open(io.BytesIO(kb)).convert("RGB").resize((width, height), Image.LANCZOS))
            pos.append(float(kp))
        if c.get("last"):
            imgs.append(Image.open(io.BytesIO(c["last"])).convert("RGB").resize((width, height), Image.LANCZOS))
            pos = [0.0, 1.0]
        video = pipe.generate(c["prompt"], imgs, pos, max_area=width * height, frame_num=c["frames"], shift=shift,
                              sample_solver="unipc", sampling_steps=steps, guide_scale=guide, seed=c["seed"],
                              offload_model=True)
        arr = ((video.float().clamp(-1, 1) + 1) * 127.5).round().byte().permute(1, 2, 3, 0).cpu().numpy()
        T, H, W, _ = arr.shape
        p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                              "-r", "16", "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "6",
                              "-pix_fmt", "yuv444p", "/tmp/out.mp4"], stdin=subprocess.PIPE)
        p.stdin.write(arr.tobytes()); p.stdin.close(); p.wait()
        out.append({"name": c["name"], "mp4": open("/tmp/out.mp4", "rb").read(), "gen_s": round(time.time() - t1, 1),
                    "shape": [int(T), int(H), int(W)]})
        # vmwalk fix: keep each finished clip on the volume at once, so a stop never loses a done clip
        os.makedirs("/w/moves-out", exist_ok=True)
        open(f"/w/moves-out/{c['name']}.mp4", "wb").write(out[-1]["mp4"]); vol.commit()
        print(c["name"], "done", out[-1]["gen_s"], "s", arr.shape, flush=True)
    return {"clips": out, "load_s": round(t_load, 1), "container_s": round(time.time() - t0, 1), "attention": attn,
            "gpu_name": torch.cuda.get_device_name(0),
            "peak_vram_gb": round(torch.cuda.max_memory_allocated() / 2**30, 1)}


@app.function(gpu=GPU, memory=MEM_GB * 1024, timeout=100 * 60, volumes={"/w": vol})
def generate(clips: list, width: int, height: int, steps: int, shift: float, guide: float) -> dict:
    return _run(clips, width, height, steps, shift, guide)


@app.function(gpu="H100", memory=MEM_GB * 1024, timeout=40 * 60, volumes={"/w": vol})
def generate_one(clip: dict, width: int, height: int, steps: int, shift: float, guide: float) -> dict:
    """vmwalk: ONE clip per container (H100), run in parallel with .map; each returns the moment it is done."""
    return _run([clip], width, height, steps, shift, guide)


def _save(here, c, src, spec, r, wall):
    used = "H100" if "H100" in r["gpu_name"] else "A100-80GB"
    cost = r["container_s"] / 3600 * (RATE[used] + MEM_GB * 0.008)
    outp = here / "raw" / f"{c['name']}.mp4"
    outp.write_bytes(c.pop("mp4"))
    meta = {"model": "IndexTeam/Index-anisora V3.2 (Wan2.2 i2v-A14B base)", **src, "steps": spec.get("steps", 8),
            "shift": spec.get("shift", 5.0), "guide": spec.get("guide", 1.0), "fps": 16, "gpu": used, **c, **r,
            "container_cost_usd": round(cost, 3), "wall_s": round(wall, 1)}
    outp.with_suffix(".json").write_text(json.dumps(meta, indent=1))
    print(json.dumps({"clip": c["name"], "gpu": used, "container_s": r["container_s"], "load_s": r["load_s"],
                      "gen_s": c["gen_s"], "cost_usd": round(cost, 3)}), flush=True)
    return cost


@app.local_entrypoint()
def parallel(jobs: str):
    """vmwalk: one H100 container per clip, all at once; each clip is written to raw/ as soon as it comes back."""
    here = pathlib.Path(__file__).resolve().parent
    spec = json.loads(pathlib.Path(jobs).read_text())
    clips = [{"name": c["name"], "image": (here / c["image"]).read_bytes(),
              "last": (here / c["last"]).read_bytes() if c.get("last") else b"", "keys": [],
              "width": c.get("width", spec["width"]), "height": c.get("height", spec["height"]),
              "prompt": c["prompt"], "seed": c.get("seed", 4096), "frames": c.get("frames", spec["frames"])}
             for c in spec["clips"]]
    by = {c["name"]: c for c in spec["clips"]}
    t0 = time.time(); total = 0.0
    args = (spec["width"], spec["height"], spec.get("steps", 8), spec.get("shift", 5.0), spec.get("guide", 1.0))
    for r in generate_one.map(clips, *[[a] * len(clips) for a in args], order_outputs=False):
        c = r.pop("clips")[0]
        total += _save(here, c, by[c["name"]], spec, r, time.time() - t0)
    print(json.dumps({"run": jobs, "total_cost_usd": round(total, 3), "wall_s": round(time.time() - t0, 1)}))


@app.local_entrypoint()
def main(jobs: str):
    here = pathlib.Path(__file__).resolve().parent
    spec = json.loads(pathlib.Path(jobs).read_text())
    clips = []
    for c in spec["clips"]:
        assert (c.get("frames", spec["frames"]) - 1) % 8 == 0, "frames must be 8x+1"
        clips.append({"name": c["name"], "image": (here / c["image"]).read_bytes(),
                      "last": (here / c["last"]).read_bytes() if c.get("last") else b"",
                      "keys": [((here / k).read_bytes(), p) for k, p in c.get("keys", [])],
                      "width": c.get("width", spec["width"]), "height": c.get("height", spec["height"]),
                      "prompt": c["prompt"], "seed": c.get("seed", 4096), "frames": c.get("frames", spec["frames"])})
    t0 = time.time()
    r = generate.remote(clips, spec["width"], spec["height"], spec.get("steps", 8), spec.get("shift", 5.0),
                        spec.get("guide", 1.0))
    wall = time.time() - t0
    got = r.pop("clips")
    used = "H100" if "H100" in r["gpu_name"] else "A100-80GB"
    cost = r["container_s"] / 3600 * (RATE[used] + MEM_GB * 0.008)
    for c, src in zip(got, spec["clips"]):
        outp = here / "raw" / f"{c['name']}.mp4"
        outp.write_bytes(c.pop("mp4"))
        meta = {"model": "IndexTeam/Index-anisora V3.2 (Wan2.2 i2v-A14B base)", **src, "width": spec["width"],
                "height": spec["height"], **{k: src[k] for k in ("width", "height") if k in src}, "steps": spec.get("steps", 8), "shift": spec.get("shift", 5.0),
                "guide": spec.get("guide", 1.0), "fps": 16, "gpu": used, **c, **r,
                "run_cost_usd": round(cost, 3), "clips_in_run": len(got), "wall_s": round(wall, 1)}
        outp.with_suffix(".json").write_text(json.dumps(meta, indent=1))
    print(json.dumps({"run": jobs, "container_s": r["container_s"], "load_s": r["load_s"],
                      "gen_s": [c["gen_s"] for c in got], "run_cost_usd": round(cost, 3)}))
