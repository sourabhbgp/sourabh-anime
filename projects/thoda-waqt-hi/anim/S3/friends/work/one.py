import importlib.util, sys
from pathlib import Path
from PIL import Image
HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))
sys.argv = ["b", "--fps", "24"]
spec = importlib.util.spec_from_file_location("bsv5", HERE.parent / "build_slideshow_v5.py")
B = importlib.util.module_from_spec(spec); spec.loader.exec_module(B)
for t in (30.5, 31.5):
    im = Image.fromarray(B.frame(t))
    im.save(HERE / "work" / f"full_{t}.png")
    im.crop((560, 1180, 760, 1300)).resize((1200, 720), Image.NEAREST).save(HERE / "work" / f"A_{t}.png")
