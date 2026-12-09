"""Load the r14l chain (render_r14l.py) as a module, without rendering."""
import importlib.util, sys
from pathlib import Path
PRJ = Path("/Users/sourabh/Desktop/sourabh-anime/projects/reel14-darwaza")
def load(old=False):
    argv = sys.argv
    sys.argv = [str(PRJ / "video/r14/render_r14l.py"), "/tmp/x", "0", "0"] + (["--old"] if old else [])
    spec = importlib.util.spec_from_file_location("render_r14l", PRJ / "video/r14/render_r14l.py")
    M = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(M)
    sys.argv = argv
    return M
