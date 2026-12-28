"""corpus.py OUT FOLDER... : every different file of 2,048 bytes or more, end to end in OUT.bin, with OUT.tsv (start, size, SHA-256, copies, first name, folder). Our own work files are left out: loose files at the top of a scratch folder, arrays, and lockright/work. python3 -I -B"""
import sys, os, hashlib
out = sys.argv[1]; seen = {}; pos = 0; rows = []; small = tot = own = 0; OWN = (".npy", ".npz", ".pkl", ".f32", ".wav", ".i16")
with open(out+".bin", "wb") as o:
    for t in sys.argv[2:]:
        tag = "/".join(t.split("/")[-2:]) if t.endswith("/dl") else os.path.basename(t)
        for d, ds, fs in os.walk(t):
            ds.sort()
            if d == t and "work" in ds: ds.remove("work")
            for f in sorted(fs):
                p = os.path.join(d, f)
                if os.path.islink(p) or not os.path.isfile(p): continue
                if d == t or f.endswith(OWN): own += 1; continue
                z = os.path.getsize(p); tot += 1
                if z < 2048: small += 1; continue
                h = hashlib.sha256()
                with open(p, "rb") as i:
                    while b := i.read(1 << 24): h.update(b)
                h = h.hexdigest()
                if h in seen: rows[seen[h]][3] += 1; continue
                seen[h] = len(rows); rows.append([pos, z, h, 1, tag+"/"+os.path.relpath(p, t), tag]); pos += z
                with open(p, "rb") as i:
                    while b := i.read(1 << 24): o.write(b)
with open(out+".tsv", "w") as o:
    for r in rows: o.write("%d\t%d\t%s\t%d\t%s\t%s\n" % tuple(r))
from collections import Counter; c = Counter(); n = Counter()
for r in rows: c[r[5]] += r[1]; n[r[5]] += 1
print(f"{tot} files, {small} under 2,048 bytes, {own} own work files left out, {len(rows)} different, {pos:,} bytes")
for k in c: print(f"  {k}: {n[k]} different, {c[k]:,} bytes")
