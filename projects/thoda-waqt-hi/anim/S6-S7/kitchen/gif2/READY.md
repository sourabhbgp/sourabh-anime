# S7 kitchen gif2: READY for the builder (worker kgif2, 2026-11-17). Approved by Sourabh (lip sync + faces).
Frames: `frames24/0216.png .. 0301.png` (941x1672 = the builder's plate size, 24 fps, scene clock t = frame/24,
window 9.0-12.6). `frames24/chart.json`: the 21 distinct frames (each held until the next), window [9.0, 12.6].
Preview: `../kitchen-gif2-preview.mp4` (E1 mix). Notes: `LIPSYNC-READY.md`, `FACES-FIXED.md`.
Hook: `hook.py` = moves/hook.py's own "kitchen" move with the Track reading gif2/frames24:
- every plate S7-01 asks for inside 9.0-12.6 (S7-01a/S7-01b/P1/P2/P3, IB:reach*/IB:bite*) = the gif2 frame on screen
- the builder's own faces (him71a, him71b, mum71b) are OFF for the whole window (gif2 carries faces + lip sync)
- after 12.6 (S7-01's soft out) S7-01a holds gif2's last frame (frames24/0281.png); nothing else changes
Usage in build_s6s7.py (with --v3; replaces `import hook` from moves for the kitchen), e.g. at the top of main():
    sys.path.insert(0, str(HERE / "kitchen" / "gif2")); import hook as kgif2
    kgif2.install(sys.modules[__name__], only=["kitchen"])
(Do not also install moves/hook's "kitchen": this is that move.) Other moves still go through moves/hook.py.
Tested in the real builder (--v3): stills at 9.3, 9.75, 10.9, 11.2, 11.5, 12.4 show gif2 inside the K1 camera; 12.65 is
the soft cut into S7-02.
Rebuild (cv venv: numpy scipy pillow opencv): `build_gif2.py frames strips` (gif/ drawings + lips.py + faces2.py),
(also rewrites frames24/chart.json), then `render_preview.sh`. Shoulder/body variants were stopped (AB-COMPARE.md;
shoulder.py / variant_b.py kept only as the record, not used by the build).
Open (not done): the ladle tap lands near, not ON, the back of his wrist (D09); his laugh at 12.24 is under the potato.
