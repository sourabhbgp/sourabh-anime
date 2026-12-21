"""Pitch, pace, level of the six papa-exam takes beside his lines in the scene. run.sh meas_exam.py"""
import io, contextlib, cuts
cuts.OLD = [("kisne-3", "takes/papa-kisne-3.mp3", 1.0, 2.46, 6, "P"), ("khud-3", "takes/papa-khud-3.mp3", 2.12, 2.66, 1, "P"), ("baat-2 (out)", "takes/papa-baat-2.mp3", .02, 2.56, 12, "P"), ("subah-2 morning", "takes/papa-subah-2.mp3", .17, 2.24, 7, "P")] + [r for r in cuts.OLD if r[-1] == "P"]
E = {1: (.05, 1.16, 1.53, 2.60), 2: (.10, 1.29, 1.66, 2.80), 3: (.26, 1.58, 2.08, 3.18), 4: (.31, 1.49, 2.03, 3.02), 5: (3.72, 4.88, 5.27, 6.28), 6: (2.48, 3.84, 4.24, 5.24)}
cuts.NEW = [r for i, (a, b, c, d) in E.items() for r in ((f"exam-{i} A", f"takes/papa-exam-{i}.mp3", a, b, 5, "P"), (f"exam-{i} B", f"takes/papa-exam-{i}.mp3", c, d, 7, "P"))]
import measure6
