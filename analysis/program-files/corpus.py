"""corpus.py OUT FOLDER... : every different file of 4,096 bytes or more, end to end in OUT.bin, with OUT.tsv (start, size, SHA-256, number of copies, first name). Files are only read. python3 -I -B"""
import sys, os, hashlib
out = sys.argv[1]; seen = {}; pos = 0; rows = []; small = tot = 0
with open(out+".bin", "wb") as o:
    for t in sys.argv[2:]:
        t, _, tag = t.partition("=")
        for d, _, fs in sorted(os.walk(t)) if os.path.isdir(t) else [(os.path.dirname(t), 0, [os.path.basename(t)])]:
            for f in sorted(fs):
                p = os.path.join(d, f)
                if os.path.islink(p) or not os.path.isfile(p): continue
                b = open(p, "rb").read(); tot += 1; h = hashlib.sha256(b).hexdigest(); nm = tag+"/"+(os.path.relpath(p, t) if os.path.isdir(t) else f)
                if len(b) < 4096: small += 1; continue
                if h in seen: rows[seen[h]][3] += 1; rows[seen[h]][5].append(tag); continue
                seen[h] = len(rows); rows.append([pos, len(b), h, 1, nm, [tag]]); o.write(b); pos += len(b)
with open(out+".tsv", "w") as o:
    for r in rows: o.write("%d\t%d\t%s\t%d\t%s\t%s\n" % (*r[:5], ",".join(sorted(set(r[5])))))
print(f"{tot} files, {small} under 4,096 bytes left out, {len(rows)} different, {pos:,} bytes")
