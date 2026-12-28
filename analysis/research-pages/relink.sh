#!/bin/sh
# Points links in other pages straight at the split test-log pages. Optional: the old addresses work without it. Run from the project folder, when no page is being edited.
python3 - <<'P'
import re
from pathlib import Path
R = Path("wiki/pages/research"); old = (R / "test-log-pictures.md").read_text(encoding="utf-8")
place = {b: a for a, b in re.findall(r"\[\[(test-log-(?:sizes|dots|single-videos))#([^]|]+)", old)}
for f in Path("wiki/pages").rglob("*.md"):
    s = f.read_text(encoding="utf-8")
    n = re.sub(r"\[\[test-log-pictures#([^]|]+)", lambda m: f"[[{place[m[1]]}#{m[1]}" if m[1] in place else m[0], s)
    if n != s: f.write_text(n, encoding="utf-8"); print(f)
P
