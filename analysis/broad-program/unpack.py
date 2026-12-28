"""unpack.py FILE_OR_FOLDER OUT : opens archives in archives with 7z only, each into its own new folder"""
import sys, os, subprocess, hashlib
seen = set()
def run(p, o, t=None): os.makedirs(o); subprocess.run(["nice", "7z", "x", "-y", "-p", "-bso0", "-bsp0", "-bse0", "-o"+o]+(["-t"+t] if t else [])+[p], stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=900)
def go(p, o, depth):
    if os.path.islink(p) or os.path.getsize(p) < 1024 or depth > 6: return
    b = open(p, "rb").read(); h = hashlib.sha1(b).digest()
    if h in seen: return
    seen.add(h); k = None
    if b[:4] in (b"MSCF", b"PK\3\4", b"7z\xbc\xaf", b"MSWI") or b[:8] == b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1" or b[:2] == b"\x1f\x8b": k = ""
    elif b[:2] == b"MZ" and (b"MSCF" in b[1024:] and (b"MSCF\0\0\0\0" in b) or b"7z\xbc\xaf\x27\x1c" in b or b"PK\3\4" in b): k = "#"
    elif b[32769:32774] == b"CD001" or b[0x8001:0x8006] == b"CD001": k = ""
    elif b"MSCF\0\0\0\0" in b[:200000]: k = "#"
    del b
    if k is None: return
    try: run(p, o, k or None)
    except subprocess.TimeoutExpired: print("time out", p); return
    for d, _, fs in os.walk(o):
        for f in fs:
            q = os.path.join(d, f)
            if os.path.islink(q): os.unlink(q); continue
            os.chmod(q, 0o600); go(q, q+"_", depth+1) if not d[len(o):].count("_/") else None
src, out = sys.argv[1:3]; os.makedirs(out, exist_ok=True)
L = [src] if os.path.isfile(src) else [os.path.join(d, f) for d, _, fs in os.walk(src) for f in fs]
for p in L:
    o = os.path.join(out, os.path.relpath(p, src).replace("/", "_") if p != src else os.path.basename(p))
    if not os.path.exists(o): go(p, o, 0)
