"""Finds for each row of states.txt the heading in the test log (by its first words) or the wiki page. Prints what is not found."""
import glob, os, re
H = os.path.dirname(os.path.abspath(__file__)); R = H + "/../../wiki/pages/research/"; plain = lambda s: re.sub(r"[^a-z0-9 ]", "", re.sub(r"\[\[([^\]|]+\|)?([^\]]+)\]\]", r"\2", s).lower())
def slug(h): return re.sub(r"[^\w\- ]", "", h.lower()).replace(" ", "-")
HEADS = []
for f in sorted(glob.glob(R + "test-log*.md")):
    for l in open(f, encoding="utf-8"):
        m = re.match(r"#{2,4} (.+)", l)
        if m: HEADS.append((os.path.basename(f)[:-3], m[1].strip()))
PAGES = {os.path.basename(p)[:-3] for p in glob.glob(H + "/../../wiki/pages/**/*.md", recursive=True)}
def where(ref):
    out = []
    for part in ref.split(" + "):
        k, _, v = part.strip().partition(":"); v = v.strip()
        if k == "L": c = [h for h in HEADS if plain(v) in plain(h[1])]; out.append(f"{c[0][0]}: {c[0][1]}" if c else "NOT FOUND " + v)
        elif k == "W": p = v.split("#")[0]; out.append("page " + v if p in PAGES else "NOT FOUND " + v)
        elif part.strip() not in ("", "-"): out.append("NOT FOUND " + part)
    return "; ".join(out) or "-"
def rows():
    for l in open(H + "/states.txt", encoding="utf-8"):
        if l.strip() and not l.startswith("#"): i, s, r, n = (l.rstrip("\n").split("|") + ["", ""])[:4]; yield i, s, where(r), n
if __name__ == "__main__":
    import collections; A = list(rows()); print(len(A), collections.Counter(a[1] for a in A)); [print(a[0], a[2]) for a in A if "NOT FOUND" in a[2]]
