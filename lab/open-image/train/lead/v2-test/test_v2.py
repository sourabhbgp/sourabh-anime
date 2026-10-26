# Test LoRA v2 checkpoints on the Mac (mflux, Z-Image-Turbo). Usage: python test_v2.py <checkpoint.safetensors> <tag>
import subprocess, sys, pathlib
HERE = pathlib.Path(__file__).parent; lora, tag = sys.argv[1], sys.argv[2]
TAIL = ("He is a 19-year-old young adult man, adult proportions, mature face, slim but grown-up build, not a child. "
        "His right eye is honey gold and his left eye is dark brown. Normal flat teeth. Anime cel shading, no stickers, no text.")
OUT = "wearing a navy oversized ringer t-shirt with mustard yellow collar and sleeve cuffs and black knee-length shorts"
SHOTS = {
 "full": f"leadboy, full body head to toe, standing in an Indian living room, {OUT}, white rubber flip-flops with navy straps, holding a phone at chest height in his right hand, keyhole-shaped birthmark on the back of his right hand, smiling",
 "hands": f"leadboy, waist-up, sitting at a dining table holding a steel glass of chai in his right hand, keyhole-shaped birthmark on the back of his right hand, {OUT}, morning light",
 "scene": f"leadboy, knee-up, standing in an Indian kitchen talking and laughing, {OUT}, evening light",
}
for k, p in SHOTS.items():
    subprocess.run(["mflux-generate-z-image-turbo", "-m", "OsaurusAI/Z-Image-Turbo-mflux-8bit", "--base-model", "z-image-turbo",
                    "--lora", lora, "1.0", "--seed", "4242", "--width", "768", "--height", "1152",
                    "--prompt", f"{p}. {TAIL}", "--output", str(HERE / f"{tag}-{k}.png")], check=True)
    print(tag, k, "done", flush=True)
