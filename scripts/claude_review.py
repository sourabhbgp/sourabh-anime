"""One-shot Claude review on the Console credit: images plus a text brief in, a markdown report out.

Usage: .venv-parler/bin/python scripts/claude_review.py <brief.md> <out.md> <image-or-text-file> [more ...]
The key is read from .env here only, never exported, so Claude Code's own billing is not touched.
PNG/JPG go as images, each labelled by file name; other files go as text. Downscaled to 1024 px on the long side.
"""
import base64, io, os, sys
from pathlib import Path
import anthropic
from PIL import Image

root = Path(__file__).resolve().parent.parent
key = next(l.split("=", 1)[1].strip() for l in (root / ".env").read_text().splitlines() if l.startswith("ANTHROPIC_API_KEY="))
brief, out, files = Path(sys.argv[1]), Path(sys.argv[2]), [Path(p) for p in sys.argv[3:]]

content = []
for f in files:
    if f.suffix.lower() in (".png", ".jpg", ".jpeg"):
        im = Image.open(f).convert("RGB"); im.thumbnail((1024, 1024))
        b = io.BytesIO(); im.save(b, "JPEG", quality=88)
        content.append({"type": "text", "text": f"Image: {f.name}"})
        content.append({"type": "image", "source": {"type": "base64", "media_type": "image/jpeg", "data": base64.b64encode(b.getvalue()).decode()}})
    else:
        content.append({"type": "text", "text": f"File {f.name}:\n{f.read_text()}"})
content.append({"type": "text", "text": brief.read_text()})

client = anthropic.Anthropic(api_key=key)
with client.messages.stream(model="claude-opus-5-5", max_tokens=int(os.environ.get("MAXTOK", "32000")), thinking={"type": "adaptive"},
                            output_config={"effort": os.environ.get("EFFORT", "high")}, messages=[{"role": "user", "content": content}]) as s:
    msg = s.get_final_message()
if msg.stop_reason == "refusal":
    sys.exit("refused: " + str(msg.stop_details))
out.write_text("".join(b.text for b in msg.content if b.type == "text"))
u = msg.usage
print(f"{out} stop={msg.stop_reason} in={u.input_tokens} out={u.output_tokens} cost~${u.input_tokens*4e-6+u.output_tokens*20e-6:.2f}")
