import sys, json, importlib
out = "/Users/sourabh/Desktop/instagram-brand/projects/everyday-ai-mummy-birthday-hi/video/compositions/"
for name in sys.argv[1:]:
    m = importlib.import_module(name)
    open(out + m.S + ".html", "w").write(m.build())
    open(out + m.S + ".sfx.json", "w").write("[\n" + ",\n".join(json.dumps(c) for c in m.sfx) + "\n]\n")
    print("wrote", m.S)
