# earshot test (lab/earshot, 2026-10-28)

Sourabh sent an Instagram reel (life.with.akshat_, De9yxpuIG6X) listing three "sound for Claude video" tools and asked
if they help our sound agents. Verdict and first test here.

## The three tools
| tool | verdict |
|---|---|
| earshot (github.com/Leonxlnx/earshot, MIT, v0.4.0) | its ears are useful: `timeline`/`sheet` (listening transcript + picture), `describe`, `rank` downloads against a description, `find` the best take in a long file. Its launch-film side (critique scorecard, `kit`, code-made whoosh bank) does not fit our story films |
| Openverse (api.openverse.org) | wider free search (includes Commons, Freesound); licence per file, CC0 / CC BY only, never NC. API returned a 500 on 2026-10-28, not tested |
| Real SFX (Claude Code skill) | 78 UI sounds only: no use for family stories |

## Install (not in git)
`lab/earshot/.venv` (uv, Python 3.11) with `uv pip install ./src` (clone of the repo in `src/`). Models (CLAP
larger_clap_general + AST AudioSet, ~1.1 GB) in `~/.cache/earshot/hf`. CPU only; each CLI call loads the models
(~30-90 s). `.venv/bin/earshot doctor` checks it.

## Test 1: YouTube intro opening-v1 (29.2 s)
`earshot timeline <mp4> --video <mp4>` and `earshot sheet` (picture: frames, events, spectrogram, loudness, cut sync).
`test/opening-v1-timeline.json` is not saved (prints); `test/opening-v1-sheet.png` is the picture.
- Found what our checks missed: 7.4 to 23.0 s (the frozen world) sits at about -41 LUFS with only a sub-100 Hz tone: on a
  phone that is silence for 15.6 s. Footsteps barely register (2 of ~8 detected). The glass tap lands 47 ms before
  the S1-02 cut.
- Wrong or useless for us: voice lines tagged "glockenspiel note" / "speech synthesizer" (tags are hints); the
  "cuts without a hit" count is a launch-film metric (story cuts need no hit).
- Use: run `sheet` on every render and give the PNG to the sound reviewer; trust the measurements and the picture, not
  the tags.

## Use on the YouTube intro (2026-10-28)
`earshot sheet <mp4> --video <mp4> -o <png>` on every opening render (v3 to v7): it caught near-silent stretches
(dead air on phones) and counted the footsteps (13 of 13 detected in v6/v7). Trust the measurements, not the tags.
