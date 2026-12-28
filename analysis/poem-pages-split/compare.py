"""Compares the poem's page as it was (poem-before.md) with the two pages that replace it: numbers, links, blocks, evidence, anchors, headings and sentences.
From the project folder, after a build:  python3 -B analysis/poem-pages-split/compare.py > analysis/poem-pages-split/compare.txt"""
import re, collections
D = "wiki/pages/creator/"; read = lambda p: open(p, encoding="utf-8").read()
old, new = read("analysis/poem-pages-split/poem-before.md"), {n: read(D + n + ".md") for n in ("poem", "poem-extraction")}; both = "\n".join(new.values())
body = lambda t: t.split("---\n", 2)[2]
def words(t):
    t = body(t); out = re.sub(r"<details.*?</details>", "", t, flags=re.S)
    w = lambda s: len(re.sub(r"(?m)^::.*$|<[^>]+>|\]\([^)]*\)|\[\[[^|\]]*\|", " ", s).split()); return "%d words outside folded blocks, %d in all" % (w(out), w(t))
print("before:", words(old)); [print(n + ":", words(t)) for n, t in new.items()]
def links(t): return set(re.findall(r"https?://[^\s)\"]+", t)) | {m.split("|")[0] for m in re.findall(r"\[\[([^\]]+)\]\]", t)}
num = lambda t: collections.Counter(re.findall(r"\d[\d,]*(?:[.:]\d+)*", re.sub(r"https?://\S+|\(#[^)]*\)|\[\[[^|\]]*", " ", t)))
o, n = num(old), num(both)
print("\nnumbers on the old page and on neither new one:", sorted(k for k in o if k not in n)); print("numbers only on the new pages:", sorted(k for k in n if k not in o))
print("\nlinks lost:", sorted(x for x in links(old) - links(both))); print("links new:", sorted(links(both) - links(old)))
blocks = lambda t: set(re.findall(r"(?m)^::\w+ [^|\n]+?(?= *\||$)", t)); print("\nblocks lost:", blocks(old) - blocks(both)); print("blocks new:", blocks(both) - blocks(old))
ev = lambda t: set(re.findall(r"(?m)^  - (\S+)", t)); print("evidence lost:", ev(old) - ev(both)); print("evidence new:", ev(both) - ev(old))
slug = lambda h: re.sub(r"[^a-z0-9]+", "-", re.sub(r"<[^>]+>|'", "", h).strip().lower()).strip("-")
ids = lambda t: set(re.findall(r'id="([^"]+)"', t)) | {slug(h) for h in re.findall(r"(?m)^#{2,3} (.+)$", t)}
print("\nold addresses that no longer work on /wiki/poem:", sorted(ids(old) - ids(new["poem"])))
html = read("wiki/_site/poem.html") if __import__("os").path.exists("wiki/_site/poem.html") else ""
if html: print("the same in the built page:", sorted(i for i in ids(old) if 'id="%s"' % i not in html))
flat = lambda t: re.sub(r"\s+", " ", re.sub(r"\[\[[^|\]]*\|([^\]]*)\]\]|\[([^\]]*)\]\([^)]*\)", lambda m: m[1] or m[2], re.sub(r"<[^>]+>|\*\*|^::.*$", "", body(t), flags=re.M)))
have = flat(both); print("\nsentences of the old page that stand in neither new one word for word:")
for s in re.split(r"(?<=[.:]) (?=[A-Z*`-])", flat(old)):
    if s.strip() and s.strip() not in have: print(" *", s.strip()[:400])
