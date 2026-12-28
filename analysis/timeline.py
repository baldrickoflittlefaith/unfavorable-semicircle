#!/usr/bin/env python3
"""Turn the community timeline into a wiki draft, pointing its links at our pages (addresses from wiki/PLAN.md)."""
import re
from pathlib import Path
R = Path(__file__).resolve().parent.parent
plan, where = {}, {}
for line in (R / "wiki/PLAN.md").read_text().splitlines():
    if "|" in line or "<-" in line:
        for item in line.split(" | "):
            s, _, src = item.partition("<-")
            s = re.sub(r"\(.*?\)", "", s).strip()
            for x in (src.split(", ") if src and "Rowhammer" not in src else [s]):
                plan[x.strip().lower()] = s
def link(m):
    t, u = m[1], m[2]
    if u.startswith("http"): return m[0]
    s = plan.get(u.split("#")[0].lower()) or plan.get(u.split("#")[0].lower().replace("_", "-")) or {"brill_49999": "brill-49999", "3rd_youtube_channel": "third-channel", "resqen": "sqen"}.get(u.split("#")[0].lower())
    return f"[[{s}|{t}]]" if s else f"{t}<<{u}>>"
out = []
for line in (R / "sources/community-wiki/docs/Timeline.md").read_text().splitlines():
    if line.startswith("## 20"): out.append("\n" + line + "\n")
    elif m := re.match(r"\| *(\d{4}-\d\d-\d\d) *\| *(.*?) *\|$", line):
        t = re.sub(r"</?span>|<sup>.*?</sup>", "", m[2]).replace("\\_", "_").replace("♐", "").replace("⊕", "⊕ ")
        t = re.sub(r"\[([^\]]*)\]\(((?:[^()]|\([^()]*\))*)\)", link, t)
        out.append(f"- **{m[1][5:]}** {t}")
print("\n".join(out))
