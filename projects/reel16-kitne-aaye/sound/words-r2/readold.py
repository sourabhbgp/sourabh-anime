import lines, sys, subprocess
lines.W.update({f"old-{k}": v[1:] for k, v in lines.O.items()}); s = lines.spec
lines.spec = lambda n: lines.O[n[4:]] if n.startswith("old-") else s(n)
exec(open("readback.py").read())
