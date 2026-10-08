# PINNED bed positions (2026-10-07, S5 doctor): the reel-wide bed (strings "Unraveling", Scott Buckley; piano "Sad Trio",
# Kevin MacLeod; both CC BY 4.0) is anchored at S4's START, the file positions S4 v5 was approved on (S2 v6 11.90 +
# S3 v6 11.20 after S1's segment). Scenes before S4 count BACK from it, scenes after count forward, so changing the length
# of S2 or S3 never moves the music under S4 and S5 again (S2 v7 enters from silence, so its start is free).
#   p4(f)       S4 start            s3_start(f) = p4 - S3_DUR (S3 ends exactly where S4 starts)
#   s5_start(f) = p4 + S4_DUR       s2_start(f) = p4 - S3_DUR - S2_DUR (S2 v7 ends exactly where S3 starts)
#   p5end(f)    = s5_start + S5_SPAN (22.00, PINNED: S6 always starts at the same file point; S5 v3b skips 0.90 s inside)
import subprocess
S1_DUR, TAIL_DB = 29.70, 5.0                     # S1 v12 offset constant (unchanged); S1's tail gain
S1_LAYERS = [("unraveling.mp3", 35.62, 15.37, -29.3, 1.5, 1.5), ("sad-trio.mp3", 36.99, 18.69, -28.8, 1.2, 1.5)]
S2V6, S3V6 = 11.90, 11.20                        # the lengths S4 v5's music was approved on
S4_DUR = float(subprocess.run(["python3", "video-p2/s4/make_s4.py", "--dur"], capture_output=True, text=True, check=True).stdout)   # live (2026-10-08, version four: 21.90; v5 23.30)
import math
def _s2_dur(): return math.ceil(float(subprocess.run(["python3", "video-p2/s2/make_s2v8.py", "--dur"], capture_output=True, text=True, check=True).stdout) * 30 - 1e-6) / 30   # S2 v8d: make 7.45 -> the render's 224 frames 7.4667 (2026-10-08: was make_s2v7 7.45, a 17 ms backstep at the S2/S3 music join)
def since_s1(f):
    for n, off, t0, *_ in S1_LAYERS:
        if n == f: return off + (S1_DUR - t0)
    raise KeyError(f)
def _dur(cmd): return float(subprocess.run(cmd, capture_output=True, text=True, check=True).stdout)
def s3_dur(): return _dur(["python3", "video-p2/s3/make_s3.py", "--dur"])
def s5_dur(): return _dur(["python3", "video-p2/s5/make_s5v3.py", "--dur"])
def p4(f): return since_s1(f) + S2V6 + S3V6
def s3_start(f): return p4(f) - s3_dur()
def s2_start(f): return s3_start(f) - _s2_dur()
def s5_start(f): return p4(f) + S4_DUR
S5_SPAN = s5_dur() if __import__("os").environ.get("S5_SPAN_LIVE", "1") == "1" else 22.00   # (2026-10-08, version four: = the S5 length, no skip inside S5; S6 starts where S5 ends) was PINNED 22.00 (S5_SPAN_LIVE=0)
def p5end(f): return s5_start(f) + S5_SPAN
if __name__ == "__main__":   # print the chain and check it is continuous
    for f, *_ in S1_LAYERS:
        print(f"{f:15s} S2 {s2_start(f):.3f} | S3 {s3_start(f):.3f} | S4 {p4(f):.3f} | S5 {s5_start(f):.3f} | S6 {p5end(f):.3f}")
