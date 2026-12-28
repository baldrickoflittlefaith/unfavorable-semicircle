"""Settle dates and numbers the community pages disagree on, from saved pages and our own files.
Run from the project folder: python3 -I analysis/audit/dates.py > analysis/audit/dates.txt"""
import html, re
from datetime import datetime, timedelta, timezone
from pathlib import Path
import numpy as np
from PIL import Image
WEB = Path("sources/web-finds")
text = lambda s: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()

print("1. Upload times in the community's old video database, second channel, saved 10 June 2016")
page = next((WEB / "unfavorablesemicircle.com").glob("20160610100706_database_y2*")).read_text(errors="replace")
for row in re.findall(r"<tr.*?</tr>", page, re.S):
    c = [text(x) for x in re.findall(r"<td.*?</td>", row, re.S)]
    if len(c) > 5 and not re.search(r"BRILL 500", c[1]):
        print(f"   {c[1]:14} {c[5]}")

print("\n2. The channel's own page as saved, newest video first")
for f in sorted((WEB / "youtube-wayback").glob("*UCLEBJyqL1KKsKKz_aBqfPaQ*.html")):
    if f.name[:8] in ("20160328", "20161112", "20170121"):
        s = text(re.sub(r"<(script|style).*?</\1>", " ", f.read_text(errors="replace"), flags=re.S))
        seen = re.findall(r"♐ ?(\w+)[^♐]*?(\d+ (?:hour|day|week|month)s? ago)", s)
        if seen:
            print("  ", f.name[:14], "|", ", ".join(f"{n} ({a})" for n, a in seen[:42]))

print("\n3. FMI's 17 links: the time is in the tweet number")
for n, line in enumerate(re.findall(r"status/(\d+)", Path("sources/community-wiki/docs/FMI.md").read_text()), 1):
    if n in (1, 16, 17):
        print(f"   {n:2} {datetime(1970, 1, 1, tzinfo=timezone.utc) + timedelta(milliseconds=(int(line) >> 22) + 1288834974657):%Y-%m-%d %H:%M:%S} UTC")

print("\n4. LEE: the highest number with a dot in each community picture (128 to a row, so place = number)")
for name in ("LEE_composite.png", "Lee_combined.png"):
    lit = np.flatnonzero(np.asarray(Image.open("sources/community-wiki/docs/" + name).convert("RGB")).reshape(-1, 3).astype(int).sum(1) > 30)
    print(f"   {name}: {len(lit)} dots, the last at {lit[-5:].tolist()}")

print("\n5. DUAL: saved frames in each video, and what they add up to at 2 frames a pixel")
n = [Path(f"viewer/composites/series/dual-{i}.rgb").stat().st_size // 3 for i in range(10)]
print("  ", n, "sum / 2 =", sum(n) / 2, "| 769 x 769 =", 769 * 769, f"| DUAL 9's picture lasts {n[9] / 30:.0f} seconds")
