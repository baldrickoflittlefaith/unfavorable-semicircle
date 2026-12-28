"""typed_control.py PATHLIST : test 3b. Files that hold 1499, -1499, 1500, -1500 as stored texts. Plain bytes, python3 -I."""
import sys, struct
n = 0; t = lambda s: struct.pack("<i", len(s)+1)+s.encode()+b"\0"; K = ("1499", "-1499", "1500", "-1500"); some = {k: 0 for k in K}
for f in open(sys.argv[1]):
    b = open(f[:-1], "rb").read()
    if b[:4] != b"\xc1\x83\x2a\x9e" or b"EdGraph" not in b: continue
    n += 1; h = [k for k in K if t(k) in b]
    for k in h: some[k] += 1
    if len(h) >= 3: print("/".join(f[:-1].split("/")[-2:]), h)
print("Blueprints read", n, "with each number", some)
