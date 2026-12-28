"""texts.py FILE FROM TO : the stored texts [length,0,0,0][letters][0] in a file, in order, engine words shortened. Texts with a path sign are left out. Read as bytes only; python3 -I."""
import sys, re
b = open(sys.argv[1], "rb").read()[int(sys.argv[2]):int(sys.argv[3])]; i = 0; o = []
while i < len(b)-5:
    n = b[i]
    if 2 <= n <= 90 and b[i+1:i+4] == b"\0\0\0" and i+4+n <= len(b) and b[i+3+n] == 0 and all(31 < c < 127 for c in b[i+4:i+3+n]):
        t = b[i+4:i+3+n].decode()
        if not re.search(r"[/\\:@]", t): o.append((i+int(sys.argv[2]), t))
        i += 4+n
    else: i += 1
print("  ".join("%d %s" % x for x in o))
