#!/bin/sh
exec uv run -q --offline --python 3.12 --with numpy --with opencv-python-headless --with pillow python "$@"
