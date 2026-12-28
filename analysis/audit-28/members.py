#!/usr/bin/env python3
"""List, for each section, family and tag of the wiki, its members, and the members that the page of that group does not link.

Run from anywhere: python3 -B analysis/audit-28/members.py [tags]
"""
import re, sys
from pathlib import Path
import yaml
PAGES = Path(__file__).resolve().parents[2] / "wiki/pages"
pages = {}
for f in PAGES.rglob("*.md"):
    t = f.read_text()
    if t.startswith("---"):
        _, head, body = t.split("---\n", 2)
        pages[f.stem] = (f.parent.name, yaml.safe_load(head) or {}, body)
def links(name):
    s, h, b = pages[name]
    return set(re.findall(r"\[\[([\w-]+)", b + str(h.get("summary", "")) + str(h.get("shows", ""))))
def auto(name):
    return re.findall(r"^::(series|list|family).*$", pages[name][2], re.M)
for sec in sorted({p[0] for p in pages.values()}):
    guide = {"creator": None}.get(sec, sec)
    members = [n for n, p in pages.items() if p[0] == sec and n != guide]
    if guide in pages:
        print(f"## {sec}: {len(members)} pages; automatic lists {auto(guide)}; not linked by hand:",
              ", ".join(sorted(set(members) - links(guide))) or "none")
        back = [m for m in members if guide not in links(m) and guide not in str(pages[m][1].get("channel"))]
        print("   do not link back:", ", ".join(back) or "none")
if "tags" in sys.argv:
    tags = {}
    for n, (s, h, b) in pages.items():
        for t in h.get("tags") or []: tags.setdefault(t, []).append(n)
    for t, ns in sorted(tags.items()): print(f"## {t} ({len(ns)}):", ", ".join(sorted(ns)))
