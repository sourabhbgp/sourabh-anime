# Kaggle full training (1500 steps, 512px, checkpoint every 250). Was probe: can ai-toolkit train a Z-Image-Turbo LoRA on this free GPU? Runs ~10 steps and reports VRAM and speed.
import os, subprocess, sys, time, glob, shutil
def sh(c): print("+",c,flush=True); r=subprocess.run(c,shell=True); return r.returncode
os.environ["HF_HOME"]="/tmp/hf"; os.environ["PYTORCH_CUDA_ALLOC_CONF"]="expandable_segments:True"; os.environ["HF_HUB_ENABLE_HF_TRANSFER"]="1"
sh("nvidia-smi --query-gpu=name,memory.total --format=csv")
sh("df -h /tmp /kaggle/working | tail -2")
sh("git clone -q --depth 1 https://github.com/ostris/ai-toolkit /tmp/aitk")
sh("python --version; python -c 'import torch;print(torch.__version__, torch.cuda.is_available())'")
reqs=[l.strip() for l in open("/tmp/aitk/requirements_base.txt") if l.strip() and not l.startswith(("#","-r"))]
failed=[]
for r in reqs:
    if subprocess.run(f"pip install -q '{r}' 2>&1 | tail -2",shell=True,capture_output=True,text=True).returncode!=0: failed.append(r)
    out=subprocess.run(f"python -c 'import importlib.metadata as m;print(1)'",shell=True,capture_output=True,text=True)
# pip in a pipe hides failures; verify key imports instead
for mod in ["oyaml","diffusers","transformers","optimum.quanto","torchao","peft","bitsandbytes","lycoris","prodigyopt","kornia","timm"]:
    r=subprocess.run(f"python -c 'import {mod}'",shell=True,capture_output=True,text=True)
    print("IMPORT",mod,"OK" if r.returncode==0 else "FAIL "+r.stderr.strip().splitlines()[-1][:200],flush=True)
sh("pip install -q hf_transfer 2>&1 | tail -1")
data=glob.glob("/kaggle/input/**/01.png",recursive=True); print("data:",data,flush=True)
ddir=os.path.dirname(data[0]); shutil.copytree(ddir,"/tmp/ds",dirs_exist_ok=True)
STEPS=1500
cfg=f"""job: extension
config:
  name: leadboy_v1
  process:
    - type: sd_trainer
      training_folder: /kaggle/working/out
      device: cuda:0
      trigger_word: leadboy
      network: {{type: lora, linear: 16, linear_alpha: 16}}
      save: {{dtype: float16, save_every: 250, max_step_saves_to_keep: 8}}
      datasets:
        - folder_path: /tmp/ds
          caption_ext: txt
          resolution: [512]
          cache_latents_to_disk: true
      train:
        batch_size: 1
        steps: {STEPS}
        gradient_accumulation_steps: 1
        train_unet: true
        train_text_encoder: false
        gradient_checkpointing: true
        skip_first_sample: true
        disable_sampling: true
        noise_scheduler: flowmatch
        timestep_type: weighted
        optimizer: adamw8bit
        lr: 0.0001
        dtype: bf16
        unload_text_encoder: false
      model:
        name_or_path: Tongyi-MAI/Z-Image-Turbo
        arch: zimage
        assistant_lora_path: ostris/zimage_turbo_training_adapter/zimage_turbo_training_adapter_v2.safetensors
        quantize: true
        quantize_te: true
        qtype: qfloat8
        low_vram: true
      sample:
        skip_first_sample: true
        disable_sampling: true
        sampler: flowmatch
        sample_every: {max(STEPS,250)}
        width: 768
        height: 768
        prompts:
          - "leadboy, laughing, wearing a white t-shirt, standing in a busy Indian street market at sunset, waist up"
          - "leadboy, serious face, wearing a black hoodie, night city street, head and shoulders"
        guidance_scale: 1
        sample_steps: 9
        seed: 42
        walk_seed: true
"""
open("/tmp/cfg.yaml","w").write(cfg)
t=time.time()
sh("cd /tmp/aitk && python run.py /tmp/cfg.yaml 2>&1 | tr '\\r' '\\n' | grep -v -E '^\\s*$' | tail -60")
print("TOTAL SECONDS",round(time.time()-t),flush=True)
sh("nvidia-smi --query-gpu=memory.used,memory.total --format=csv")
sh("ls -R /kaggle/working/out | head -40")
