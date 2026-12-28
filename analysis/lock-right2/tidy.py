"""Sorts the output of screen2.py and puts the build and full name, by sha1 from sources.txt, beside each file.   python -I -B tidy.py RAW ... > screen2.txt"""
import sys, re, os
names = {}; u = {}; luck = []
for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "sources.txt")):
    m = re.match(r"([0-9a-f]{40}) (\d+) (8834-9166 unchanged|8834|9166) (.+)$", l.strip())
    if m: names.setdefault(m[1], m[3] + " " + m[4])
for p in sys.argv[1:]:
    for l in open(p):
        if re.match(r"0\.\d{3} ", l): a = [x.strip() for x in l.split("|")]; u.setdefault(a[3], (float(l[:5]), a[0][6:], names.get(a[3], a[1]), int(a[2]), a[3]))
        elif "shuffled" in l: luck.append(float(l.split()[-1]))
z = sorted(u.values(), key=lambda r: -r[0]); print(len(z), "files,", sum(r[3] for r in z), "bytes; shuffled frames of", len(luck), "files:", min(luck, default=0), "to", max(luck, default=0))
for r in z: print(f"{r[0]:.3f} | {r[1]} | {r[2]} | {r[3]} | {r[4]}")
