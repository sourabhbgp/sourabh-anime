import re, subprocess
s = re.findall(r'src="([^"]+)"', open("listen.html").read()); bad = 0
for u in s:
    c = subprocess.run(["curl", "-s", "-r", "0-99", "-o", "/dev/null", "-w", "%{http_code}", "http://127.0.0.1:8771/" + u], capture_output=True, text=True).stdout
    if c != "206": bad += 1; print(u, c)
print(len(s), "clips, bad", bad)
