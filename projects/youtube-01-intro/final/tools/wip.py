"""Log a draft for the live page (Sourabh 2026-10-28): copy it to art/wip/<shot>/<name>, add a one-line verdict to
notes.json under that path. Usage: wip.py <shot> <file> <name> "<verdict>"   Status first line: wip.py --status "<text>" """
import json, shutil, sys
from pathlib import Path
F = Path("/Users/sourabh/Desktop/sourabh-anime/projects/youtube-01-intro/final")
if sys.argv[1] == "--status":
    st = F / "STATUS.txt"; lines = st.read_text().splitlines() if st.exists() else []
    st.write_text("\n".join([sys.argv[2]] + lines[1:]) + "\n"); sys.exit()
shot, src, name, verdict = sys.argv[1:5]
d = F / "art/wip" / shot; d.mkdir(parents=True, exist_ok=True); shutil.copy(src, d / name)
nj = F / "notes.json"; notes = json.loads(nj.read_text()); notes[f"art/wip/{shot}/{name}"] = verdict
nj.write_text(json.dumps(notes, indent=1, ensure_ascii=False)); print("logged", shot, name)
