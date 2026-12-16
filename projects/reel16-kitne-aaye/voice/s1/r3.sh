# measure: sh r3.sh take ...   (hear + contour)
../../../../.venv-voice/bin/python hear.py $(for t in "$@"; do echo takes/$t.mp3; done) 2>/dev/null </dev/null
uv run -q --no-project --python 3.12 --with numpy,scipy,soundfile,pyloudnorm,praat-parselmouth python contour.py "$@" </dev/null
