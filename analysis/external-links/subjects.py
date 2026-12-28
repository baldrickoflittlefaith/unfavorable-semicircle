#!/usr/bin/env python3
"""Outside subjects named on the wiki: name, words that name it, best outside source.

    python3 analysis/external-links/subjects.py           write subjects.tsv, with the number of pages
    python3 analysis/external-links/subjects.py --where   print the first mention in running text on every page
"""
import re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAGES = HERE.parents[1] / "wiki/pages"
W = "https://en.wikipedia.org/wiki/"
B = "https://docs.blender.org/manual/en/latest/"
SUBJECTS = [l.rstrip("\n").split("\t") for l in (HERE / "list.tsv").read_text().splitlines() if l.strip()]


def prose(text):
    """(line number, line) of running text: no header, headings, pictures, tables of files, quotations or code."""
    head, body = text.split("\n---\n", 1) if text.startswith("---") else ("", text)
    n, code = head.count("\n") + 2 if head else 0, False
    for line in body.split("\n"):
        n += 1
        if line.startswith("```"):
            code = not code
        if code or re.match(r"#|::|>|```|    |<summary|</?div", line) or "<summary>" in line:
            continue
        yield n, line


def first(text, words):
    for n, line in prose(text):
        # hide links, code and addresses, keeping the length
        plain = re.sub(r"\[\[[^\]]*\]\]|!?\[[^\]]*\]\([^)]*\)+|`[^`]*`|<[^>]*>", lambda m: "\0" * len(m[0]), line)
        if m := re.search(words, plain):
            return n, m.start(), m.end(), line
    return None


if __name__ == "__main__":
    files = sorted(PAGES.rglob("*.md"))
    rows = []
    for name, words, url in SUBJECTS:
        url = url.replace("W:", W).replace("B:", B)
        texts = {f: f.read_text() for f in files}
        named = [f.stem for f, t in texts.items() if re.search(words, re.sub(r"https?://\S+", "", t))]
        rows.append((name, len(named), url))
        if "--where" in sys.argv:
            print(f"\n## {name} ({len(named)}) {url}")
            for f, t in texts.items():
                if at := first(t, words):
                    n, a, b, line = at
                    print(f"{f.stem}:{n}: {line[max(0, a - 70):a]}<<{line[a:b]}>>{line[b:b + 60]}{'   [HAS]' if url in t else ''}")
    if "--where" not in sys.argv:
        out = "subject\tpages\tsource\n" + "".join(f"{a}\t{b}\t{c}\n" for a, b, c in sorted(rows, key=lambda r: (-r[1], r[0])))
        (HERE / "subjects.tsv").write_text(out)
        print(len(rows), "subjects")
