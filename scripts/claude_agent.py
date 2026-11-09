"""A shell agent on the Console credit: a brief in, it works with a bash tool in this repo, a report out.

Usage: .venv-parler/bin/python scripts/claude_agent.py <brief.md> <report.md> [max_usd=20]
The key is read from .env here only, never exported, so Claude Code's billing is untouched. Every step goes to <report.md>.log. At 70% of max_usd the agent is told to finish the deliverable and report; hard stop at max_usd.
"""
import base64, io, subprocess, sys
from pathlib import Path
import anthropic
from PIL import Image

root = Path(__file__).resolve().parent.parent
key = next(l.split("=", 1)[1].strip() for l in (root / ".env").read_text().splitlines() if l.startswith("ANTHROPIC_API_KEY="))
brief, out = Path(sys.argv[1]), Path(sys.argv[2]); cap = float(sys.argv[3]) if len(sys.argv) > 3 else 20.0
log = open(str(out) + ".log", "a", buffering=1)
TOOL = {"name": "bash", "description": f"Run a bash command in {root}. Output is cut to 8000 characters, 580 s limit.",
        "input_schema": {"type": "object", "properties": {"command": {"type": "string"}}, "required": ["command"]}}
VIEW = {"name": "view_image", "description": "Look at a PNG or JPG in the repo (path relative to the repo root). Downscaled to 1024 px; crop first for detail.",
        "input_schema": {"type": "object", "properties": {"path": {"type": "string"}}, "required": ["path"]}}
SYSTEM = "You work alone in a local repo through bash. Never read or print .env, never git commit or push, never delete files you did not create. Keep tool output short. When done, reply with the final report and no tool call."
BLOCK = (".env", "git commit", "git push", "git reset", "git checkout", "rm -rf")

def view(p):
    try:
        im = Image.open(root / p).convert("RGB"); im.thumbnail((1024, 1024)); b = io.BytesIO(); im.save(b, "JPEG", quality=85)
        return [{"type": "image", "source": {"type": "base64", "media_type": "image/jpeg", "data": base64.b64encode(b.getvalue()).decode()}}]
    except Exception as e:
        return f"cannot open: {e}"

def run(cmd):
    if any(b in cmd for b in BLOCK): return "blocked by the harness"
    try:
        r = subprocess.run(cmd, shell=True, cwd=root, capture_output=True, text=True, errors="replace", timeout=580)
        o = (r.stdout + r.stderr) or f"(no output, exit {r.returncode})"
    except subprocess.TimeoutExpired:
        o = "timed out"
    return o if len(o) <= 8000 else o[:4000] + "\n...cut...\n" + o[-4000:]

client = anthropic.Anthropic(api_key=key)
msgs = [{"role": "user", "content": [{"type": "text", "text": brief.read_text()}]}]
cost = 0.0
warned = False
while True:
    for m in msgs:                                    # one rolling cache mark, on the newest block
        if isinstance(m["content"], list):
            for b in m["content"]:
                if isinstance(b, dict): b.pop("cache_control", None)
    msgs[-1]["content"][-1]["cache_control"] = {"type": "ephemeral"}
    with client.messages.stream(model="claude-opus-5-5", max_tokens=32000, thinking={"type": "adaptive"}, output_config={"effort": "high"},
                                system=SYSTEM, tools=[TOOL, VIEW], messages=msgs) as s:
        msg = s.get_final_message()
    u = msg.usage
    cost += (u.input_tokens * 4 + (u.cache_creation_input_tokens or 0) * 5 + (u.cache_read_input_tokens or 0) * .4 + u.output_tokens * 20) / 1e6
    msgs.append({"role": "assistant", "content": msg.content})
    text = "".join(b.text for b in msg.content if b.type == "text")
    if text: log.write(f"\n[say ${cost:.2f}] {text[:1500]}\n")
    calls = [b for b in msg.content if b.type == "tool_use"]
    if not calls or cost > cap:
        out.write_text(text + (f"\n\nSTOPPED at the ${cap} cap." if calls else ""))
        print(f"{out} stop={msg.stop_reason} cost~${cost:.2f}"); break
    res = []
    for c in calls:
        if c.name == "view_image":
            log.write(f"\nview {c.input['path']}\n"); o = view(c.input["path"])
        else:
            log.write(f"\n$ {c.input['command'][:600]}\n"); o = run(c.input["command"]); log.write(o[:1500] + "\n")
        res.append({"type": "tool_result", "tool_use_id": c.id, "content": o})
    if cost > cap * .7 and not warned:                # never stop mid-task: at 70% of the cap, polish ends and the deliverable comes first
        warned = True
        res.append({"type": "text", "text": f"Budget notice: ${cost:.2f} of ${cap} used. Stop polishing now. Produce the required output files first, then write the final report, listing anything left undone."})
    msgs.append({"role": "user", "content": res})
