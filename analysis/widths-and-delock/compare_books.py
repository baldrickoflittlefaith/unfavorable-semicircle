"""Are the decoded books exactly the public Project Gutenberg files (public/, see sources.tsv)? Compares every character and prints every
difference. Usage: python3 -I analysis/widths-and-delock/compare_books.py > analysis/widths-and-delock/compare_books.txt"""
import os, re, difflib
H = os.path.dirname(os.path.abspath(__file__))
def dec(b, *codes):
    for c in codes:
        try: return b.decode(c), c
        except UnicodeDecodeError: pass
for n, f in (("neo", "1342-0"), ("azo-0", "43-0"), ("azo-1", "59"), ("azo-2", "75"), ("azo-3", "93-0"), ("azo-4", "136")):
    v, cv = dec(open(f"{H}/texts/{n}.txt", "rb").read(), "utf-8", "cp1252"); raw = open(f"{H}/public/{f}.txt", "rb").read(); p, cp = dec(raw, "utf-8-sig", "cp1252")
    print(f"\n{n}: {len(v)} characters ({cv if cv != 'utf-8' or not v.isascii() else 'plain ASCII'}) | public {f}.txt: {len(p)} ({cp}{', with the opening marker' if raw[:3] == b'\xef\xbb\xbf' else ''}) | identical: {v == p} | identical but for the final line break: {v == p[:-2] and p.endswith(chr(13) + chr(10))}")
    a, b = v.split("\r\n"), p.split("\r\n")
    for t, i, j, k, l in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if t != "equal": print(f"   line {i + 1}: video {a[i:j]} | public {b[k:l]}")
    print("   header:", [x for x in a[:45] if re.search(r"(?i)title:|author:|date:|updated|encoding|e(book|text) #", x)])
