"""texts.py DIR N FILE...: texts of soundtrack N (between zeros, 10+ characters) with no text of the same length in any FILE within 1.2 units (root mean square of heights). python3 -I -B"""
import sys, re, collections, numpy as np
a = np.arange(256) ^ 0x55; s = (a & 0x70) >> 4; m = (a & 15) << 4; L = np.where(a & 128, 1, -1)*np.where(s == 0, m+8, (m+0x108) << np.maximum(s-1, 0))/256.
b = open(f"{sys.argv[1]}/F{sys.argv[2]}.bin", "rb").read(); O = collections.defaultdict(set)
R = re.compile(rb"\x00([\x09\x0a\x0d\x20-\x7f]{10,300})(?=\x00)")
P = rb"[a-z]:\\(?:win-2623-64|cef)\\download(?:_2704)?\\"        # another builder's folder, put level with the one heard
for f in sys.argv[3:]:
    for x in re.finditer(rb"(?<![\x09\x0a\x0d\x20-\x7e])([\x09\x0a\x0d\x20-\x7e]{10,300})(?=\x00)", re.sub(P, lambda m: b"d:\\cef-20160616\\", open(f, "rb").read(), flags=re.I)): O[len(x[1])].add(x[1])
O = {k: (sorted(v), L[np.array([list(q) for q in sorted(v)])]) for k, v in O.items()}; n = g = 0; out = []
for x in R.finditer(b):
    t = x[1]; n += 1; e = 99.; w = b""
    if len(t) in O: d = ((O[len(t)][1]-L[list(t)])**2).mean(1)**.5; i = int(d.argmin()); e, w = float(d[i]), O[len(t)][0][i]
    if e < 1.2: g += 1
    else: out.append((x.start()+1, t, e, w))
print("texts", n, "with a counterpart", g, "without", len(out))
for p, t, e, w in out: print(hex(p), len(t), t.decode("latin1")[:170].replace("\n", "\\n"), "| %.1f" % e)
