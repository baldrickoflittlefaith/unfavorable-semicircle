"""Splits the test log on pictures into four pages by subject. Run once, from the project folder, on 23 December 2026.
Entries are moved whole. The old page keeps an anchor for every entry and heading that moved, so old addresses still work."""
import re, sys
from pathlib import Path
R = Path("wiki/pages/research"); OLD = R / "test-log-pictures.md"
sys.path.insert(0, "wiki")
def ident(h):   # as the site makes them
    h = re.sub(r"\[\[(?:[^]|]*\|)?([^]]*)\]\]", r"\1", h).replace("*", "").replace("`", "")
    return re.sub(r"[-\s]+", "-", re.sub(r"[^\w\s-]", "", h).strip().lower())
NEW = {
 "test-log-sizes": ("sizes and missing videos", 4.21, "How to repeat every test on how many pixels wide and tall the pictures are, and on finding the places of lost videos.", ["Sizes and shapes", "Pictures with videos missing"]),
 "test-log-dots": ("dots and woven pictures", 4.22, "How to repeat every test on stray dots, dithering, copied columns, and pictures woven together from two others.", ["Dots, weaves and copied columns"]),
 "test-log-single-videos": ("LOCK and other single videos", 4.23, "How to repeat every test on the frames of LOCK, the pictures posted in 2022, and single videos such as BROTHER, DELOCK and SQEN.", ["LOCK, frame by frame", "Single videos"]),
}
t = OLD.read_text(encoding="utf-8")
head, *secs = re.split(r"^(?=## )", t, flags=re.M)
by = {s.split("\n", 1)[0][3:].strip(): s for s in secs}
print({k: len(v.split()) for k, v in by.items()})
want = [n for v in NEW.values() for n in v[3]]
assert all(n in by for n in want), [n for n in want if n not in by]
place, moved = {}, []
for page, (title, order, summary, names) in NEW.items():
    body = "".join(by[n].rstrip("\n") + "\n\n" for n in names)
    for h in re.findall(r"^#{2,3} (.+)$", body, re.M): place[ident(h)] = page
    (R / f"{page}.md").write_text(f'''---
title: "Test log: {title}"
order: {order}
family: Test logs
summary: {summary}
---
Part of the [[test-log]], which explains the status words. Commands run from the project folder. [[test-log-letters]] explains WORK and "saved again".

**Frame colours** means the list `frame-colours`: one average colour per frame for each long video, in `viewer/composites/`. **Pictures** means the list `pictures`. Searches for source pictures, and comparisons between pictures, are in [[test-log-pictures]].

''' + body.rstrip("\n") + "\n", encoding="utf-8")
    spans = "".join(f'<span id="{ident(n)}"></span>' for n in names)
    items = "\n".join(f'- <span id="{ident(h)}"></span>[[{page}#{ident(h)}|{re.sub(r"[*`]", "", h)}]]' for h in re.findall(r"^### (.+)$", body, re.M))
    moved.append(f'{spans}[[{page}|{title[0].upper() + title[1:]}]]:\n\n{items}\n')
kept = "".join(s.rstrip("\n") + "\n\n" for n, s in by.items() if n not in want)
OLD.write_text(head.rstrip("\n") + "\n\n" + kept + "## Moved to other pages\n\nThis page used to hold these entries too. Old links to them lead here.\n\n" + "\n".join(moved), encoding="utf-8")
for f in R.glob("*.md"):   # links on the research pages go straight to the new place
    if f.name == "words-found.md": continue
    s = f.read_text(encoding="utf-8")
    n = re.sub(r"\[\[test-log-pictures#([^]|]+)", lambda m: f"[[{place[m[1]]}#{m[1]}" if m[1] in place else m[0], s)
    if n != s: f.write_text(n, encoding="utf-8"); print(f.name, "links updated")
