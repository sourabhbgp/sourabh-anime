#!/usr/bin/env python3
"""Write video/specs/<scene>.json for every scene from media/voice/timing.json.

Each spec holds the scene's exact duration and every spoken word with its time
from the scene start: what a scene agent keys its motion to. Honours
video/specs/_splits.json the same way build_video.py does. Existing specs are
overwritten (they are derived, never hand-edited).

Usage:
    python3 scripts/make_specs.py projects/<reel>
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from build_video import load, scene_list, words_for  # noqa: E402


def main():
    project = Path(sys.argv[1])
    v, timing, splits = load(project)
    for sid, b, s, e in scene_list(v, timing, splits):
        spec = {"id": sid, "duration": round(e - s, 3), "words": words_for(b, s, e)}
        (v / "specs" / f"{sid}.json").write_text(json.dumps(spec, indent=1))
        print(f"  {sid}: {spec['duration']:.2f}s, {len(spec['words'])} words")


if __name__ == "__main__":
    main()
