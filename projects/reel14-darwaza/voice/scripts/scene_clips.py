"""For every take: beats/<take>/scene.wav = its beats in order (guard dropped), 0.35 s apart, each at -19 LUFS
(so auditions compare voices, not levels). Usage: <py> scene_clips.py <take> ..."""
import json, sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from join import RATE, load, lufs, save  # noqa: E402

here = Path(__file__).resolve().parents[1]
for take in sys.argv[1:]:
    d = here / "beats" / take
    heard = json.loads((d / "heard.json").read_text())
    parts = []
    for h in heard:
        p = d / f"{h['id']}.wav"
        y = load(p)
        lv = lufs(p)
        if lv is not None:
            y = y * 10 ** ((-19 - lv) / 20)
        pk = np.abs(y).max()
        if pk > 0.89:
            y = y * 0.89 / pk
        parts += [y, np.zeros(int(0.35 * RATE), dtype=np.float32)]
    save(np.concatenate(parts), d / "scene.wav")
    print(take)
