"""The table "Every series and video" on the page "Repeating the work", from files.tsv and clips.tsv.   python3 -I analysis/repeat/series_table.py > analysis/repeat/series-table.md   (from the project folder)"""
import csv, re
from pathlib import Path
SLUG = {"(no title)": "nameless", "OR": "or", "RESQEN": "sqen", "MAX_TEND MALFORM": "max-tend", "numbers only": "numbered-second-channel", "N_ BRILL": "n-brill", "RESET_STRANGE_YD": "reset-strange-yd", "DDR_DONE": "ddr-done",
        "brill-50000": "brill#fifty-thousand", "LIMIT": "limit"}
pages = {p.stem for p in Path("wiki/pages").rglob("*.md")}
read = lambda n: list(csv.DictReader(open("analysis/repeat/" + n, encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE)); rows = {}
for r in read("files.tsv"):
    t = r["title"]
    if t.startswith("RESET"): s = "RESET_STRANGE_YD"
    elif t.isdigit(): s = "574016" if t == "574016" else "numbers only"
    elif t.startswith("OR_"): s = "OR"
    elif t.startswith("BRILL"): s = t
    else: s = re.sub(r" \d+( Sep| SEP|[ .(].*)?$", "", t)
    g = rows.setdefault((r["channel"], s), {}); g.setdefault(r["archive"], []).append((t, int(r["bytes"])))
order = ["first", "second", "stabilitory-newing", "twitter", "ot", "third (disputed)"]; out = []
clips = {}
for r in read("clips.tsv"): clips.setdefault(r["series"], {}).setdefault(r["archive"], []).append((r["number"], int(r["bytes"])))
for s, g in clips.items(): rows[{"original-series": "first", "brill": "first", "brill-50000": "second"}.get(s, "twitter"), s] = g
name = {"first": "First channel", "second": "Second channel", "stabilitory-newing": "Stabilitory Newing", "twitter": "Twitter", "ot": "OT channel", "third (disputed)": "Third channel (disputed)"}
mb = lambda v: "none" if not v else (f"{sum(b for _, b in v) / 1e6:,.0f} MB" if sum(b for _, b in v) >= 1e7 else f"{max(0.1, sum(b for _, b in v) / 1e6):.1f} MB")
print("| Channel | Series or video | Videos | Archive of 2019 | Archive of 2023 | Name for `get_files.py` |\n| --- | --- | --- | --- | --- | --- |")
for (c, s), g in sorted(rows.items(), key=lambda x: (order.index(x[0][0]), x[0][1] not in clips, x[0][1].lower())):
    slug = SLUG.get(s) or ("sn-brother" if (c, s) == ("stabilitory-newing", "BROTHER") else s.lower().replace(" ", "-")); assert slug.split("#")[0] in pages, slug
    slug = slug.split("#")[0]; n = {" ".join(t.split()[:2]) if t.startswith("BROTHER") else "" if s.startswith("RESET") else t for v in g.values() for t, _ in v} if s not in clips else range(sum(map(len, g.values())))
    ask = f"clips.tsv {s}" if s in clips else 'files.tsv "[0-9]*" --channel second' if s == "numbers only" else f'files.tsv "BROTHER *" --channel {c}' if s == "BROTHER" else 'files.tsv "RESET_STRANGE_YD*"' if s.startswith("RESET") else 'files.tsv "OR_*"' if s == "OR" else f'files.tsv "{s} *"' if len(n) > 1 else f'files.tsv "{s}"' if " " in s else f"files.tsv {s}*" if s == "RESET_STRANGE_YD" else f"files.tsv {s}"
    title = {"original-series": "Original series", "brill": "BRILL", "brill-50000": "BRILL 50000 to 50099", "april-10": "April 10"}.get(s, s.upper() if s in clips else s)
    print(f"| {'Disputed' if s == 'BERING' else name[c]} | [[{slug}\\|{title}]] | {len(n):,} | {mb(g.get('2019'))} | {mb(g.get('2023'))} | `{ask}` |".replace("\\|", "|"))
