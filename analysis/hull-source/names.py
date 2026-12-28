"""names.py PATHLIST : files whose plain bytes hold "paddle"; lists the names with L/Left/R/Right before it. Files are only read as bytes. Run with python3 -I."""
import sys, re, os, collections
P = re.compile(rb"[A-Za-z0-9_ ]{0,24}[Pp][Aa][Dd][Dd][Ll][Ee][A-Za-z0-9_ ]{0,24}"); n = 0
for f in open(sys.argv[1]):
    f = f.rstrip("\n")
    try: b = open(f, "rb").read(60_000_000)
    except OSError: continue
    n += 1; low = b.lower()
    if b"paddle" not in low and b"p\0a\0d\0d\0l\0e" not in low: continue
    s = collections.Counter(m.group().decode() for m in P.finditer(b)); s.update(m.group().decode() for m in P.finditer(b.replace(b"\0", b"")) if b"p\0a\0d\0d\0l\0e" in low)
    k = [w for w in s if re.search(r"(?i)(^|[^a-z])(l|left|r|right)[ _]?paddle|paddle ?_?speed", w)]
    print("/".join(f.split("/")[-2:]), len(b), "names", sorted(set(k))[:12] if k else sorted(s)[:4], flush=True)
print("files read", n)
