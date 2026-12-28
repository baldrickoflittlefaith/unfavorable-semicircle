"""Puts the plain opening of each test-log entry (openings-*.txt) under its heading. Reads each page afresh and only adds lines, so it is safe to run again."""
import re
from pathlib import Path
H = Path(__file__).parent; R = H.parents[1] / "wiki/pages/research"
plain = lambda h: re.sub(r"\[\[(?:[^]|]*\|)?([^]]*)\]\]", r"\1", h).strip()
want = {}
for f in sorted(H.glob("openings-*.txt")):
    for h, body in re.findall(r"^### (.+)\n((?:(?!### ).+\n?)+)", f.read_text(encoding="utf-8"), re.M):
        assert plain(h) not in want, h
        want[plain(h)] = " ".join(body.split())
seen, none, added = set(), [], 0
for f in sorted(R.glob("test-log-*.md")):
    out = []
    lines = f.read_text(encoding="utf-8").split("\n")
    whole = "\n".join(lines)
    for l in lines:
        out.append(l)
        if l.startswith("### "):
            h = plain(l[4:])
            if h in want:
                seen.add(h)
                if want[h] not in whole: out += ["", want[h]]; added += 1
            else: none.append(f"{f.name}: {h}")
    if out != lines: f.write_text("\n".join(out), encoding="utf-8")
print(added, "added;", len(want), "written"); print("no entry for:", sorted(set(want) - seen)); print("without opening:", none)
