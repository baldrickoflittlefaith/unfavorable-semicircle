"""Counts the running text of a wiki page. Left out: the header, folded blocks, tables, lines that begin with :: (pictures, sounds, 3D views and their captions), code and HTML tags.
Headings, lists and the shown words of links are counted. A word is a run of characters with at least one letter or digit.   python3 count.py PAGE.md"""
import re, sys
t = open(sys.argv[1], encoding="utf-8").read(); whole = len(t.split())
t = t.split("\n---\n", 1)[1]
t = re.sub(r"<details.*?</details>", "", t, flags=re.S); t = re.sub(r"```.*?```", "", t, flags=re.S)
t = "\n".join(l for l in t.split("\n") if not l.startswith(("::", "|")))
t = re.sub(r"<[^>]+>", "", t); t = re.sub(r"\[\[([^]|]*)\|([^]]*)\]\]", r"\2", t); t = re.sub(r"\[\[([^]]*)\]\]", r"\1", t); t = re.sub(r"\[([^]]*)\]\([^)]*\)", r"\1", t)
n = lambda s: len([w for w in s.split() if re.search(r"\w", w)])
print("running text", n(t), "| whole file", whole)
for p in re.split(r"\n(?=## )", t): print(f"{n(p):6d}  {p.strip().splitlines()[0][:60]}")
