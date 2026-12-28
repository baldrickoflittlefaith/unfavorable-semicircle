"""Counts the entries of each kind on the second channel, from the list behind the large table (analysis/soundtracks-page/table.py), without writing its files. Entries of one page and kind are joined. Run from the project folder."""
import collections, re
s = open("analysis/soundtracks-page/table.py", encoding="utf-8").read(); a, b = s.index("S, O ="), s.index('T["First channel"]'); g = {}; exec(s[a:b], g)
i = s.index('T["Second channel"]'); exec(s[i:s.index('"""', s.index('"""', i)+3)+3], g); C = collections.defaultdict(list)
for l in g["T"]["Second channel"].strip().split("\n"):
    f = l.split("|"); names = f[1]
    for k in f[5].split("; "): C[k].append(names if len(names) < 30 else names[:30])
for k, v in C.items(): print(f"{k}: {len(v)} lines, {len({x.split()[0] for x in v})} names: " + "; ".join(v))
