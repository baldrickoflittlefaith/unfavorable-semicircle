"""Rebuilds the files of Hearthstone builds 8834 and 9166 from the publisher's public update server, by byte ranges, as data only.
  python -I -B fetch.py WORKFOLDER MINBYTES MAXBYTES  >> sources.txt     needs analysis/lock-ico/mpq_member.py and mpq_patch.py
Members whose final size lies between the two limits are rebuilt. Every patch carries the MD5 of what it expects and of what it makes; both are checked."""
import sys, os, re, struct, hashlib, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../lock-ico"))
import mpq_member as mm; from mpq_patch import rle
U = "http://dist.blizzard.com.edgesuite.net/hs-pod/beta/NA/4944.direct/"; AR = [("4944", "base-Win.MPQ"), ("8416", "Updates/hs-0-8416-Win-final.MPQ"), ("8834", "Updates/hs-8416-8834-Win-final.MPQ"), ("9166", "Updates/hs-8834-9166-Win-final.MPQ")]
W, lo, hi = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); got = [0]; rng0 = mm.rng
def rng(u, a, n):                                             # in pieces of 16 MB, so that no request is long
    out = b"".join(rng0(u, a + i, min(n - i, 1 << 24)) for i in range(0, n, 1 << 24)); got[0] += len(out); return out
mm.rng = rng
def patch(old, d):
    size, before, after = struct.unpack_from("<III", d, 4); a, b = d[24:40], d[40:56]; kind = d[64:68]; q = d[68:]
    if old is not None and hashlib.md5(old).digest() == b: return old
    if kind == b"COPY": new = q[:after]
    else:
        assert old is not None and hashlib.md5(old).digest() == a, "wrong starting version"
        if q[:8] != b"BSDIFF40": q = rle(q)
        c, e, n = struct.unpack_from("<QQQ", q, 8); O = np.frombuffer(old, "u1"); D = np.frombuffer(q, "u1", e, 32 + c); X = np.frombuffer(q, "u1", -1, 32 + c + e); new = np.empty(n, "u1"); i = j = p = k = 0
        for add, mov, seek in struct.iter_unpack("<III", q[32:32 + c]):
            z = O[p:p + add]; new[k:k + add] = D[i:i + add]; new[k:k + len(z)] += z; i += add; p += add; k += add; new[k:k + mov] = X[j:j + mov]; j += mov; k += mov; p += -(seek & 0x7fffffff) if seek >> 31 else seek
        new = new.tobytes()
    assert hashlib.md5(new).digest() == b, "result does not match its checksum"; return new
M = [(v, mm.MPQ(U + a)) for v, a in AR]; names = {}
for v, m in M:
    for l in m.read("(listfile)")[3].decode("utf8", "replace").splitlines():
        l = l.strip()
        if l and m.find(l) and not l.startswith("("): names.setdefault(l, {})[v] = m.find(l)[2]
for n, h in sorted(names.items(), key=lambda x: max(x[1].values())):
    s = max(h.values())
    if not lo <= s < hi: continue
    cur, made = None, []
    try:
        for v, m in M:
            f = m.find(n)
            if not f: continue
            _, fl, hd, d = m.read(n); cur = patch(cur, d) if d[:4] == b"PTCH" else d
            if v in ("8834", "9166"): made.append(v)
            if v != "4944" or n not in names or len(h) == 1:
                out = os.path.join(W, "files", ("9166" if v == "9166" else "8834" if v == "8834" else "8834-9166 unchanged") ); keep = v in ("8834", "9166") or not any(x in h for x in ("8834", "9166")) and v == max(h)
                if keep: p = os.path.join(out, n.replace("\\", "/")); os.makedirs(os.path.dirname(p), exist_ok=True); open(p, "wb").write(cur); print(hashlib.sha1(cur).hexdigest(), len(cur), os.path.basename(out), n, flush=True)
    except Exception as e: print("FAILED", n, v, type(e).__name__, str(e)[:120], flush=True)
print(f"# downloaded {got[0]} bytes for members of {lo} to {hi} bytes", flush=True)
